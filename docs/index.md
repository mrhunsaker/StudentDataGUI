# StudentDataGUI

StudentDataGUI is a browser-based application for entering and managing student instructional-progression, assessment, observation, and contact records. It uses NiceGUI and SQLite and is packaged as a containerized application.

[Source repository](https://github.com/mrhunsaker/StudentDataGUI) · [Issue tracker](https://github.com/mrhunsaker/StudentDataGUI/issues)

## Quick start

From the repository root, build and start the Podman Compose service:

```bash
podman compose -f compose.yaml build --no-cache
podman compose -f compose.yaml up -d
podman compose -f compose.yaml logs -f student-data-gui
```

Open [http://localhost:8080](http://localhost:8080). Stop the service with:

```bash
podman compose -f compose.yaml down
```

The tracked Compose file selects `Dockerfile.podman`. The README refers to a `start.sh` wrapper, but no such file is present in the current tree; use the Compose commands above.

## Documentation

- [Feature guide](feature-guide.md) — page modules, persistence patterns, generated artifacts, and data handling.
- [Roster, database, and generated-record lifecycle](roster-and-data-lifecycle.md) — roster format and lookup order, runtime paths, artifact layout, backups, and release checks.
- [Deployment and operations](deployment-operations.md) — requirements, container lifecycle, port mapping, backups, diagnostics, and privacy.
- [Application source](https://github.com/mrhunsaker/StudentDataGUI/tree/main/StudentDataGUI)
- [Database schema helpers](https://github.com/mrhunsaker/StudentDataGUI/blob/main/StudentDataGUI/appHelpers/sqlgenerate.py)

## Data protection

Student names, educational records, assessment results, observations, and session notes are sensitive information. The application stores its runtime database and generated artifacts under `APP_HOME`; the supplied Compose file maps that to host `./app_home`. Restrict access to the application and data directory. The default Compose configuration does not provide authentication, TLS termination, or institutional access controls.

**Release review is still required:** the current tracked runtime roster JSON contains 115 conventional-looking name entries whose fictional status has not yet been confirmed. A separate `.txt` fixture contains Disney character names and is not used by the JSON roster loader. Confirm the runtime roster is synthetic and review Git history before treating the repository as free of education records. See [Roster and data lifecycle](roster-and-data-lifecycle.md).
