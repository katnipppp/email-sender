"""Check a contact CSV and report the count without printing personal data."""

import argparse
import csv
from pathlib import Path

from contacts import load_contacts


def main() -> None:
    """Load the sample contacts or a CSV supplied on the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    sample = Path(__file__).parent / "examples" / "contacts.csv"
    parser.add_argument("path", type=Path, nargs="?", default=sample)
    args = parser.parse_args()
    try:
        contacts = load_contacts(args.path)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(f"Loaded {len(contacts)} contacts.")


if __name__ == "__main__":
    main()
