# CSV and JSON artifact formats

## Overview

Some assessment pages call the shared writer `write_session_artifacts()` in `StudentDataGUI/appHelpers/artifacts.py`. The helper writes files beneath:

```text
APP_HOME/StudentDataFiles/<sanitized-student-name>/
```

The output files are derivative exports. SQLite remains the structured application store. Not every feature page uses this writer; confirm the feature's behavior in [User workflows](user-workflows.md).

## Output paths

Unless overridden by the calling page, the CSV filename is:

```text
<prefix>SkillsProgression.csv
```

When JSON snapshots are enabled, the JSON filename is:

```text
<prefix-lowercase>_YYYY-MM-DD_HH-MM-SS.json
```

The timestamp uses local system time and has one-second resolution. A repeated write for the same student and prefix within the same second can resolve to the same JSON path and replace the earlier snapshot. Do not treat these filenames as globally unique identifiers.

## Score normalization

The writer accepts a mapping of assessment-part code to one of:

- An integer-like score.
- A two-item tuple `(part_id, score)`.
- A two-item list `[part_id, score]`.

The helper drops the part ID from the exported mapping and converts the score to an integer. A value that cannot be converted raises `ValueError`.

The folder name is normalized by collapsing whitespace, stripping leading/trailing spaces and dots, and replacing filesystem-reserved characters with underscores. This is path-safety normalization, not anonymization or pseudonymization.

## Horizontal CSV layout

Horizontal layout writes one row per session. The header contains `date` followed by the score codes in the order supplied by the page.

Synthetic illustration:

```csv
date,P1_1,P1_2,P1_3
2025-01-15,2,3,1
2025-02-12,3,3,2
```

This layout is convenient for spreadsheet review and repeated measurements when the set and order of assessment-part codes remain stable. The writer writes the header only when the file does not already exist. If a later page version changes the set or order of part codes, an existing CSV may no longer align with the current code set; archive or version the export deliberately rather than assuming automatic schema migration.

## Vertical CSV layout

Vertical layout writes one row per assessment part. The header is:

```csv
student,date,code,score,notes
```

Synthetic illustration:

```csv
Example Student A,2025-01-15,P1_1,2,Initial practice
Example Student A,2025-01-15,P1_2,3,Initial practice
```

The vertical writer flattens newline characters in notes and quotes values containing commas or quotation marks. This format is suitable for long-form analysis and grouping by student, date, or part code.

## JSON snapshot structure

Each snapshot contains:

```json
{
  "student_name": "Example Student A",
  "date": "2025-01-15",
  "notes": "Synthetic example note",
  "part_scores": {
    "P1_1": 2,
    "P1_2": 3
  },
  "schema_version": 1
}
```

Field definitions:

| Field | Type | Meaning |
|---|---|---|
| `student_name` | string | Sanitized display value used for the student folder. |
| `date` | string | Session date passed by the calling page; parsing/format validation is not performed by the artifact helper. |
| `notes` | string or null | Optional session notes. |
| `part_scores` | object | Assessment-part code to integer score. |
| `schema_version` | integer | Snapshot format version; currently `1`. |

The JSON writer creates a new timestamp-named file rather than appending to a JSON collection. Consumers should validate `schema_version` and tolerate future format changes.

## Write behavior and consistency

- CSV rows are appended.
- JSON snapshots are written as individual files.
- On POSIX platforms, the helper attempts advisory file locking for writes.
- On platforms without `fcntl`, the lock is a no-op.
- The SQLite transaction and file writes are not atomic together.
- A successful database save does not prove that all file artifacts were written.
- A sanitized folder name can still contain identifying information.

If an export is missing or inconsistent, compare the session in SQLite with the expected CSV/JSON output and inspect application logs. Do not re-run a save blindly if doing so could create a duplicate session.

## Safe use

Use synthetic values in examples and tests. Protect real exports as education records. Before sharing an artifact, remove or transform direct identifiers only through an approved de-identification process; changing the directory name alone is insufficient.
