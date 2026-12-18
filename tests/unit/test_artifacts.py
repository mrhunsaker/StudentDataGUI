"""Regression tests for the filesystem artifact writer.

All names and records in this module are synthetic test fixtures.
"""

import csv
import json

import pytest

import importlib.util
from pathlib import Path

ARTIFACTS_PATH = (
    Path(__file__).resolve().parents[2]
    / "StudentDataGUI"
    / "appHelpers"
    / "artifacts.py"
)
SPEC = importlib.util.spec_from_file_location("artifacts_under_test", ARTIFACTS_PATH)
ARTIFACTS = importlib.util.module_from_spec(SPEC)
assert SPEC is not None and SPEC.loader is not None
SPEC.loader.exec_module(ARTIFACTS)

normalize_part_scores = ARTIFACTS.normalize_part_scores
sanitize_student_name = ARTIFACTS.sanitize_student_name
write_session_artifacts = ARTIFACTS.write_session_artifacts


def test_sanitize_student_name_normalizes_whitespace_and_reserved_characters():
    assert sanitize_student_name("  Demo   Student/A  ") == "Demo Student_A"
    assert sanitize_student_name("...") == "Unknown_Student"


def test_normalize_part_scores_accepts_supported_shapes():
    assert normalize_part_scores(
        {"P1": 2, "P2": (12, "3"), "P3": [13, 4]}
    ) == {"P1": 2, "P2": 3, "P3": 4}


def test_normalize_part_scores_rejects_non_numeric_scores():
    with pytest.raises(ValueError, match="Invalid score for part"):
        normalize_part_scores({"P1": "not-a-score"})


def test_horizontal_export_appends_rows_and_writes_json(tmp_path):
    first = write_session_artifacts(
        base_dir=tmp_path,
        student_name="Demo Student A",
        date_val="2026-01-15",
        part_scores={"P1": (1, 2), "P2": 3},
        notes="Synthetic note",
        prefix="Example",
        layout="horizontal",
    )
    second = write_session_artifacts(
        base_dir=tmp_path,
        student_name="Demo Student A",
        date_val="2026-02-15",
        part_scores={"P1": 3, "P2": 4},
        prefix="Example",
        layout="horizontal",
        include_json=False,
    )

    with open(first["csv_path"], newline="", encoding="utf-8") as stream:
        rows = list(csv.reader(stream))
    assert rows == [
        ["date", "P1", "P2"],
        ["2026-01-15", "2", "3"],
        ["2026-02-15", "3", "4"],
    ]

    with open(first["json_path"], encoding="utf-8") as stream:
        snapshot = json.load(stream)
    assert snapshot["schema_version"] == 1
    assert snapshot["student_name"] == "Demo Student A"
    assert snapshot["part_scores"] == {"P1": 2, "P2": 3}
    assert "json_path" not in second


def test_vertical_export_escapes_csv_fields_and_flattens_notes(tmp_path):
    result = write_session_artifacts(
        base_dir=tmp_path,
        student_name="Demo, Student",
        date_val="2026-03-01",
        part_scores={"P1": 5},
        notes='Line one, "quoted"\nLine two',
        prefix="Vertical",
        layout="vertical",
        include_json=False,
    )

    with open(result["csv_path"], newline="", encoding="utf-8") as stream:
        rows = list(csv.reader(stream))
    assert rows == [
        ["student", "date", "code", "score", "notes"],
        ["Demo, Student", "2026-03-01", "P1", "5", 'Line one, "quoted" Line two'],
    ]


def test_writer_rejects_unknown_layout(tmp_path):
    with pytest.raises(ValueError, match="Unsupported layout"):
        write_session_artifacts(
            base_dir=tmp_path,
            student_name="Demo Student",
            date_val="2026-04-01",
            part_scores={"P1": 1},
            layout="diagonal",
        )


def test_writer_falls_back_when_posix_file_locking_is_unavailable(tmp_path, monkeypatch):
    monkeypatch.setattr(ARTIFACTS, "_HAVE_FCNTL", False)
    result = write_session_artifacts(
        base_dir=tmp_path,
        student_name="Synthetic Student",
        date_val="2026-05-01",
        part_scores={"P1": 2},
        prefix="Fallback",
        layout="horizontal",
        include_json=False,
    )
    assert Path(result["csv_path"]).is_file()
