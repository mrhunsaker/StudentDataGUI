# StudentDataGUI

StudentDataGUI is a Python/NiceGUI application for recording and reviewing instructional progression, assessment results, observations, contact logs, and session notes. It uses SQLite for structured records and can write CSV/JSON session artifacts beneath a configurable application data directory.

The project is intended for educators and teams working with students who are blind or have low vision. It includes feature pages for Abacus, Braille, BrailleNote, CVI progression, digital literacy, iOS/iPadOS, keyboarding, screen-reader skills, observations, contact logs, and session notes.

> **Data protection:** the application can store sensitive education records. The default container configuration does not provide application authentication, role-based access, or TLS termination. Use only within an appropriately protected environment. Never commit a live roster, database, export, backup, or real student information.

## Quick start (Podman)

Requirements:

- Podman
- A Podman Compose provider (for example, `podman-compose`)
- A host directory with sufficient space for the image and persistent application data

From the repository root:

```bash
podman compose -f compose.yaml build
podman compose -f compose.yaml up -d
podman compose -f compose.yaml ps
podman compose -f compose.yaml logs -f student-data-gui
```

Open [http://localhost:8080](http://localhost:8080) on the host running the container.

Stop the service without removing the bind-mounted data:

```bash
podman compose -f compose.yaml down
```

The repository also includes a convenience script:

```bash
./start.sh start -b -d
./start.sh status
./start.sh logs
./start.sh stop
```

The script prefers Podman when it is installed. The checked-in Compose configuration selects `Dockerfile.podman`; Docker execution may require adaptation and is not the documented/verified deployment path.

## Persistent data

The Compose service sets `APP_HOME=/app/home` and bind-mounts host `./app_home` at that path. The application creates its database and generated data beneath this directory:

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

Back up the entire `app_home/` directory. Do not delete it when rebuilding the container image.

The repository does not include a production roster. The tracked `json_Files/students.json.txt` is a Disney-character text placeholder; it is not a JSON input used by the roster loader. Supply operational roster data through a protected runtime location. See [Roster and data lifecycle](docs/roster-and-data-lifecycle.md).

## Documentation

The complete documentation site covers:

- [User workflows and feature reference](docs/user-workflows.md)
- [Application architecture and Mermaid flow diagrams](docs/architecture.md)
- [SQLite data model and persistence](docs/data-model.md)
- [Roster, database, and generated-record lifecycle](docs/roster-and-data-lifecycle.md)
- [Deployment and operations](docs/deployment-operations.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Security, privacy, and accessibility](docs/security-privacy-accessibility.md)
- [Development and testing](docs/development-and-testing.md)
- [Instructional materials library](docs/materials-library.md)
- [Release and operations checklist](docs/release-and-operations-checklist.md)

Build or preview the documentation locally using [these instructions](docs/local-preview.md).

## Run locally for development

The Python package entry point is:

```bash
python -m StudentDataGUI
```

Set a dedicated data directory before launching:

```bash
export APP_HOME="$PWD/.local-app-home"
export NICEGUI_HOST="127.0.0.1"
export NICEGUI_PORT="8080"
python -m StudentDataGUI
```

The declared Python version range is 3.10–3.12. Install runtime dependencies from `requirements.txt`. Some GUI/system dependencies may require operating-system packages; the container build is the most reproducible environment in this repository.

## Tests

Run the pytest suite from the repository root:

```bash
python -m pytest -q
```

See [Development and testing](docs/development-and-testing.md) for test organization, focused test commands, and contribution guidance. Use synthetic data only.

## Accessibility

The application includes Atkinson Hyperlegible font assets and shared theme components. Accessibility must be validated in the running application with keyboard-only interaction and assistive technology; automated tests and the presence of accessible labels do not establish complete conformance. See [Security, privacy, and accessibility](docs/security-privacy-accessibility.md).

## Contributing

1. Create a feature branch.
2. Keep changes focused and add tests.
3. Use parameterized SQL and preserve existing data.
4. Use synthetic fixtures and keep runtime data outside version control.
5. Update documentation when routes, schemas, data paths, or deployment behavior change.
6. Verify the application, documentation build, and relevant accessibility workflows before submitting a pull request.

## License

The application source is distributed under the Apache License 2.0. Individual bundled documents, fonts, logos, and linked instructional resources may have separate licensing and attribution requirements; review each resource independently before redistribution.
