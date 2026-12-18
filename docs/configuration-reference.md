# Runtime configuration reference

## Environment variables

The current application reads the following environment variables or uses them in the supplied container configuration.

| Variable | Default / Compose value | Consumer | Description |
|---|---|---|---|
| `APP_HOME` | Compose: `/app/home` | `appHelpers/helpers.py` | Root for persistent database, logs, and generated artifacts. Preferred application data path. |
| `HOME` | Compose: `/app/home` | Python/runtime libraries and path fallback | Used by libraries and as a fallback when `APP_HOME` is not set. |
| `NICEGUI_HOST` | Compose: `0.0.0.0`; local default: `127.0.0.1` | `main.py` | Interface address on which NiceGUI listens. |
| `NICEGUI_PORT` | `8080` | `main.py` | Internal HTTP listening port. |
| `PYTHONPATH` | Compose: `/app` | Python runtime | Makes the application package importable in the container. |
| `MPLCONFIGDIR` | Compose: `/app/home/.matplotlib` | Matplotlib | Writable configuration/cache directory. |
| `XDG_RUNTIME_DIR` | Compose: `/app/home/.runtime` | Runtime libraries | Writable runtime directory. |

The Compose port mapping is currently `8080:8080`. Changing `NICEGUI_PORT` alone does not update the host mapping or health-check URL. For a host-side port change, change the left side of the Compose mapping and keep the container-side port at 8080.

## Application data root

The path resolver uses this precedence:

1. `APP_HOME`, if set.
2. `HOME`, if `APP_HOME` is unset.
3. A project-adjacent `app_home` fallback.

The selected directory is created if needed. The helper then uses:

| Path | Purpose |
|---|---|
| `APP_HOME/StudentDatabase/students20252026.db` | SQLite database. |
| `APP_HOME/StudentDatabase/errorLogs/` | Dated application logs. |
| `APP_HOME/StudentDataFiles/` | Per-student CSV and JSON artifacts. |
| `APP_HOME/json_Files/students.json` | One of the runtime roster candidate paths. |
| `APP_HOME/json_files/students.json` | Alternate-case roster candidate path. |

See [Roster and data lifecycle](roster-and-data-lifecycle.md) for the full roster search order and normalization behavior.

## Local development example

```bash
export APP_HOME="$PWD/.local-app-home"
export NICEGUI_HOST="127.0.0.1"
export NICEGUI_PORT="8080"
python -m StudentDataGUI
```

Keep `.local-app-home/` excluded from version control. Do not point a development process at a production data directory.

## Container example

The checked-in `compose.yaml` provides the default environment and persistent mount. Review [Deployment and operations](deployment-operations.md) before changing the port, host binding, data mount, or runtime environment.

## Configuration changes

When changing configuration:

1. Update the relevant environment variable or Compose setting.
2. Update the documentation and operational examples.
3. Check that the health check uses the same internal port.
4. Verify that the application data mount resolves to the intended host directory.
5. Confirm the container can write to the data and cache directories.
6. Run a synthetic save/retrieval test.
7. Verify that production data is not copied into the development environment.
