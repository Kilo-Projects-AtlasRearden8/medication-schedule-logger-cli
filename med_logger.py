"""Medication schedule logger CLI (education only, never medical advice).

Local-first command line tool for logging medication doses and exporting
adherence history to CSV. All data is stored in a local JSON file. No
accounts, API keys, or network access required.
"""

import argparse
import csv
import json
import os
import sys
import uuid
from datetime import datetime, timezone

DEFAULT_DATA_FILE = "medications.json"


def data_file_path():
    return os.environ.get("MED_LOGGER_DATA_FILE", DEFAULT_DATA_FILE)


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def load_entries(path):
    """Load medication entries from the local JSON file.

    Returns an empty list when the file is missing or empty.
    """
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as handle:
        content = handle.read().strip()
        if not content:
            return []
        data = json.loads(content)
        if not isinstance(data, list):
            return []
        return data


def save_entries(path, entries):
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(entries, handle, indent=2)


def add_entry(path, medication, taken_at=None, scheduled_time=None):
    """Add a medication dose entry and return the new entry dict."""
    if not medication or not str(medication).strip():
        raise ValueError("medication is required")
    medication = str(medication).strip()
    if taken_at is None:
        taken_at = now_iso()
    else:
        try:
            datetime.fromisoformat(str(taken_at))
        except ValueError:
            raise ValueError(f"invalid taken-at timestamp: {taken_at!r}")
    entry = {
        "id": str(uuid.uuid4()),
        "medication": medication,
        "taken_at": taken_at,
        "scheduled_time": scheduled_time or None,
        "created_at": now_iso(),
    }
    entries = load_entries(path)
    entries.append(entry)
    save_entries(path, entries)
    return entry


def list_entries(path):
    """Return all entries sorted by taken_at, newest first."""
    entries = load_entries(path)
    return sorted(entries, key=lambda e: e.get("taken_at", ""), reverse=True)


def export_csv(path, output_path):
    """Export entries to a CSV file and return the number of rows written."""
    entries = list_entries(path)
    fieldnames = ["id", "medication", "taken_at", "scheduled_time", "created_at"]
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for entry in entries:
            writer.writerow({field: entry.get(field, "") for field in fieldnames})
    return len(entries)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="med_logger",
        description="Log medication doses locally and export adherence history to CSV.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Log a medication dose.")
    add_p.add_argument("medication", help="Name of the medication.")
    add_p.add_argument("--taken-at", help="When the dose was taken (ISO format). Defaults to now.")
    add_p.add_argument("--scheduled-time", help="When the dose was scheduled (e.g. 08:00).")

    sub.add_parser("list", help="List logged doses, newest first.")

    export_p = sub.add_parser("export", help="Export doses to a CSV file.")
    export_p.add_argument("--output", default="medication_log.csv", help="Output CSV path.")

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "add":
        try:
            entry = add_entry(
                data_file_path(),
                args.medication,
                taken_at=args.taken_at,
                scheduled_time=args.scheduled_time,
            )
        except ValueError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print(f"Logged {entry['medication']} taken at {entry['taken_at']}")
        return 0

    if args.command == "list":
        entries = list_entries(data_file_path())
        if not entries:
            print("No doses logged yet.")
            return 0
        for entry in entries:
            print(f"{entry['taken_at']}  {entry['medication']}")
        return 0

    if args.command == "export":
        count = export_csv(data_file_path(), args.output)
        print(f"Exported {count} dose(s) to {args.output}")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
