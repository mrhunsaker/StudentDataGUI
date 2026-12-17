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

**Do not commit a live class roster.** Names and other roster identifiers are personal information. Keep operational rosters in a protected application data directory, and use a deliberately synthetic, minimal fixture for tests and public examples. Before publishing this repository, confirm that every tracked roster source and every historical version contains only approved synthetic data.

The current repository tree contains one tracked runtime-path `students.json` file with 115 string entries. Its entries resemble conventional personal names; their fictional or real-world status has not been established in this review, so do not treat this file as cleared for public release until its contents are confirmed synthetic. The repository also contains `json_Files/students.json.txt`, a separate text file containing Disney character names. That `.txt` file is not one of the JSON paths used by the roster loader. A Python roster fallback contains generic/test-style entries and should remain clearly labeled as test data. Review all roster sources and Git history before publication.

## Runtime storage

The application helper resolves `APP_HOME` from the `APP_HOME` environment variable, then `HOME`, then a fallback `app_home` directory adjacent to the project root. It creates the following persistent locations:

- `APP_HOME/StudentDatabase/students20252026.db` — SQLite database.
- `APP_HOME/StudentDataFiles/` — generated per-student files and session artifacts.

The tracked Compose configuration sets `APP_HOME=/app/home` and bind-mounts host `./app_home` to container `/app/home`. Therefore, when using the supplied Compose configuration, runtime records persist in the host repository's `app_home/` directory even though that directory is not part of the current tracked file tree.

## Generated session artifacts

The shared artifact helper writes session outputs beneath:

```text
APP_HOME/
└── StudentDataFiles/
    └── <sanitized-student-name>/
        ├── <assessment>SkillsProgression.csv
        └── <assessment>SkillsProgression.json
```

The exact filename prefix and CSV layout depend on the assessment page. The helper supports horizontal session rows and vertical part-level rows. Vertical records can include a student identifier, date, assessment-part code, score, and notes. JSON snapshots may also be written when enabled by the calling page.

These files can contain names, assessment outcomes, observations, and free-text notes. Treat the SQLite database, roster, CSV/JSON artifacts, backups, logs, and screenshots as sensitive education records. Restrict filesystem and network access and apply the applicable school/district retention and deletion policies.

## Backup and recovery

1. Stop the application before making a consistent backup.
2. Back up the entire configured `APP_HOME` directory to encrypted, access-controlled storage.
3. Verify that the backup includes the SQLite database and any generated artifacts required for continuity.
4. Test restoration using an approved non-production environment.
5. Delete temporary copies according to the organization's retention policy.

A container image rebuild does not replace the bind-mounted application data. Do not delete `app_home/` during routine rebuilds.

## Public-repository release checklist

Before publishing or mirroring the repository:

- Confirm that the 115 entries in `StudentDataGUI/json_Files/students.json` are synthetic and approved for publication before treating that file as safe to distribute.
- Keep the Disney-character text fixture clearly marked as non-production test data; its `.txt` extension means it is not a JSON roster input used by the loader.
- Keep the Python roster fallback clearly labeled as test data and review it and other fixtures for real names or identifiers.
- Review Git history, branches, tags, releases, and generated documentation artifacts. Deleting a file from the latest commit does not erase earlier versions.
- Keep runtime databases, rosters, exports, backups, logs, and screenshots out of source control.
- Use synthetic data for issue reports, tests, tutorials, and screenshots.
- Do not describe the default container configuration as providing authentication, TLS termination, or institutional compliance; the current Compose service publishes the application on the host without those controls.
