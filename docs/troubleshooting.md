# Troubleshooting and diagnostics

## Start with the runtime state

From the repository root:

```bash
./start.sh status
./start.sh logs
```

Or use Compose directly:

```bash
podman compose -f compose.yaml ps
podman compose -f compose.yaml logs --tail=200 student-data-gui
podman inspect student-data-gui
```

The supplied Compose file is configured for Podman and selects `Dockerfile.podman`. Docker compatibility is not guaranteed by the current configuration.

## Common problems

| Symptom | Likely cause | Diagnostic / action |
|---|---|---|
| Container does not start | Image build failure, missing OS dependency, invalid environment, or Python import error. | Inspect build output and container logs. Confirm the selected Dockerfile and dependency installation. |
| Browser cannot connect | Container stopped, host port conflict, firewall, or wrong host binding. | Check Compose status and host port 8080; inspect `NICEGUI_HOST` and `NICEGUI_PORT`. |
| Health check fails | Application did not start or HTTP endpoint is unavailable inside the container. | Inspect startup logs and verify the service listens on container port 8080. |
| Database is missing | Wrong `APP_HOME`, incorrect bind mount, or database initialization failure. | Inspect Compose environment and volume mapping; verify `APP_HOME/StudentDatabase/` is writable. |
| Existing data appears absent | A different `APP_HOME` or host directory is mounted. | Compare the actual mount with host `./app_home`; do not create a new database until the original data path is located. |
| Roster selector is empty | No valid `students.json` exists in any candidate location, or the file is invalid. | Review the roster search order and JSON structure in [Roster and data lifecycle](roster-and-data-lifecycle.md). |
| Save reports validation error | Required student/date or page-specific field is missing. | Correct the field identified by the page; confirm a roster option is selected. |
| Plot is empty | No records for the selected student/progress type, or query/rendering error. | Confirm a successful save and inspect the application log. |
| CSV/JSON export is absent | Page does not use the artifact helper, file permission issue, or artifact write failure. | Confirm the feature's documented output behavior and inspect `APP_HOME/StudentDataFiles/` and logs. |
| Permission denied on mounted storage | Host ownership, rootless UID mapping, or SELinux label issue. | Inspect host directory ownership and SELinux context. Avoid broad recursive permission changes. |
| Font/rendering issue | Font registration or fontconfig cache problem. | Inspect logs; verify font assets and writable `APP_HOME` cache paths. |

## Verify the runtime data path

The default Compose configuration sets:

```yaml
APP_HOME: /app/home
volumes:
  - ./app_home:/app/home:Z
```

Expected host-side locations include:

```text
./app_home/
├── StudentDatabase/
│   ├── students20252026.db
│   └── errorLogs/
└── StudentDataFiles/
    └── <sanitized-student-name>/
```

The exact content depends on which features have been used. Do not delete or rename this directory during routine image rebuilds.

## Roster file diagnostics

The loader checks these locations in order:

1. `StudentDataGUI/json_Files/students.json`
2. `StudentDataGUI/json_files/students.json`
3. Repository-root `json_Files/students.json`
4. Repository-root `json_files/students.json`
5. `APP_HOME/json_Files/students.json`
6. `APP_HOME/json_files/students.json`

It expects a JSON object with a `students` array (or a JSON list). Non-string values are ignored; whitespace is normalized and duplicate names are removed. If no file is found, the helper attempts to create an empty package-local JSON roster. The Disney-character `students.json.txt` placeholder is not parsed by this loader.

## Safe recovery procedure

1. Stop the service.
2. Identify the exact host `APP_HOME` directory currently mounted.
3. Make a protected copy before changing permissions, files, or database state.
4. Inspect logs and verify the SQLite database is readable.
5. Test recovery or repair on a copy, not on the only production database.
6. Restart and validate a small set of expected records.
7. Preserve the original backup until recovery is confirmed.

Do not use `./start.sh clean` as a routine troubleshooting step without reading the script: its cleanup path invokes Compose with volume removal and deletes matching local images. Prefer stopping the service and rebuilding explicitly when you need to preserve application data.
