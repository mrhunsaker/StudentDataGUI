# Deployment and operations

## Deployment model

The documented deployment uses Podman Compose. The service builds from `Dockerfile.podman`, starts the package with `python -m StudentDataGUI`, publishes port 8080, and persists `APP_HOME` through a host bind mount.

```mermaid
flowchart TD
    A[Host: Podman Compose] --> B[Build Dockerfile.podman]
    B --> C[Container: student-data-gui]
    C --> D[Python virtual environment]
    D --> E[python -m StudentDataGUI]
    E --> F[NiceGUI on 0.0.0.0:8080]
    G[Host ./app_home] <-->|bind mount| H[Container /app/home]
    E --> H
    I[Host browser] -->|localhost:8080| F
```

The container is a deployment convenience, not a complete production security boundary. The application itself does not implement user authentication or role-based access controls.

## Requirements

- Podman.
- A working Podman Compose provider (for example, `podman-compose`).
- Linux host support for the configured SELinux bind-mount label where applicable.
- Sufficient storage for the image, SQLite database, logs, and generated exports.
- A trusted host/network or a separately configured access-control layer.

## Build and start

From the repository root:

```bash
podman compose -f compose.yaml build
podman compose -f compose.yaml up -d
podman compose -f compose.yaml ps
podman compose -f compose.yaml logs -f student-data-gui
```

Open [http://localhost:8080](http://localhost:8080) on the host running the container.

Stop the service while preserving the bind-mounted host directory:

```bash
podman compose -f compose.yaml down
```

The repository also provides a convenience script. It prefers Podman if both Podman and Docker are installed:

```bash
./start.sh start -b -d
./start.sh status
./start.sh logs
./start.sh stop
```

The script supports `start`, `stop`, `restart`, `logs`, `status`, and `clean`. Its `-p/--port` option is parsed but is not wired into the Compose port mapping in the current script. Change the host-side Compose port mapping manually if needed. The current Compose file selects `Dockerfile.podman`; Docker is not the verified deployment path even though the wrapper contains engine detection.

## Configuration reference

The checked-in `compose.yaml` defines:

| Setting | Value | Purpose |
|---|---|---|
| Compose service | `student-data-gui` | Application service name. |
| Container name | `student-data-gui` | Fixed container name. |
| Build file | `Dockerfile.podman` | Container image recipe. |
| Port mapping | `8080:8080` | Host port 8080 to container port 8080. |
| `NICEGUI_HOST` | `0.0.0.0` | Listen on all container interfaces. |
| `NICEGUI_PORT` | `8080` | NiceGUI listen port. |
| `APP_HOME` | `/app/home` | Persistent application data root. |
| `HOME` | `/app/home` | Home directory used by runtime libraries. |
| `MPLCONFIGDIR` | `/app/home/.matplotlib` | Matplotlib cache/config directory. |
| `XDG_RUNTIME_DIR` | `/app/home/.runtime` | Runtime cache directory. |
| Volume | `./app_home:/app/home:Z` | Host persistence and SELinux relabeling. |
| Restart policy | `unless-stopped` | Restart behavior after container exit. |
| Health check | HTTP request to `localhost:8080` | Basic process/HTTP readiness check. |

The health check only verifies that an HTTP request can be made. It does not validate database integrity, authentication, record correctness, or full feature behavior.

## Port changes

The current application listens on container port 8080. To use a different host port, change the left side of the Compose mapping:

```yaml
ports:
  - "8081:8080"
```

Then browse to `http://localhost:8081`. Do not change the right-hand container port unless you also change `NICEGUI_PORT` and the health-check URL.

## Persistent storage

The bind mount maps host `./app_home` to container `/app/home`. Expected paths include:

```text
app_home/
├── StudentDatabase/
│   ├── students20252026.db
│   └── errorLogs/
└── StudentDataFiles/
    └── <sanitized-student-name>/
        ├── <feature>SkillsProgression.csv
        └── <feature>_<timestamp>.json
```

The database is `APP_HOME/StudentDatabase/students20252026.db`. Logs are stored under `APP_HOME/StudentDatabase/errorLogs/`. Generated session artifacts are stored under `APP_HOME/StudentDataFiles/`.

Back up the entire `app_home/` directory. Stop the application before a consistent filesystem/database backup. Protect backups with access controls and encryption appropriate to the data.

## Upgrade procedure

1. Review the release and identify dependency or schema changes.
2. Stop the running service.
3. Back up `app_home/`.
4. Build the new image.
5. Start the service.
6. Inspect health status and logs.
7. Open the application and verify representative feature routes.
8. Verify expected records remain available.
9. Test an approved synthetic save/retrieval workflow.
10. Retain the backup until the upgrade is accepted.

The schema initializer does not migrate an existing database. If the schema changes, apply a separately designed and tested migration before relying on the upgraded application.

## Convenience-script caution

The current `start.sh clean` command calls Compose with `down -v --remove-orphans` and removes matching local images. It is not the normal stop/restart command. Do not use it as a first-line troubleshooting action when preserving data is important. The script's `create_directories` helper also creates legacy `data/`, `database/`, and `logs/` directories; the application data path is governed by `APP_HOME`.

## Diagnostics

```bash
podman compose -f compose.yaml ps
podman compose -f compose.yaml logs --tail=200 student-data-gui
podman inspect student-data-gui
```

For a safe troubleshooting sequence, see [Troubleshooting](troubleshooting.md).

## Security boundary

The default configuration does not supply TLS termination, authentication, role-based authorization, or institutional access controls. Restrict network access at the host/firewall or institutional gateway. If remote access is required, deploy behind an approved reverse proxy or access gateway that provides TLS and identity controls. See [Security, privacy, and accessibility](security-privacy-accessibility.md).
