# Architecture and runtime flows

## System boundary

StudentDataGUI is a Python application built with NiceGUI. The browser is the presentation client; application logic executes in the Python process. SQLite is the primary structured store. A separate filesystem artifact layer writes CSV and JSON snapshots beneath `APP_HOME`.

The application is intended for a trusted local or controlled network environment. The supplied Compose configuration publishes the web service on all container interfaces and does not add user authentication, role-based authorization, TLS termination, or tenant isolation.

## Component map

| Component | Responsibility |
|---|---|
| `StudentDataGUI/main.py` | Resolve startup prerequisites, configure logging, initialize storage/schema, register routes, and start NiceGUI. |
| `StudentDataGUI/appPages/` | Feature-specific UI, input validation, persistence calls, history retrieval, and plots. |
| `StudentDataGUI/appTheming/` | Shared page frame, navigation, fonts, branding, and reusable presentation helpers. |
| `StudentDataGUI/appHelpers/helpers.py` | Resolve project and application data paths, create directories, load runtime roster values, and expose shared paths/utilities. |
| `StudentDataGUI/appHelpers/sqlgenerate.py` | Define the SQLite schema and initialize a new database. |
| `StudentDataGUI/appHelpers/artifacts.py` | Normalize assessment-part scores and write per-student CSV/JSON artifacts. |
| `StudentDataGUI/visualScan/` | Browser-side visual-scan coordinate collection and heat-map rendering assets. |
| `StudentDataGUI/appHelpers/instructionMaterials/` | Bundled reference materials presented by the instructional-materials page. |
| `tests/` and `StudentDataGUI/test/` | Automated tests for helpers, assessment pages, and container/application behavior. |

## Process startup

The package entry point is `python -m StudentDataGUI`. The module delegates to `StudentDataGUI.main.main()`.

```mermaid
flowchart TD
    A[Container or Python process starts] --> B[python -m StudentDataGUI]
    B --> C[Import application helpers]
    C --> D[Resolve APP_HOME and DATABASE_PATH]
    D --> E[Change working directory to APP_HOME]
    E --> F[Create data and log directories]
    F --> G[Initialize SQLite schema if database is absent]
    G --> H[Register fonts and shared theme]
    H --> I[Import page modules]
    I --> J[Register NiceGUI routes]
    J --> K[Start NiceGUI HTTP server]
    K --> L[Browser requests a page]
    L --> M[Page callback renders UI]
```

Startup behavior worth knowing:

1. `helpers.py` resolves `APP_HOME` using `APP_HOME`, then `HOME`, then a project-adjacent `app_home` fallback.
2. The helper module creates the application data root and changes the process working directory to it.
3. `main.py` configures a dated log file under `StudentDatabase/errorLogs/`.
4. `initialize_database()` creates the schema only when the database file does not exist. It is not a schema migration system.
5. Page routes are registered centrally in `initialize_ui()`, rather than decorating module-level UI definitions.

## Request and persistence flow

The assessment pages generally use the same lifecycle: select a roster entry, enter a date and assessment-specific values, validate required inputs, persist a session and results, and optionally view historical data or a plot.

```mermaid
flowchart TD
    A[Browser selects feature page] --> B[NiceGUI page callback]
    B --> C[Load runtime roster options]
    C --> D[User enters student, date, scores, notes]
    D --> E{Required fields valid?}
    E -- No --> F[Show field-level validation]
    F --> D
    E -- Yes --> G[Resolve or create Student]
    G --> H[Resolve ProgressType and AssessmentPart]
    H --> I[Create ProgressSession]
    I --> J[Insert assessment-specific results]
    J --> K{Page writes file artifacts?}
    K -- Yes --> L[Normalize scores and sanitize folder name]
    L --> M[Append CSV and write timestamped JSON]
    K -- No --> N[Return to page]
    M --> N
    N --> O[Query history or render plot]
    O --> P[Browser displays results]
```

This diagram represents the common implementation pattern, not a guarantee that every page writes CSV/JSON files. The Abacus, Braille, Digital Literacy, and Screen Reader modules call the shared artifact writer; other modules may persist only to SQLite or use a different result structure.

## Runtime data boundaries

The default Compose configuration sets `APP_HOME=/app/home` and bind-mounts host `./app_home` to that container path.

| Data | Default location | Notes |
|---|---|---|
| SQLite database | `APP_HOME/StudentDatabase/students20252026.db` | Structured records and relationships. |
| Application logs | `APP_HOME/StudentDatabase/errorLogs/` | Dated log files; tracebacks may contain submitted values or internal paths. |
| Generated assessment artifacts | `APP_HOME/StudentDataFiles/<sanitized-student-name>/` | CSV history and optional timestamped JSON snapshots. |
| Runtime roster input | One of the candidate `students.json` paths described in [Roster and data lifecycle](roster-and-data-lifecycle.md). | The tracked Disney-character `.txt` placeholder is not read by the JSON loader. |

Do not assume that the database and filesystem exports are transactionally synchronized. A successful SQLite commit and an artifact write are separate operations. If one succeeds and the other fails, compare the database session with its corresponding CSV/JSON outputs before retrying.

## Route registry

Routes are registered in `StudentDataGUI/main.py`:

| Route | Page |
|---|---|
| `/` | Home |
| `/abacus_skills_ui` | Abacus |
| `/braille_skills_ui` | Braille |
| `/braillenote_skills_ui` | BrailleNote Touch Plus |
| `/contactlog_ui` | Contact log |
| `/cvi_skills_ui` | CVI progression |
| `/digitalliteracy_skills_ui` | Digital literacy |
| `/ios_skills_ui` | iOS / iPadOS |
| `/keyboarding_skills_ui` | Keyboarding |
| `/observations_ui` | Observation notes |
| `/screenreader_skills_ui` | Screen-reader skills |
| `/sessionnotes_ui` | Session notes and trials |
| `/instructionalmaterials` | Instructional materials |

Treat these as application routes, not a versioned public API.

## Architectural constraints

- **Single application process and local SQLite:** the repository does not implement a multi-tenant service architecture or distributed database.
- **No built-in identity layer:** access control must be supplied by a trusted deployment boundary if the application is shared.
- **Separate persistence channels:** database writes and artifact writes can diverge.
- **Schema initialization is not migration:** existing databases are not automatically upgraded by a migration framework.
- **Roster is runtime configuration:** no production class roster should be committed to the repository.
- **Plots are derived views:** a plot should be treated as a visualization of stored records, not as the authoritative record itself.
