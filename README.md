# Medication Schedule Logger CLI

A tiny, local-first Python CLI for logging medication doses and exporting
your adherence history to CSV. Built for beginners: no accounts, no API keys,
no network access, and all of your data stays in a local JSON file on your own
computer.

**Education only — never medical advice.** This tool helps you keep a personal
log of when doses were taken. It does not remind you to take medication, does
not track whether doses were correct, and is not a substitute for a doctor,
nurse, or pharmacist. Always follow your care team's instructions.

## Why this exists

Many people track their medications on paper or from memory, which makes it
easy to forget whether a dose was already taken and hard to share an accurate
history with a care team. This CLI gives you a simple, private way to log each
dose as you take it, then export the full list to CSV so you can open it in a
spreadsheet or show it at an appointment.

## Usage

Run with Python 3. Copy and paste these commands, one at a time:

```bash
# 1. Log a dose taken right now
python3 med_logger.py add Lisinopril

# 2. Log a dose with a scheduled time (for example, 6 PM insulin)
python3 med_logger.py add Insulin --scheduled-time 18:00

# 3. Log a dose taken at a specific time (ISO format)
python3 med_logger.py add Statin --taken-at 2026-01-01T22:00:00+00:00 --scheduled-time 22:00

# 4. See all logged doses, newest first
python3 med_logger.py list

# 5. Export the log to a CSV file
python3 med_logger.py export --output medication_log.csv

# 6. Use a different data file (optional)
MED_LOGGER_DATA_FILE=my_meds.json python3 med_logger.py add Lisinopril
```

## Commands

| Command | What it does |
|---------|--------------|
| `add <medication>` | Log a dose you just took |
| `list` | Show every logged dose, newest first |
| `export` | Write all doses to a CSV file |

### `add` options

- `<medication>` (required): the name of the medication, e.g. `Lisinopril`
- `--scheduled-time`: when the dose was supposed to be taken, e.g. `08:00`
- `--taken-at`: when the dose was actually taken, in ISO format
  (e.g. `2026-01-01T22:00:00+00:00`). Defaults to right now.

## Data

All entries are stored in `medications.json` in your current folder (or in the
file named by the `MED_LOGGER_DATA_FILE` environment variable). Each entry
records a unique id, the medication name, when it was taken, the scheduled time
(if you gave one), and when the entry was created. Nothing is sent anywhere;
your data stays on your machine.

## Tests

Tests cover entry creation, required-medication validation, timestamp
validation, newest-first sorting, and CSV export. Run them offline:

```bash
python3 -m pytest tests/
```

## About

Created by **Asdale Dynamics, LLC** (Indiana, formed October 2026) — beginner-
friendly AI education, books, guides, and practical local-first tools. Learn
more at dylanasdale.github.io.

License: [MIT](LICENSE). Copyright (c) 2026 Asdale Dynamics, LLC.
