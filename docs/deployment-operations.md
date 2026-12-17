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

Open [http://localhost:8080](http://localhost:8080) on the host running the container.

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

Before an upgrade, migration, or cleanup:

1. Stop the service with `podman compose -f compose.yaml down`.
2. Make a protected backup of `app_home/`.
3. Confirm the backup contains the required database and application files.
4. Rebuild/start the service.
5. Verify that expected records are available before deleting the backup.

Do not publish backups or use real student records in issue attachments, screenshots, fixtures, or public examples. Student names, assessment results, observations, and notes may be protected education records.

## Diagnostics

```bash
podman compose -f compose.yaml ps
podman compose -f compose.yaml logs --tail=200 student-data-gui
podman inspect student-data-gui
```

- **Container exits during startup:** inspect the service logs for Python import, dependency, or database initialization errors.
- **Host port is unavailable:** check for another process using port 8080 or remap the host port as described above.
- **Permission or SELinux errors:** check ownership and access permissions on `app_home/`; do not apply broad recursive permission changes without understanding which process needs access.
- **Health check fails:** verify the application is listening on container port 8080 and inspect startup logs.

## Current repository caveats

The tracked `compose.yaml` explicitly selects `Dockerfile.podman`. Use the Podman Compose commands above as the tested/documented path. The README mentions a `start.sh` wrapper, but that script is not present in the current tree; do not rely on commands such as `./start.sh status` or `./start.sh logs` unless the wrapper is added.

The repository currently contains a tracked `app_home/StudentDataFiles/` tree whose naming and record structure may contain identifiable student information. Review the files and their Git history before treating this repository as safe for public distribution. Removing files from the latest commit alone does not erase earlier versions from Git history.
