import os
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def database_path():
    return Path(os.environ.get("THREADNOTE_DB", ROOT / "threadnote.db")).resolve()


def connect():
    conn = sqlite3.connect(database_path(), timeout=5, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def session():
    conn = connect()
    try:
        yield conn
    finally:
        conn.close()
