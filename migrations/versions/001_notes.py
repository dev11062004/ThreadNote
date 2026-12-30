"""Create the notebook and index unfulfilled title references."""
from alembic import op

revision = "001"
down_revision = None


def upgrade():
    statements = [
        """CREATE TABLE notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL UNIQUE,
            title_key TEXT NOT NULL UNIQUE, content TEXT NOT NULL DEFAULT '',
            created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP)""",
        """CREATE TABLE tags (id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL)""",
        """CREATE TABLE note_tags (
            note_id INTEGER NOT NULL REFERENCES notes(id) ON DELETE CASCADE,
            tag_id INTEGER NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
            PRIMARY KEY(note_id, tag_id))""",
        """CREATE TABLE links (
            source_id INTEGER NOT NULL REFERENCES notes(id) ON DELETE CASCADE,
            target_id INTEGER NOT NULL REFERENCES notes(id) ON DELETE CASCADE,
            PRIMARY KEY(source_id, target_id), CHECK(source_id <> target_id))""",
        """CREATE TABLE pending_links (
            source_id INTEGER NOT NULL REFERENCES notes(id) ON DELETE CASCADE,
            title_key TEXT NOT NULL, PRIMARY KEY(source_id, title_key))""",
        "CREATE INDEX incoming_links ON links(target_id, source_id)",
        "CREATE INDEX waiting_titles ON pending_links(title_key)",
        "CREATE INDEX tagged_notes ON note_tags(tag_id, note_id)",
    ]
    for statement in statements:
        op.execute(statement)


def downgrade():
    for table in ("pending_links", "links", "note_tags", "tags", "notes"):
        op.drop_table(table)
