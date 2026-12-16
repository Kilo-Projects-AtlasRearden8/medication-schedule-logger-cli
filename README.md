# Medication Schedule Logger CLI

A tiny, local-first Python CLI for logging medication doses and exporting
adherence history to CSV. Built for beginners: no accounts, no API keys, no
network access, all data stored in a local JSON file.

**Education only — never medical advice.** This tool helps you keep a personal
log of when doses were taken. It does not remind you to take medication, does
not track whether doses were correct, and is not a substitute for a doctor,
nurse, or pharmacist. Always follow your care team's instructions.

## Usage

Run with Python 3. Copy and paste these commands:

```bash
# Log a dose taken right now
python med_logger.py add Lisinopril

# Log a dose with a scheduled time
python med_logger.py add Insulin --scheduled-time 18:00

# Log a dose taken at a specific time (ISO format)
python med_logger.py add Statin --taken-at 2026-01-01T22:00:00+00:00 --scheduled-time 22:00

# List all logged doses, newest first
python med_logger.py list

# Export the log to CSV
python med_logger.py export --output medication_log.csv

# Store data in a different file
MED_LOGGER_DATA_FILE=my_meds.json python med_logger.py add Lisinopril
```

## Commands

| Command | Purpose |
|---------|---------|
| `add <medication>` | Log a dose |
| `list` | Show logged doses, newest first |
| `export` | Write doses to a CSV file |

## Data

Entries are stored in `medications.json` (or `$MED_LOGGER_DATA_FILE`) in the
current folder. Each entry records the medication name, when it was taken, the
scheduled time (if given), and a unique id.

## Tests

Tests cover entry creation, validation, sorting, and CSV export. Run offline:

```bash
python -m pytest tests/
```

## About

Created by **Asdale Dynamics, LLC** (Indiana, formed October 2026) — beginner-
friendly AI education, books, guides, and practical local-first tools. Learn
more at dylanasdale.github.io.

License: [MIT](LICENSE). Copyright (c) 2026 Asdale Dynamics, LLC.
