"""Exercise the importer using only temporary mock data."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from contacts import load_contacts


class ContactTests(unittest.TestCase):
    """Check successful imports and common spreadsheet mistakes."""

    def setUp(self) -> None:
        """Give each test a fresh CSV file."""
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "sample.csv"

    def test_import(self) -> None:
        """Keep quoted commas, Unicode and optional columns."""
        self.path.write_text(
            'first_name,last_name,email,contact_type,notes\n'
            ' Zoë ,Lee,z@example.org,Professor,"audio, music"\n',
            encoding="utf-8-sig",
        )
        contact, = load_contacts(self.path)
        self.assertEqual(contact["first_name"], "Zoë")
        self.assertEqual(contact["notes"], "audio, music")

    def test_invalid_files(self) -> None:
        """Reject missing data, broken rows and duplicate addresses."""
        header = "first_name,last_name,email,contact_type\n"
        row = "Sam,Lee,s@example.org,Alumni\n"
        cases = {
            "Missing columns": "email\n",
            "unique": header.rstrip() + ",email\n",
            "empty first_name": header + row.replace("Sam", " "),
            "wrong number": header + "Sam,Lee\n",
            "invalid email": header + row.replace("@", ""),
            "duplicate": header + row + row.upper(),
        }
        for message, contents in cases.items():
            with self.subTest(message=message):
                self.path.write_text(contents, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, message):
                    load_contacts(self.path)
