# Outreach assistant

Phase 1 reads a CSV into memory and prints the number of contacts. It makes
no network requests and discards the records when the program exits.
See [PROJECT.md](PROJECT.md) for the plan.

## Run in PowerShell

From the project directory, run the sample and tests with the local Python interpreter.

```powershell
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The sample prints `Loaded 2 contacts.` To try your own mock file, pass its
path after `main.py`. Keep the tracked file `examples/contacts.csv` fictional.
Git ignores the `data/` folder, but that does not prevent OneDrive syncing.

The virtual environment is a project-specific Python installation. It already
exists in this workspace. To recreate it with Python 3.15 on Windows, run
`python3.15 -m venv --without-pip .venv`. No package installation is needed.

## How it works

1. `main.py` chooses the file and displays the count or an error. Keeping
   command-line handling here lets other Python code reuse the importer.
2. `contacts.py` uses Python's built-in `csv.DictReader` to turn each row
   into a dictionary keyed by column name. It handles quoted commas and
   UTF-8 files with or without an Excel byte order mark.
3. The exact required headers are `first_name`, `last_name`, `email` and
   `contact_type`. Extra columns are preserved. Values are trimmed.
   A set tracks addresses already seen, ignoring capitalization.
   Email checks catch basic formatting errors and cannot verify delivery.
4. The first invalid record stops the import so you can fix the file without
   wondering which contacts were skipped. A header alone loads zero contacts.
5. `tests/test_contacts.py` creates temporary files to check these rules
   without modifying the example.
