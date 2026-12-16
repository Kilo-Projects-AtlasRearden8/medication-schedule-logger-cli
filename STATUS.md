# STATUS

## What was built

A small, local-first Python CLI for logging medication doses and exporting
adherence history to CSV (education only, never medical advice).

Files:
- `med_logger.py` — CLI with `add`, `list`, and `export` commands. Stores
  entries in a local JSON file (`medications.json`, or `$MED_LOGGER_DATA_FILE`)
  and exports to CSV. Validates required medication and `--taken-at` ISO
  timestamps. No accounts, API keys, or network access.
- `tests/test_entries.py` — 6 pytest tests covering entry creation, required
  medication validation, invalid-timestamp rejection, scheduled time recording,
  newest-first sorting, and CSV export.
- `conftest.py` — makes `med_logger` importable when running pytest.
- `README.md` — beginner-friendly Usage section with copy-paste `python3`
  commands, command table, data location, test instructions, credit to Asdale
  Dynamics, LLC, MIT license pointer, medical-disclaimer notice.
- `LICENSE` — MIT License, copyright line exactly
  `Copyright (c) 2026 Asdale Dynamics, LLC`.
- `idea.md` — quality-gate step 0 verdict: BUILD.
- `.gitignore` — excludes `__pycache__`, `*.pyc`, `.pytest_cache`,
  `medications.json`, and `*.csv`.
- `STATUS.md` — this file.

## How to run it

```bash
python3 med_logger.py add Lisinopril --scheduled-time 08:00
python3 med_logger.py list
python3 med_logger.py export --output medication_log.csv
```

Run tests offline:

```bash
python3 -m pytest tests/
```

## Verification results

- `python3 -m pytest tests/`: 6 passed.
- CLI smoke test: `add`, `list`, and `export` all run correctly; CSV output
  contains header and rows with id, medication, taken_at, scheduled_time,
  created_at. Invalid `--taken-at` values are rejected with a clear error.

## Known gaps

- No reminders or alerts (by design; not a medical device).
- No edit/delete of existing entries.
- `scheduled_time` is free-form text, not validated as a clock time.
- Single local JSON file; no file locking or multi-user concurrency handling.
