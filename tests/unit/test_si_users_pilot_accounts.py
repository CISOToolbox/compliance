"""FEAT-74 lot 4 — the accounts Pilot gives a user: read-only here and ruling
their perimeter; the module adds its own on the other perimeters, and keeps
all of its own while Pilot gives none."""
import os
import uuid
import sys

import pytest
from fastapi import HTTPException

sys.path.insert(0, os.path.dirname(__file__))
from monitoring_helpers import A, _req  # noqa: E402
from src import si_users_sync as sync  # noqa: E402
from src.collection.service import perimeter_logins  # noqa: E402
from src.models import Project  # noqa: E402
from src.routes import si_users as ru  # noqa: E402
from src.schemas import SiUserCreate, SiUsersImport, SiUsersSource, SiUserUpdate  # noqa: E402

EMAIL = "a.durand@medsecure.example"
ALICE = {"email": EMAIL, "nom": "Durand", "prenom": "Alice", "statut": "actif"}
GH = {"perimetre": "GitHub", "compte": "a-durand", "role": ""}
ERP = {"perimetre": "ERP", "compte": "adurand", "role": "viewer"}
PILOT_GH = {**GH, "source": "pilot"}


async def _follow(db):
    (await db.get(Project, A)).users_pilot_sync = True
    await db.commit()


async def _alice(db):
    db.expunge_all()
    return next(u for u in await ru.list_si_users(A, user=None, db=db) if u["email"] == EMAIL)


async def _change(db, person):
    counts = await sync.apply_change(db, {"action": "upsert", "personnel": person})
    await db.commit()
    return counts


@pytest.mark.asyncio
async def test_pilot_accounts_rule_their_perimeter_and_the_module_keeps_the_others(monitored_db):
    await ru.create_si_user(A, SiUserCreate(email=EMAIL, comptes=[{**GH, "compte": "old-login"}, ERP]), _req(),
                            user=None, db=monitored_db)
    await _follow(monitored_db)
    await _change(monitored_db, ALICE)                                  # a Pilot that holds no accounts
    assert (await _alice(monitored_db))["comptes"] == [{**GH, "compte": "old-login"}, ERP]
    await _change(monitored_db, {**ALICE, "comptes": [GH]})
    assert (await _alice(monitored_db))["comptes"] == [PILOT_GH, ERP]   # Pilot's GitHub replaces the module's
    await _change(monitored_db, {**ALICE, "comptes": []})
    assert (await _alice(monitored_db))["comptes"] == [ERP]             # Pilot's gone, the module's stay


@pytest.mark.asyncio
async def test_a_pilot_account_is_read_only_here_and_its_perimeter_too(monitored_db):
    await _follow(monitored_db)
    await _change(monitored_db, {**ALICE, "comptes": [GH]})
    uid = uuid.UUID((await _alice(monitored_db))["id"])

    async def update(comptes):
        return await ru.update_si_user(A, uid, SiUserUpdate(comptes=comptes), _req(), user=None, db=monitored_db)
    assert (await update([PILOT_GH, ERP]))["comptes"] == [PILOT_GH, ERP]
    assert (await update([ERP]))["comptes"] == [PILOT_GH, ERP]          # leaving it out does not remove it
    for refused in ([{**GH, "role": "admin"}], [{**GH, "compte": "second"}]):
        with pytest.raises(HTTPException) as e:
            await update(refused)
        assert e.value.status_code == 422 and "Pilot" in e.value.detail
    with pytest.raises(HTTPException) as e:
        await ru.import_si_users(A, SiUsersImport(csv=f"email,perimetre,compte,role\n{EMAIL},GitHub,a-durand,admin\n"),
                                 _req(), user=None, db=monitored_db)
    assert e.value.status_code == 422 and "Pilot" in e.value.detail


@pytest.mark.asyncio
async def test_an_account_another_user_holds_is_left_out(monitored_db):
    await ru.create_si_user(A, SiUserCreate(email="other@medsecure.example", comptes=[GH]), _req(), user=None, db=monitored_db)
    await _follow(monitored_db)
    await _change(monitored_db, {**ALICE, "comptes": [GH, ERP]})
    assert (await _alice(monitored_db))["comptes"] == [{**ERP, "source": "pilot"}]


@pytest.mark.asyncio
async def test_reading_pilot_again_brings_the_accounts_and_unfollowing_makes_them_the_projects(monitored_db, monkeypatch):
    monkeypatch.setattr(sync, "PILOT_URL", "http://pilot:8000")
    monkeypatch.setattr(sync, "SERVICE_TOKEN", "svc")

    async def fetch():
        return [{**ALICE, "comptes": [GH]}]
    monkeypatch.setattr(ru, "fetch_directory", fetch)
    await ru.set_si_users_source(A, SiUsersSource(pilot_sync=True), _req(), user=None, db=monitored_db)
    alice = await _alice(monitored_db)
    assert alice["comptes"] == [PILOT_GH]
    assert perimeter_logins([alice], "GitHub") == [{"login": "a-durand", "active": True, "name": "Alice Durand"}]
    await ru.set_si_users_source(A, SiUsersSource(pilot_sync=False), _req(), user=None, db=monitored_db)
    assert (await _alice(monitored_db))["comptes"] == [GH]
