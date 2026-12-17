# StudentDataGUI

StudentDataGUI is a browser-based graphical application for entering and managing student data. It uses the NiceGUI Python framework and SQLite for local persistence, and is packaged to run in a container so the runtime environment is reproducible.

[Source repository](https://github.com/mrhunsaker/StudentDataGUI) · [Issue tracker](https://github.com/mrhunsaker/StudentDataGUI/issues)

## Quick start

Podman Compose is the documented recommended runtime. From the repository root, build and start the application:

```bash
podman compose -f compose.yaml build --no-cache
podman compose -f compose.yaml up -d
podman compose -f compose.yaml logs -f
```

Open [http://localhost:8080](http://localhost:8080) after the container starts. Stop the service with:

```bash
podman compose -f compose.yaml down
```

For Docker, use the equivalent `docker compose` commands after checking the Dockerfile selection in `compose.yaml`. The repository README also refers to a `start.sh` wrapper, but no `start.sh` file is present in the current repository tree; use the Compose commands above unless that script is added.

## Configuration and data

The application listens on port 8080 by default. If that port is already occupied, update the host/container port mapping and the `NICEGUI_PORT` environment setting in `compose.yaml` together.

Persistent application data is stored in the `app_home` directory at the project root and is mounted into the container. Treat this directory as application data: back it up before upgrades, migrations, or cleanup operations. Do not delete it when you only intend to rebuild the container image.

## Manual container commands

Build without using the wrapper:

```bash
podman compose -f compose.yaml build --no-cache
```

Start and follow logs:

```bash
podman compose up -d
podman compose logs -f
```

Use `docker compose` in place of `podman compose` when using Docker.

## Troubleshooting

- **Port conflict:** choose another value for `NICEGUI_PORT`.
- **Permission errors:** check ownership and write permissions on the persistent data directory. The README also discusses legacy data/log directory permissions; verify the actual mounted paths before changing ownership.
- **Container build/start failure:** inspect `./start.sh logs`, then rebuild using the clean operation and start again.
- **Application unavailable:** check `./start.sh status`, confirm the container is running, and verify the port mapping.

## Security and privacy

Student records can contain sensitive personal information. Keep the application on a trusted machine or network, restrict access to the host and its persistent data directory, and follow your organization's student-record privacy and retention requirements. The documentation here does not imply that the application is a hosted or institutionally managed service.

See the [repository README](https://github.com/mrhunsaker/StudentDataGUI/blob/main/README.md) for the full installation notes and [issues](https://github.com/mrhunsaker/StudentDataGUI/issues) for support.

## Feature and implementation guide

- [Feature guide](feature-guide.md) — page modules, common persistence pattern, artifacts, and data handling.
- [Application source](https://github.com/mrhunsaker/StudentDataGUI/tree/main/StudentDataGUI)
- [Database schema helpers](https://github.com/mrhunsaker/StudentDataGUI/blob/main/StudentDataGUI/appHelpers/sqlgenerate.py)


## Feature and implementation guide

- [Feature guide](feature-guide.md) — page modules, common persistence pattern, artifacts, and data handling.
- [Application source](https://github.com/mrhunsaker/StudentDataGUI/tree/main/StudentDataGUI)
- [Database schema helpers](https://github.com/mrhunsaker/StudentDataGUI/blob/main/StudentDataGUI/appHelpers/sqlgenerate.py)
