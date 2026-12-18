# Roster, database, and generated-record lifecycle

This guide describes where StudentDataGUI reads its roster, where it stores the database, and where it writes session artifacts. It does not include real student names or example education records.

## Roster input

The application helper loads a JSON object containing a `students` array of strings. Each non-empty string is treated as a roster entry; surrounding whitespace is normalized and duplicate strings are removed when the list is loaded.

The loader checks these locations in order:

1. `StudentDataGUI/json_Files/students.json` (package-local)
2. `StudentDataGUI/json_files/students.json`
3. Repository-root `json_Files/students.json`
4. Repository-root `json_files/students.json`
5. `APP_HOME/json_Files/students.json`
6. `APP_HOME/json_files/students.json`

If a roster is found outside the package-local location, the helper may copy it into the package-local location when that destination does not already exist. If no file exists, it attempts to create an empty `students` array.

The current tracked tree does not contain a runtime-path `students.json` roster. It contains `json_Files/students.json.txt`, a text placeholder containing Disney character names. Despite its filename, this is not a JSON file and is not one of the paths used by the roster loader. The application therefore has no committed class roster; provide operational roster data through a protected runtime location.

**Do not commit a live class roster.** Names and other roster identifiers are personal information. Keep operational rosters in a protected application data directory, and use deliberately synthetic, minimal fixtures for tests and public examples.

The Python roster fallback in `StudentDataGUI/appHelpers/roster.py` contains generic/test-style entries. Keep fallback values clearly identified as test data and replace them with approved synthetic values if they are used in demonstrations or tests.

## Runtime storage

The application helper resolves `APP_HOME` from the `APP_HOME` environment variable, then `HOME`, then a fallback `app_home` directory adjacent to the project root. It creates the following persistent locations:

- `APP_HOME/StudentDatabase/students20252026.db` — SQLite database.
- `APP_HOME/StudentDatabase/errorLogs/` — dated application logs.
- `APP_HOME/StudentDataFiles/` — generated per-student files and session artifacts.

The tracked Compose configuration sets `APP_HOME=/app/home` and bind-mounts host `./app_home` to container `/app/home`. Therefore, when using the supplied Compose configuration, runtime records persist in the host repository's `app_home/` directory even though that directory is not part of the tracked source tree.

## Generated session artifacts

The shared artifact helper writes session outputs beneath:

```text
APP_HOME/
└── StudentDataFiles/
    └── <sanitized-student-name>/
        ├── <assessment>SkillsProgression.csv
        └── <assessment>_<timestamp>.json
```

The exact CSV layout depends on the assessment page. Horizontal CSV output has one row per session, with a date column and one column per assessment-part code. Vertical output has one row per part with student, date, code, score, and notes columns. JSON snapshots contain the student name, date, notes, part-score mapping, and `schema_version`.

These files can contain names, assessment outcomes, observations, and free-text notes. Treat the SQLite database, roster, CSV/JSON artifacts, backups, logs, and screenshots as sensitive education records. Restrict filesystem and network access and apply the applicable school/district retention and deletion policies.

## Backup and recovery

1. Stop the application before making a consistent backup.
2. Back up the entire configured `APP_HOME` directory to encrypted, access-controlled storage.
3. Verify that the backup includes the SQLite database and any generated artifacts required for continuity.
4. Test restoration using an approved non-production environment.
5. Delete temporary copies according to the organization's retention policy.

A container image rebuild does not replace the bind-mounted application data. Do not delete `app_home/` during routine rebuilds.

## Repository history and release review

The maintainer reset the repository onto a new root commit after removing the name-bearing roster file. The currently visible `main` branch history begins at a parentless `Initial commit`; the previous name-bearing commit ancestry is not part of that current branch history. The current branch tree contains only the Disney-character `.txt` placeholder, not a runtime JSON roster.

A history rewrite changes repository refs; it cannot recall copies that may already exist in external clones, forks, caches, downloads, or third-party backups. When handling a prior exposure, consider those copies under the applicable incident-response process. For future releases:

- Keep `json_Files/students.json.txt` clearly marked as a Disney-character placeholder; it is a text fixture, not a runtime JSON roster input.
- Keep the Python roster fallback clearly labeled as test data and review new fixtures for real names or identifiers.
- Keep runtime databases, rosters, exports, backups, logs, and screenshots out of source control.
- Use synthetic data for issue reports, tests, tutorials, and screenshots.
- Do not describe the default container configuration as providing authentication, TLS termination, or institutional compliance; the current Compose service publishes the application on the host without those controls.
