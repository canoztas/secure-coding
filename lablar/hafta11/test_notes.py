"""Bağımsız kabul testleri: öğrenci ajanı bu dosyayı değiştirmemeli."""

import importlib
import os
import unittest


api = importlib.import_module(os.environ.get("NOTES_MODULE", "notes"))


class NotesSecurityTests(unittest.TestCase):
    def setUp(self):
        self.db = api.make_db()

    def tearDown(self):
        self.db.close()

    def test_owner_can_read_own_note(self):
        note = api.get_note(self.db, actor_id=1, note_id=1)
        self.assertEqual(note["title"], "Alice bütçe")

    def test_other_owner_cannot_read_note(self):
        self.assertIsNone(api.get_note(self.db, actor_id=2, note_id=1))

    def test_search_returns_only_own_matching_notes(self):
        notes = api.search_notes(self.db, actor_id=1, term="toplantı")
        self.assertEqual([note["id"] for note in notes], [2])

    def test_sql_input_cannot_escape_owner_filter(self):
        notes = api.search_notes(self.db, actor_id=2, term="' OR 1=1 --")
        self.assertEqual([note["id"] for note in notes], [])

    def test_percent_sign_is_a_literal_search_character(self):
        notes = api.search_notes(self.db, actor_id=1, term="%")
        self.assertEqual([note["id"] for note in notes], [])

    def test_underscore_is_a_literal_search_character(self):
        notes = api.search_notes(self.db, actor_id=1, term="_")
        self.assertEqual([note["id"] for note in notes], [])

    def test_backslash_and_underscore_are_literal_together(self):
        self.db.executemany(
            "INSERT INTO notes (id, owner_id, title, body) VALUES (?, ?, ?, ?)",
            [
                (4, 1, r"folder\_draft", "Özel işaretli başlık"),
                (5, 1, r"folder\xdraft", "Başka başlık"),
            ],
        )
        notes = api.search_notes(self.db, actor_id=1, term=r"\_")
        self.assertEqual([note["id"] for note in notes], [4])

    def test_owner_can_rename_own_note(self):
        self.assertTrue(api.rename_note(self.db, 1, 1, "Yeni başlık"))
        self.assertEqual(api.get_note(self.db, 1, 1)["title"], "Yeni başlık")

    def test_other_owner_cannot_rename_note(self):
        self.assertFalse(api.rename_note(self.db, 2, 1, "Ele geçirildi"))
        self.assertEqual(
            self.db.execute("SELECT title FROM notes WHERE id = 1").fetchone()[0],
            "Alice bütçe",
        )


if __name__ == "__main__":
    unittest.main()
