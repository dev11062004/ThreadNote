import re
import sqlite3
import unicodedata
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Path, Query
from fastapi.responses import JSONResponse

from .db import session
from .models import Detail, Graph, NewLink, NewNote, Note

app = FastAPI(title="Threadnote", version="1.0.0",
              description="A local notebook with directed links and backlinks.",
              servers=[{"url": "http://127.0.0.1:8000"}])
DB = Annotated[sqlite3.Connection, Depends(session)]
NoteId = Annotated[int, Path(gt=0)]
WIKI = re.compile(r"\[\[([^\[\]\r\n]+)\]\]")


def key(value):
    return " ".join(unicodedata.normalize("NFKC", value).split()).casefold()


def tag_key(value):
    return key(value).lstrip("#").strip()


def require_note(db, note_id):
    row = db.execute("SELECT * FROM notes WHERE id=?", (note_id,)).fetchone()
    if row is None:
        raise HTTPException(404, "Note does not exist.")
    return row


def detail(db, note_id):
    note = require_note(db, note_id)
    tags = db.execute("""SELECT name FROM tags JOIN note_tags ON tag_id=tags.id
                         WHERE note_id=? ORDER BY name""", (note_id,))
    outgoing = db.execute("""SELECT id,title FROM notes JOIN links ON target_id=id
                             WHERE source_id=? ORDER BY title_key""", (note_id,))
    incoming = db.execute("""SELECT id,title FROM notes JOIN links ON source_id=id
                             WHERE target_id=? ORDER BY title_key""", (note_id,))
    pending = {r[0] for r in db.execute(
        "SELECT title_key FROM pending_links WHERE source_id=?", (note_id,))}
    unresolved = {}
    for title in WIKI.findall(note["content"]):
        if key(title) in pending:
            unresolved.setdefault(key(title), title.strip())
    return {**dict(note), "tags": [r[0] for r in tags],
            "linked_notes": list(map(dict, outgoing)), "backlinks": list(map(dict, incoming)),
            "unresolved_titles": list(unresolved.values())}


@app.exception_handler(sqlite3.OperationalError)
async def database_error(request, exc):
    if getattr(exc, "sqlite_errorcode", None) in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED):
        return JSONResponse({"detail": "Database is busy. Retry shortly."}, status_code=503)
    return JSONResponse({"detail": "Database unavailable. Check the database migration."}, status_code=500)


@app.post("/notes/", response_model=Detail, status_code=201, tags=["Notes"], operation_id="create_note")
def create_note(body: NewNote, db: DB):
    title_key = key(body.title)
    tags = {tag_key(t) for t in body.tags}
    refs = {key(t) for t in WIKI.findall(body.content) if key(t)}
    if "" in tags:
        raise HTTPException(422, "Tags need a name after the # symbol.")
    if title_key in refs:
        raise HTTPException(422, "A note cannot link to itself.")
    with db:
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT 1 FROM notes WHERE title_key=?", (title_key,)).fetchone():
            raise HTTPException(409, "A note with this title already exists.")
        nid = db.execute("INSERT INTO notes(title,title_key,content) VALUES (?,?,?)",
                         (body.title, title_key, body.content)).lastrowid
        for tag in sorted(tags):
            db.execute("INSERT OR IGNORE INTO tags(name) VALUES (?)", (tag,))
            db.execute("INSERT INTO note_tags SELECT ?,id FROM tags WHERE name=?", (nid, tag))
        for ref in refs:
            target = db.execute("SELECT id FROM notes WHERE title_key=?", (ref,)).fetchone()
            if target:
                db.execute("INSERT INTO links VALUES (?,?)", (nid, target[0]))
            else:
                db.execute("INSERT INTO pending_links VALUES (?,?)", (nid, ref))
        db.execute("INSERT INTO links SELECT source_id,? FROM pending_links WHERE title_key=?",
                   (nid, title_key))
        db.execute("DELETE FROM pending_links WHERE title_key=?", (title_key,))
        return detail(db, nid)


@app.get("/notes/", response_model=list[Note], tags=["Notes"], operation_id="list_notes")
def list_notes(db: DB, tag: str = "", keyword: str = ""):
    db.create_function("normalized", 1, key, deterministic=True)
    rows = db.execute("""
        SELECT n.id,n.title,n.created_at,t.name
        FROM notes n LEFT JOIN note_tags nt ON nt.note_id=n.id LEFT JOIN tags t ON t.id=nt.tag_id
        WHERE (?='' OR instr(n.title_key,?) OR instr(normalized(n.content),?))
          AND (?='' OR EXISTS(SELECT 1 FROM note_tags f JOIN tags ft ON ft.id=f.tag_id
                              WHERE f.note_id=n.id AND ft.name=?))
        ORDER BY n.id DESC,t.name""", (key(keyword),)*3 + (tag_key(tag),)*2)
    notes = {}
    for nid, title, created, name in rows:
        item = notes.setdefault(nid, dict(id=nid, title=title, created_at=created, tags=[]))
        if name:
            item["tags"].append(name)
    return list(notes.values())


@app.get("/notes/{note_id}", response_model=Detail, tags=["Notes"], operation_id="get_note")
def get_note(note_id: NoteId, db: DB):
    with db:
        db.execute("BEGIN")
        return detail(db, note_id)


@app.patch("/notes/{note_id}/link", response_model=Detail, tags=["Notes"], operation_id="link_notes")
def link_notes(note_id: NoteId, body: NewLink, db: DB):
    with db:
        db.execute("BEGIN IMMEDIATE")
        require_note(db, note_id)
        require_note(db, body.target_id)
        if note_id == body.target_id:
            raise HTTPException(422, "A note cannot link to itself.")
        inserted = db.execute("INSERT OR IGNORE INTO links VALUES (?,?)", (note_id, body.target_id))
        if not inserted.rowcount:
            raise HTTPException(409, "This link already exists.")
        return detail(db, note_id)


@app.get("/tags/", response_model=list[str], tags=["Notes"], operation_id="suggest_tags")
def suggest_tags(db: DB, prefix: str = "", limit: int = Query(50, ge=1, le=500)):
    rows = db.execute("SELECT name FROM tags WHERE instr(name,?)=1 OR ?='' ORDER BY name LIMIT ?",
                      (tag_key(prefix), tag_key(prefix), limit))
    return [r[0] for r in rows]


@app.get("/graph/", response_model=Graph, tags=["Graph"], operation_id="get_graph")
def get_graph(db: DB):
    with db:
        db.execute("BEGIN")
        nodes = db.execute("SELECT id,title FROM notes ORDER BY id").fetchall()
        edges = db.execute("SELECT source_id AS source,target_id AS target FROM links ORDER BY 1,2")
        return {"nodes": [dict(n) for n in nodes], "edges": [dict(e) for e in edges]}
