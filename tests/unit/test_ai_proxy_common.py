"""Design regression (H4): the shared AI proxy is wired and behaves the same
after compliance's ai.py was reduced to its métier endpoint.

The provider plumbing moved to src/ai_proxy_common.py (a make_ai_router()
factory + call_llm + helpers). These tests prove the module still exposes every
common endpoint plus its own, and that the canonical lax parser handles arrays
and refusals (the behaviour that had drifted across the nine copies).
"""
import os
import sys

import pytest

os.environ.setdefault("MODULE_NAME", "compliance")
os.environ.setdefault("JWT_SECRET", "test-secret")

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from fastapi import HTTPException  # noqa: E402

from src.ai_proxy_common import _hit_output_cap, _parse_lax_or_refuse, _provider_complete, _reply_text, call_llm  # noqa: E402
from src.routes.ai import router  # noqa: E402


def test_router_exposes_common_and_domain_endpoints():
    paths = {r.path for r in router.routes}
    for p in (
        "/api/ai/complete", "/api/ai/runtime", "/api/ai/config",
        "/api/ai/keys", "/api/ai/validate-key",   # common (make_ai_router)
        "/api/ai/compliance/suggest",             # compliance métier
    ):
        assert p in paths, f"missing endpoint: {p}"


def test_call_llm_is_the_provider_complete_alias():
    assert call_llm is _provider_complete


def test_parse_lax_accepts_arrays_and_strips_fences():
    assert _parse_lax_or_refuse('```json\n[{"description": "x"}]\n```') == [{"description": "x"}]
    assert _parse_lax_or_refuse('  {"ref": "A.5"}  ') == {"ref": "A.5"}


def test_parse_lax_surfaces_refusals_as_422():
    with pytest.raises(HTTPException) as exc:
        _parse_lax_or_refuse('{"error": "off-topic"}')
    assert exc.value.status_code == 422


def test_parse_lax_rejects_non_json():
    with pytest.raises(HTTPException) as exc:
        _parse_lax_or_refuse("sorry, I cannot help with that")
    assert exc.value.status_code == 502


# ── The reply text, whatever shape the provider gives it (BUG-176) ──



@pytest.mark.parametrize("provider, data, text", [
    ("custom", {"choices": [{"message": {"content": "plain"}}]}, "plain"),
    # Mistral and other OpenAI-compatible providers: a list of parts, the
    # reasoning of a thinking model first.
    ("custom", {"choices": [{"message": {"content": [
        {"type": "thinking", "thinking": [{"type": "text", "text": "hmm"}]},
        {"type": "text", "text": '{"products": '},
        {"type": "text", "text": "[]}"},
    ]}}]}, '{"products": []}'),
    ("openai", {"choices": [{"message": {"content": None}}]}, ""),
    ("openai", {"choices": []}, ""),
    ("anthropic", {"content": [{"type": "thinking", "thinking": "hmm"}, {"type": "text", "text": "answer"}]},
     "answer"),
    ("bedrock", {"content": [{"type": "text", "text": "a"}, {"type": "text", "text": "b"}]}, "ab"),
    ("gemini", {"candidates": [{"content": {"parts": [{"text": "g1"}, {"text": "g2"}]}}]}, "g1g2"),
    ("gemini", {"candidates": [{"content": {"parts": [{"text": "hmm", "thought": True}, {"text": "g"}]}}]}, "g"),
    ("gemini", {"candidates": []}, ""),
])
def test_the_reply_text_is_always_a_string(provider, data, text):
    assert _reply_text(provider, data) == text


@pytest.mark.parametrize("provider, data, capped", [
    # A reasoning model reached through the custom provider spends the whole
    # budget thinking: finish_reason "length", no answer part.
    ("custom", {"choices": [{"finish_reason": "length", "message": {"content": [
        {"type": "thinking", "thinking": []}]}}]}, True),
    ("custom", {"choices": [{"finish_reason": "stop", "message": {"content": "ok"}}]}, False),
    ("custom", {"stop_reason": "max_tokens"}, True),
    ("openai", {"choices": [{"finish_reason": "length"}]}, True),
    ("anthropic", {"stop_reason": "max_tokens"}, True),
    ("anthropic", {"stop_reason": "end_turn"}, False),
    ("gemini", {"candidates": [{"finishReason": "MAX_TOKENS"}]}, True),
])
def test_a_reply_cut_at_the_output_cap_is_detected(provider, data, capped):
    assert _hit_output_cap(provider, data) is capped
