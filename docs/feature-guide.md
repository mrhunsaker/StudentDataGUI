# Feature architecture and implementation guide

## Page organization

Feature pages live in `StudentDataGUI/appPages/`. Route registration is centralized in `StudentDataGUI/main.py`; navigation is defined in `StudentDataGUI/appTheming/menu.py`; shared layout, branding, and fonts are managed by `StudentDataGUI/appTheming/theme.py`.

The application currently exposes these page modules:

| Module | Feature | Route |
|---|---|---|
| `homepage.py` | Home and navigation landing page | `/` |
| `abacus.py` | Abacus skills progression | `/abacus_skills_ui` |
| `braille.py` | Braille skills progression | `/braille_skills_ui` |
| `braillenote.py` | BrailleNote Touch Plus skills | `/braillenote_skills_ui` |
| `contactlog.py` | Guardian/family contact records | `/contactlog_ui` |
| `cvi.py` | CVI progression | `/cvi_skills_ui` |
| `digitalliteracy.py` | Digital literacy skills | `/digitalliteracy_skills_ui` |
| `ios.py` | iOS/iPadOS skills | `/ios_skills_ui` |
| `keyboarding.py` | Keyboarding speed and accuracy | `/keyboarding_skills_ui` |
| `observations.py` | Dated observation notes | `/observations_ui` |
| `screenreader.py` | Screen-reader skills | `/screenreader_skills_ui` |
| `sessionnotes.py` | Session notes and trial-based records | `/sessionnotes_ui` |
| `InstructionalMaterials.py` | Resource library | `/instructionalmaterials` |

For end-user instructions and feature-specific fields, see [User workflows](user-workflows.md).

## Shared persistence pattern

Most progression modules implement a similar set of operations:

- `get_connection()` opens a SQLite connection.
- `get_or_create_student()` resolves a student row.
- `get_progress_type_id()` resolves a progress-type catalog entry.
- A page-specific `get_*_parts()` function resolves assessment part codes.
- A `create_*_session()` function inserts a dated session.
- An `insert_*_results()` function writes score rows.
- A `fetch_*_data_for_student()` function retrieves history for display or plotting.

The database schema and relationship diagram are documented in [Data model and persistence](data-model.md). These helper names are implementation details, not a stable external API.

## Assessment-part pages

Abacus, Braille, BrailleNote, CVI, Digital Literacy, iOS/iPadOS, and Screen Reader pages use an assessment-part model. The page defines or retrieves part codes, presents numeric inputs, and stores scores against a session. Several pages constrain values to a 0–3 range; verify the current page implementation before interpreting the scale. A numeric range alone does not define the educational meaning of each value.

Some pages also call `write_session_artifacts()` from `appHelpers/artifacts.py`. That helper writes per-student CSV output and optional timestamped JSON snapshots. It is not used by every feature page.

## Specialized data models

### Keyboarding

Keyboarding records program, topic, typing speed in words per minute, and accuracy percentage in `KeyboardingResult`. Speed and accuracy are different measures and should remain separately labeled in exports and plots.

### Contact log

Contact log records communication metadata and free-text notes through a progress session and assessment-result structure. The current form includes contact method, contact response, general/specific topic, guardian/contact name, phone, email, and notes. Limit free-text content to information needed for the contact record.

### Observations

Observation records use a dated progress session with notes. The page provides a student-specific history view.

### Session notes

Session notes use `TrialResult` for individual task/lesson/session-labeled trial scores and `TrialSessionSummary` for optional median and summary notes. This is distinct from the assessment-part result model.

## Artifact helper

`appHelpers/artifacts.py` centralizes:

1. Filesystem-safe directory-name normalization.
2. Part-score normalization from integers or `(part_id, score)` pairs.
3. Horizontal CSV output (one row per session, one column per part code).
4. Vertical CSV output (one row per part score).
5. Timestamped JSON snapshots with `schema_version: 1`.

Artifacts are derivatives of the database records. They are not written in the same transaction as SQLite, and a sanitized directory name is not anonymization. See [Roster and data lifecycle](roster-and-data-lifecycle.md).

## Theming and accessibility

`appTheming/theme.py` provides the shared frame and reusable card helper. `menu.py` defines the navigation menu. Atkinson Hyperlegible and JetBrains Mono font assets are included. Some forms associate validation messages with inputs using `aria-describedby` and stable IDs; test the rendered experience with keyboard navigation and screen readers rather than assuming every page is equally accessible.

## Visual-scan assets

The `StudentDataGUI/visualScan/` directory contains a visual-scan heat-map JavaScript implementation and sample field-map HTML pages. The current main route registry does not expose a dedicated visual-scan page. Treat these files as supporting assets unless a feature route is added and documented.

## Instructional materials

The resource page is implemented in `appPages/InstructionalMaterials.py`. It links to local bundled assets and to the separate Materials repository. See [Instructional materials library](materials-library.md) for resource organization and licensing cautions.
