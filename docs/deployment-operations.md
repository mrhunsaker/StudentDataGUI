# Deployment and operations

This guide describes the container configuration currently tracked in the repository. The Compose service is named `student-data-gui`; it builds from `Dockerfile.podman`, exposes the NiceGUI service on container port 8080, and bind-mounts `./app_home` to `/app/home`.

## Requirements

- Podman with its Compose provider installed.
- A host with enough disk space for the container image and persistent application data.
- A trusted local machine or network. The current Compose file publishes the application port on the host; it does not configure authentication or TLS.

## Start and stop

Run these commands from the repository root:

```bash
podman compose -f compose.yaml build --no-cache
podman compose -f compose.yaml up -d
podman compose -f compose.yaml ps
podman compose -f compose.yaml logs -f student-data-gui
```

Open `http://localhost:8080` on the host running the container.

Stop the service without deleting persistent data:

```bash
podman compose -f compose.yaml down
```

A rebuild replaces the image, not the bind-mounted `app_home` directory. Do not remove that directory when performing a routine rebuild.

## Port configuration

The Compose mapping is `8080:8080` (host port : container port), and the application listens on container port 8080 via `NICEGUI_PORT=8080`.

If host port 8080 is already in use, change only the left side of the mapping, for example:

```yaml
ports:
  - "8081:8080"
```

Then open `http://localhost:8081`. Keep the container port, `NICEGUI_PORT`, and the health-check URL aligned unless you are deliberately changing the application's internal listening port.

## Persistent data and backups

The volume mapping `./app_home:/app/home:Z` persists application data outside the container. The `:Z` suffix requests a private SELinux label for the bind mount; retain it on SELinux-enforcing Podman hosts unless you have a deliberate alternative labeling strategy.

The application helper resolves `APP_HOME` from the environment and creates:

- `APP_HOME/StudentDatabase/students20252026.db` — SQLite database.
- `APP_HOME/StudentDataFiles/` — generated per-student CSV/JSON artifacts.

With the supplied Compose configuration, both paths are under host `./app_home/`. Back up the entire directory, not just the database.

Before an upgrade, migration, or cleanup:

1. Stop the service with `podman compose -f compose.yaml down`.
2. Make a protected backup of `app_home/`.
3. Confirm the backup contains the database and required generated artifacts.
4. Rebuild/start the service.
5. Verify expected records are available before deleting the backup.

Do not publish backups or use real student records in issue attachments, screenshots, fixtures, or public examples. Student names, assessment results, observations, and notes may be protected education records.

## Diagnostics

```bash
podman compose -f compose.yaml ps
podman compose -f compose.yaml logs --tail=200 student-data-gui
podman inspect student-data-gui
```

- **Container exits during startup:** inspect service logs for Python import, dependency, or database initialization errors.
- **Host port is unavailable:** check for another process using port 8080 or remap the host port as described above.
- **Permission or SELinux errors:** check ownership and access permissions on `app_home/`; do not apply broad recursive permission changes without understanding which process needs access.
- **Health check fails:** verify the application is listening on container port 8080 and inspect startup logs.

## Current repository caveats

The tracked `compose.yaml` explicitly selects `Dockerfile.podman`. Use the Podman Compose commands above as the documented path. The README mentions a `start.sh` wrapper, but that script is not present in the current tree; do not rely on commands such as `./start.sh status` or `./start.sh logs` unless the wrapper is added.

The current tree does not contain a tracked `app_home/StudentDataFiles/` export directory. That directory is created at runtime under the bind-mounted `APP_HOME`. The repository does contain one tracked runtime roster JSON file with 115 conventional-looking name entries whose fictional status has not been confirmed. A separate `.txt` fixture contains Disney character names and is not a JSON input path used by the roster loader. Verify the runtime roster is synthetic and approved for public distribution, and review Git history before concluding that the repository is free of education records. See [Roster and data lifecycle](roster-and-data-lifecycle.md).

The default Compose configuration does not provide authentication, TLS termination, or institutional access controls. Do not expose it directly to an untrusted network or treat the container setup as evidence of institutional compliance.
