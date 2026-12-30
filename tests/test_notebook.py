from concurrent.futures import ThreadPoolExecutor

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient

from backend.db import ROOT, connect
from backend.main import app


@pytest.fixture
def api(tmp_path, monkeypatch):
    monkeypatch.setenv("THREADNOTE_DB", str(tmp_path / "test.db"))
    command.upgrade(Config(str(ROOT / "alembic.ini")), "head")
    with TestClient(app) as client:
        yield client


def add(api, title, content="", tags=()):
    res = api.post("/notes/", json=dict(title=title, content=content, tags=list(tags)))
    assert res.status_code == 201, res.text
    return res.json()


def test_forward_references_and_cycles(api):
    a = add(api, "Alpha", "[[ Beta ]] and [[BETA]]")
    assert a["unresolved_titles"] == ["Beta"]
    b = add(api, "Beta", "[[Alpha]]")
    refreshed = api.get(f"/notes/{a['id']}").json()
    assert refreshed["unresolved_titles"] == []
    assert refreshed["linked_notes"] == refreshed["backlinks"] == [{"id": b["id"], "title": "Beta"}]
    assert api.get("/graph/").json()["edges"] == [
        {"source": a["id"], "target": b["id"]}, {"source": b["id"], "target": a["id"]}]


def test_link_validation(api):
    a, b = add(api, "A")["id"], add(api, "B")["id"]
    def link(source, target):
        return api.patch(f"/notes/{source}/link", json={"target_id": target}).status_code
    assert link(a, b) == 200
    assert link(a, b) == 409
    assert link(a, a) == 422
    assert link(a, 999) == link(999, b) == 404
    assert api.get("/notes/999").status_code == 404


def test_atomic_validation(api):
    for payload in [{"title":"  "}, {"title":"Self", "content":"[[SELF]]","tags":["unused"]},
                    {"title":"Bad tag","tags":["#"]}]:
        assert api.post("/notes/", json=payload).status_code == 422
    assert api.get("/tags/").json() == []
    assert api.get("/notes/").json() == []


def test_normalization_filters_and_duplicate_titles(api):
    add(api, "Straße", "100% Useful", [" #Ideas ", "IDEAS", "practice"])
    add(api, "Notes", "Useful", ["history"])
    assert api.post("/notes/", json={"title":"STRASSE"}).status_code == 409
    assert api.get("/tags/", params={"prefix":" #ID"}).json() == ["ideas"]
    res = api.get("/notes/", params={"tag":" IDEAS ", "keyword":"useful"}).json()
    assert [(n["title"], n["tags"]) for n in res] == [("Straße", ["ideas","practice"])]
    assert len(api.get("/notes/", params={"keyword":"%"}).json()) == 1
    assert api.get("/notes/", params={"keyword":"STRASSE"}).json()[0]["title"] == "Straße"


def test_simultaneous_references(api):
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(lambda pair: add(api, *pair), [("One", "[[Two]]"), ("Two","[[One]]")]))
    assert len(api.get("/graph/").json()["edges"]) == 2


def test_seed_and_cascades(api):
    from scripts.seed import main
    main()
    main()
    assert len(api.get("/graph/").json()["nodes"]) == 5
    with connect() as db:
        db.execute("DELETE FROM notes WHERE id=1")
        assert not db.execute("SELECT 1 FROM links WHERE source_id=1 OR target_id=1").fetchone()
        assert not db.execute("PRAGMA foreign_key_check").fetchall()


def test_schema_and_docs(api):
    assert api.get("/docs").status_code == 200
    schema = api.get("/openapi.json").json()
    assert schema["paths"]["/notes/"]["post"]["operationId"] == "create_note"
