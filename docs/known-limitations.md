# Known implementation limitations

This page records behavior visible in the current repository implementation. It is intended to distinguish implemented capabilities from assumptions that should not be made about the application.

## Security and deployment

- The application does not implement built-in authentication, role-based authorization, tenant isolation, or application-level audit logging.
- The default Compose configuration publishes the service on host port 8080 and binds NiceGUI to all container interfaces. Restrict access through the host/network boundary.
- The checked-in deployment is Podman-oriented and selects `Dockerfile.podman`. Docker engine detection exists in the convenience script, but Docker is not the verified deployment path.
- The HTTP health check confirms that an HTTP request succeeds; it does not validate database integrity, authorization, record correctness, or all feature routes.

## Persistence and data integrity

- SQLite schema initialization creates tables when the database file is absent. It does not migrate an existing database when the schema changes.
- The session write sequence commits data in several helper calls. Student/type/part/session rows may be committed before all result rows are saved.
- Database commits and CSV/JSON file writes are not one atomic transaction. A database record can exist without its corresponding export, or an incomplete save can leave partially written data.
- The schema declares foreign keys, but the connection helpers do not explicitly enable SQLite foreign-key enforcement with `PRAGMA foreign_keys = ON`. Verify this before relying on cascade behavior.
- The `Student.name` column is not unique at the schema level. Application helpers look up by name before inserting, but concurrent requests could still create duplicates.
- The schema does not enforce that an assessment part belongs to the same progression type as the session referencing it; application logic is responsible for that consistency.
- CSV output is a derivative export, not a canonical database. Horizontal CSV files write their header only once; changes to part codes/order can make later rows incompatible with an existing header.

## Artifact writer

- JSON snapshot filenames use local timestamps with one-second resolution. Repeated writes for the same student and feature in the same second can target the same path.
- On non-POSIX systems, the artifact helper's advisory file-locking behavior is unavailable.
- Sanitizing a student name for a directory path does not anonymize the name or the data inside the file.
- The artifact writer is used by selected assessment pages, not every feature. Check [Artifact format reference](artifact-format-reference.md) and [User workflows](user-workflows.md).

## Roster behavior

- The runtime roster loader checks several candidate locations and attempts to copy a found external roster into the package-local path.
- If no roster is found, the helper attempts to create an empty package-local JSON file. A read-only source directory may prevent this operation.
- The tracked Disney-character `students.json.txt` is a text placeholder, not a JSON file consumed by the loader.
- The Python `roster.py` file is a legacy/test fallback; it is not the authoritative runtime roster source.

## Convenience script

- `start.sh` parses `-p/--port`, but the current implementation does not apply that value to the Compose port mapping.
- `start.sh clean` invokes Compose with `down -v --remove-orphans` and removes matching local images. It should not be used as a routine stop/restart operation.
- The script's directory setup creates legacy `data/`, `database/`, and `logs/` directories. The application uses `APP_HOME` for its actual database and exports.

## Testing and automation

- The default pytest discovery path is `tests/`; `StudentDataGUI/test/` is not included by the current `testpaths` setting.
- Some diagnostic test modules use standalone-style return values instead of pytest assertions.
- The container diagnostic includes legacy path/environment assumptions and route checks that predate centralized route registration.
- The current GitHub Actions workflow builds and deploys documentation; it does not run the application pytest suite.
- Automated tests do not replace browser, keyboard, screen-reader, backup/restore, and security validation.

## Unrouted visual-scan assets

The repository includes `StudentDataGUI/visualScan/` JavaScript and HTML assets, but the current central route registry does not expose a dedicated visual-scan page. Do not advertise this as an available application workflow until a route and end-user flow are implemented and tested.

## How to address these limitations

Treat these items as candidates for future engineering work. Prioritize data integrity, authentication/access control, explicit migrations, automated application CI, and accessibility validation before broad or remote deployment. Any behavior change should include tests, a migration plan where applicable, and corresponding documentation updates.
