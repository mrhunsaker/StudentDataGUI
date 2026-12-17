# Feature guide and application organization

StudentDataGUI is a NiceGUI application organized into page modules. Each page implements a particular instructional assessment, skill progression, observation, or record-keeping workflow. The page entry points are registered by the application and share local SQLite storage and helper utilities.

## Feature areas

| Page module | Purpose indicated by implementation |
|---|---|
| `homepage.py` | Landing page and application navigation. |
| `abacus.py` | Abacus skill progression sessions and part-level results. |
| `braille.py` | Braille skill progression sessions and part-level results. |
| `braillenote.py` | BrailleNote skill progression. |
| `cvi.py` | Cortical/cerebral visual impairment (CVI) assessment/progression records. |
| `digitalliteracy.py` | Digital literacy skill progression. |
| `ios.py` | iOS/device skill progression. |
| `keyboarding.py` | Keyboarding practice records, including program/topic, speed, and accuracy. |
| `screenreader.py` | Screen-reader skill progression. |
| `observations.py` | Dated observation sessions and associated notes. |
| `contactlog.py` | Contact-log sessions and structured results. |
| `sessionnotes.py` | Session notes and trial-level records. |
| `InstructionalMaterials.py` | Access to the instructional materials bundled with the project. |

Exact assessment items and scoring scales are defined in the application code and configured data; they are not interchangeable across page types. Use each page's own prompts and scoring labels.

## Common data workflow

Many progression pages follow a shared persistence pattern:

1. Open or create a student record.
2. Resolve the corresponding progress type (for example, Braille or CVI).
3. Create a dated session, optionally with notes.
4. Record results for the assessment parts shown by that page.
5. Query prior sessions for the selected student and progress type.
6. Review the generated table/visualization and any exported artifacts.

The page modules use helper functions such as `get_or_create_student()`, `get_progress_type_id()`, `create_*_session()`, `insert_*_results()`, and `fetch_*_data_for_student()`. These are implementation functions, not a stable external API.

## Storage and generated artifacts

The application uses SQLite, with its database path provided by the shared `dataBasePath` helper. Session artifact generation is centralized in `appHelpers/artifacts.py`; that module normalizes part scores and writes CSV/JSON snapshots. The application also includes SQL schema/setup helpers in `appHelpers/sqlgenerate.py`.

Back up the persistent application data directory before upgrades, migration, or cleanup. Verify the generated CSV/JSON contents and destination paths before sharing or importing them elsewhere.

## Privacy and deployment

Student names, educational records, assessment results, and session notes are sensitive education records. Use only appropriately authorized data, restrict network access to the application, protect the mounted data directory and backups, and follow applicable school/district privacy and retention requirements. Do not use real student information in screenshots, public issue reports, sample files, or test fixtures.

Before deploying a public or shared instance, review the repository contents and history for any real student records or identifying data. The application documentation does not claim that the default local/container configuration by itself provides institutional compliance or multi-user access control.