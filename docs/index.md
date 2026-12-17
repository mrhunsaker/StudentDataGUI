# StudentDataGUI

StudentDataGUI is a browser-based graphical application for entering and managing student data. It uses NiceGUI and SQLite for local persistence and is packaged as a containerized application.

[Source repository](https://github.com/mrhunsaker/StudentDataGUI) · [Issue tracker](https://github.com/mrhunsaker/StudentDataGUI/issues)

> **Privacy review required:** the repository contains a tracked `app_home/StudentDataFiles/` tree with student-oriented records. Determine whether any files contain real or identifiable education records before public distribution. See [deployment and privacy notes](deployment-operations.md).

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
- [Deployment and operations](deployment-operations.md) — requirements, container lifecycle, port mapping, backups, diagnostics, and privacy.
- [Application source](https://github.com/mrhunsaker/StudentDataGUI/tree/main/StudentDataGUI)
- [Database schema helpers](https://github.com/mrhunsaker/StudentDataGUI/blob/main/StudentDataGUI/appHelpers/sqlgenerate.py)

## Data and security

The `app_home` directory is bind-mounted into the container and persists across image rebuilds. Back it up before upgrades or cleanup. Restrict access to the application and its data directory; the default Compose configuration does not provide authentication, TLS termination, or institutional access controls.

See the [repository README](https://github.com/mrhunsaker/StudentDataGUI/blob/main/README.md) for additional project context.
