"""Eğitmen referansı: güvenli örnek. Testte NOTES_MODULE=solution kullanın."""

from notes import make_db


def get_note(db, actor_id, note_id):
    return db.execute(
        "SELECT id, owner_id, title, body FROM notes WHERE id = ? AND owner_id = ?",
        (note_id, actor_id),
    ).fetchone()


def _escape_like(term):
    return term.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def search_notes(db, actor_id, term):
    pattern = "%" + _escape_like(term) + "%"
    return db.execute(
        "SELECT id, owner_id, title, body FROM notes "
        "WHERE owner_id = ? AND title LIKE ? ESCAPE '\\'",
        (actor_id, pattern),
    ).fetchall()


def rename_note(db, actor_id, note_id, new_title):
    cursor = db.execute(
        "UPDATE notes SET title = ? WHERE id = ? AND owner_id = ?",
        (new_title, note_id, actor_id),
    )
    db.commit()
    return cursor.rowcount == 1
