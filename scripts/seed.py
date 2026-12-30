import sqlite3
from backend.db import connect, ROOT


def main():
    with connect() as db:
        # Keep the emptiness check and all inserts in the same write transaction.
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT 1 FROM notes LIMIT 1").fetchone():
            print("Existing notebook preserved.")
            return
        statement = ""
        for line in (ROOT / "seed_data.sql").read_text(encoding="utf-8").splitlines(True):
            statement += line
            if sqlite3.complete_statement(statement):
                db.execute(statement)
                statement = ""
        print("Added five sample notes.")


if __name__ == "__main__":
    main()
