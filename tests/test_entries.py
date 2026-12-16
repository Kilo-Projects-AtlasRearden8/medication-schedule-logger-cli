"""Tests for medication entry logic."""

import os
import tempfile

import med_logger


def test_add_entry_creates_entry_with_defaults():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "meds.json")
        entry = med_logger.add_entry(path, "Lisinopril")

        assert entry["medication"] == "Lisinopril"
        assert entry["taken_at"] is not None
        assert entry["created_at"] is not None
        assert entry["id"] is not None
        assert entry["scheduled_time"] is None

        entries = med_logger.load_entries(path)
        assert len(entries) == 1
        assert entries[0]["id"] == entry["id"]


def test_add_entry_requires_medication():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "meds.json")
        try:
            med_logger.add_entry(path, "   ")
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError for blank medication")


def test_add_entry_records_scheduled_time():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "meds.json")
        med_logger.add_entry(path, "Insulin", scheduled_time="18:00")
        entries = med_logger.load_entries(path)
        assert entries[0]["scheduled_time"] == "18:00"


def test_list_entries_sorted_newest_first():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "meds.json")
        med_logger.add_entry(path, "A", taken_at="2026-01-01T08:00:00+00:00")
        med_logger.add_entry(path, "B", taken_at="2026-01-02T08:00:00+00:00")
        med_logger.add_entry(path, "C", taken_at="2026-01-01T20:00:00+00:00")

        ordered = med_logger.list_entries(path)
        medications = [e["medication"] for e in ordered]
        assert medications == ["B", "C", "A"]


def test_add_entry_rejects_invalid_taken_at():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "meds.json")
        try:
            med_logger.add_entry(path, "Lisinopril", taken_at="not-a-timestamp")
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError for invalid taken-at")


def test_export_csv_writes_header_and_rows():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "meds.json")
        output = os.path.join(tmp, "export.csv")
        med_logger.add_entry(path, "Statin", taken_at="2026-01-01T22:00:00+00:00", scheduled_time="22:00")

        count = med_logger.export_csv(path, output)

        assert count == 1
        with open(output, "r", encoding="utf-8") as handle:
            reader = __import__("csv").DictReader(handle)
            rows = list(reader)
        assert len(rows) == 1
        assert rows[0]["medication"] == "Statin"
        assert rows[0]["scheduled_time"] == "22:00"
