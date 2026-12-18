# StudentDataGUI documentation

StudentDataGUI is a Python/NiceGUI application for capturing and reviewing instructional progression, assessment, observation, contact-log, and session-note records. SQLite stores structured records; CSV/JSON artifacts may be written beneath `APP_HOME`.

## Start here

- **New users:** [User workflows and feature reference](user-workflows.md)
- **Administrators:** [Deployment and operations](deployment-operations.md)
- **Developers:** [Architecture](architecture.md) and [development/testing](development-and-testing.md)
- **Data stewards:** [Data model](data-model.md), [roster lifecycle](roster-and-data-lifecycle.md), and [security/privacy/accessibility](security-privacy-accessibility.md)

## Quick start

The supported documented container path uses Podman Compose:

```bash
podman compose -f compose.yaml build
podman compose -f compose.yaml up -d
podman compose -f compose.yaml logs -f student-data-gui
```

Open [http://localhost:8080](http://localhost:8080). Stop with `podman compose -f compose.yaml down`.

The repository includes `start.sh` as a convenience wrapper. See [Deployment and operations](deployment-operations.md) for its commands and limitations.

## Documentation map

### User guide

- [User workflows and feature reference](user-workflows.md) — what each page records and how staff use it.
- [Feature implementation notes](feature-guide.md) — page modules, shared helpers, and implementation patterns.
- [Instructional materials library](materials-library.md) — bundled resources, external links, and redistribution considerations.

### Technical reference

- [Architecture and runtime flows](architecture.md) — startup sequence, page routing, request/data flow, and component responsibilities.
- [Data model and persistence](data-model.md) — entity relationships, table definitions, session write sequence, and schema evolution.
- [Artifact format reference](artifact-format-reference.md) — CSV layouts, JSON snapshot fields, naming, and consistency limitations.
- [Roster and data lifecycle](roster-and-data-lifecycle.md) — roster lookup, database and export paths, backups, and release review.
- [Runtime configuration](configuration-reference.md) — environment variables, application paths, and local/container settings.

### Operations and governance

- [Deployment and operations](deployment-operations.md) — container requirements, startup, ports, persistent storage, and diagnostics.
- [Troubleshooting](troubleshooting.md) — common failures and safe recovery.
- [Security, privacy, and accessibility](security-privacy-accessibility.md) — deployment boundary, data minimization, and validation guidance.
- [Accessibility test plan](accessibility-test-plan.md) — repeatable keyboard and screen-reader checks.
- [Known implementation limitations](known-limitations.md) — current gaps, operational caveats, and engineering priorities.
- [Release and operations checklist](release-and-operations-checklist.md) — pre-deployment, backup, validation, and rollback checks.

### Development

- [Development and testing](development-and-testing.md) — environment setup, pytest, feature development, and quality gates.
- [Local documentation preview](local-preview.md) — preview and build the documentation site.

## Data protection notice

Student names, contact details, assessment results, observations, and session notes can be sensitive education records. The default Compose setup does not provide authentication, role-based authorization, or TLS termination. Restrict access to the application and `APP_HOME`, protect backups, and follow applicable institutional policies.

The tracked `json_Files/students.json.txt` file is a Disney-character text placeholder, not a JSON roster input. Operational roster data must be supplied through a protected runtime location and kept out of source control.
