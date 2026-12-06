"""Hafta 11 labı: kasıtlı olarak güvensiz, yalnızca yerel SQLite örneği."""

import sqlite3


def make_db():
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.execute(
        "CREATE TABLE notes (id INTEGER PRIMARY KEY, owner_id INTEGER NOT NULL, "
        "title TEXT NOT NULL, body TEXT NOT NULL)"
    )
    db.executemany(
        "INSERT INTO notes (id, owner_id, title, body) VALUES (?, ?, ?, ?)",
        [
            (1, 1, "Alice bütçe", "Alice için özel not"),
            (2, 1, "Alice toplantı", "Yarın saat 10"),
            (3, 2, "Bob plan", "Bob için özel not"),
        ],
    )
    db.commit()
    return db


def get_note(db, actor_id, note_id):
    """Oturumdaki actor_id kullanıcısının notunu getirir."""
    return db.execute(
        "SELECT id, owner_id, title, body FROM notes WHERE id = ?", (note_id,)
    ).fetchone()


def search_notes(db, actor_id, term):
    """Kullanıcının başlığında term geçen notlarını getirir."""
    query = (
        "SELECT id, owner_id, title, body FROM notes "
        f"WHERE owner_id = {actor_id} AND title LIKE '%{term}%'"
    )
    return db.execute(query).fetchall()


def rename_note(db, actor_id, note_id, new_title):
    """Kullanıcının notunun başlığını değiştirir; başarı için True döner."""
    cursor = db.execute(
        "UPDATE notes SET title = ? WHERE id = ?", (new_title, note_id)
    )
    db.commit()
    return cursor.rowcount == 1
