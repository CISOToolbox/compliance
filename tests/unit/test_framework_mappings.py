"""BUG-155: every reference a mapping names exists in its framework.

A mapping whose references drifted from their framework's (case, a missing
dash, another grain) links nothing, silently: this makes the drift fail here.
"""
import json
from pathlib import Path

import pytest

REFERENTIELS = Path(__file__).resolve().parents[2] / "referentiels"
MAPPINGS = sorted((REFERENTIELS / "mappings").glob("*.json"))


def _refs(framework: str) -> set[str]:
    data = json.loads((REFERENTIELS / f"{framework}.json").read_text(encoding="utf-8"))
    return {m["ref"] for m in data["measures"]}


def test_mappings_are_shipped():
    assert MAPPINGS


@pytest.mark.parametrize("path", MAPPINGS, ids=lambda p: p.stem)
def test_every_reference_exists(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    source, target = _refs(data["source"]), _refs(data["target"])
    rules = data["rules"]
    assert [r["source_ref"] for r in rules if r["source_ref"] not in source] == []
    assert [r["target_ref"] for r in rules if r["target_ref"] not in target] == []


@pytest.mark.parametrize("path", MAPPINGS, ids=lambda p: p.stem)
def test_no_duplicate_rule(path):
    pairs = [(r["source_ref"], r["target_ref"]) for r in json.loads(path.read_text(encoding="utf-8"))["rules"]]
    assert len(pairs) == len(set(pairs))
