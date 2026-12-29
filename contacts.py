"""Read outreach contacts without storing or sending anything."""

import csv
from pathlib import Path

REQUIRED_FIELDS = ("first_name", "last_name", "email", "contact_type")


def load_contacts(path: Path) -> list[dict[str, str]]:
    """Return trimmed rows, rejecting the whole file on the first error."""
    contacts = []
    seen_emails = set()
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        headers = reader.fieldnames or []
        missing = [field for field in REQUIRED_FIELDS if field not in headers]
        if missing:
            raise ValueError(f"Missing columns: {', '.join(missing)}")
        if len(headers) != len(set(headers)) or any(not h.strip() for h in headers):
            raise ValueError("Column names must be unique and nonempty.")

        for row in reader:
            line = reader.line_num
            if None in row or None in row.values():
                raise ValueError(f"Line {line}: wrong number of fields.")
            contact = {key: value.strip() for key, value in row.items()}
            for field in REQUIRED_FIELDS:
                if not contact[field]:
                    raise ValueError(f"Line {line}: empty {field}.")

            email = contact["email"].casefold()
            name, _, domain = email.partition("@")
            if (not name or "@" in domain or "." not in domain
                    or domain.startswith(".") or domain.endswith(".")
                    or any(char.isspace() for char in email)):
                raise ValueError(f"Line {line}: invalid email format.")
            if email in seen_emails:
                raise ValueError(f"Line {line}: duplicate email.")
            seen_emails.add(email)
            contacts.append(contact)
    return contacts
