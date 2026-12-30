import json

from backend.db import ROOT
from backend.main import WIKI, app, key, tag_key


def test_title_equivalence():
    assert key("  STRASSE   Notes ") == key("Straße Notes")
    assert key("Café") == key("Cafe\u0301")


def test_tag_prefix_and_spacing():
    assert tag_key("  #LeArNiNg  ") == "learning"
    assert tag_key("＃Deep   Work") == "deep work"


def test_reference_boundaries():
    assert WIKI.findall("[[One]] and [[Two]] [ignored] [[broken\nline]]") == ["One", "Two"]


def test_export_matches_api():
    assert json.loads((ROOT / "openapi.json").read_text(encoding="utf-8")) == app.openapi()
