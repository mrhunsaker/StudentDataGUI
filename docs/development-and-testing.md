# Development and testing

## Development environment

The project is a Python package named `StudentDataGUI`. The package entry point is:

```bash
python -m StudentDataGUI
```

The supported Python range declared in `pyproject.toml` is Python 3.10 through 3.12. Runtime dependencies are listed in `requirements.txt`; the Poetry metadata and development tools are configured in `pyproject.toml`.

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate with:

```powershell
.\.venv\Scripts\Activate.ps1
```

The project includes Linux-oriented GUI/system dependencies such as PyGObject and PyCairo. A local environment may need OS packages before pip installation succeeds. The container build is the most reproducible environment represented by the repository.

## Start locally

Set a dedicated data directory before launching:

```bash
export APP_HOME="$PWD/.local-app-home"
export NICEGUI_HOST="127.0.0.1"
export NICEGUI_PORT="8080"
python -m StudentDataGUI
```

Open `http://127.0.0.1:8080`. Keep the local data directory out of version control. The application creates its database, logs, and generated artifacts beneath `APP_HOME`.

For container workflows, see [Deployment and operations](deployment-operations.md).

## Test layout

| Location | Purpose |
|---|---|
| `tests/` | Default pytest discovery directory, containing helper, schema, feature, minimal-startup, and container-oriented test modules. |
| `StudentDataGUI/test/` | Additional page-focused tests retained alongside the application package; these are outside the configured default `testpaths`. |
| `pytest.ini` | Sets `testpaths = tests`; the current `python_paths` setting should be checked against the installed pytest version/configuration. |
| `scripts/check_imports.py` | Import-check utility. |
| `scripts/import_theme.py` | Theme-related import/setup utility. |

Run the repository tests from the project root:

```bash
python -m pytest -q
```

Run a focused test module:

```bash
python -m pytest -q tests/test_helpers.py
python -m pytest -q tests/test_sqlgenerate.py
python -m pytest -q tests/test_abacus.py
```

The default `pytest.ini` discovery path is `tests/`; the additional `StudentDataGUI/test/` directory is not included by default. Some older diagnostic modules (notably `tests/test_minimal.py` and `tests/test_container.py`) use standalone-style functions that return booleans rather than consistently using pytest assertions. The container diagnostic also refers to legacy paths such as `/app/data` and older environment assumptions rather than the current `APP_HOME` layout, and its route checks predate centralized route registration. Treat these modules as diagnostics that need modernization, not as authoritative release gates. See [Known implementation limitations](known-limitations.md).

The current `.github/workflows/` contains the documentation build/deploy workflow; it does not automatically run the application pytest suite. Run tests locally or add a separate test workflow before relying on automated CI as a code-quality gate. A test passing in a local environment does not prove that the container image, browser interactions, deployment permissions, or production data handling are correct.

## Recommended test layers

```mermaid
flowchart TD
    A[Change proposed] --> B[Formatting and static checks]
    B --> C[Unit tests: helpers and score normalization]
    C --> D[Database tests: schema and CRUD]
    D --> E[Page tests: validation and persistence]
    E --> F[Container build and startup test]
    F --> G[Browser smoke test]
    G --> H[Keyboard and screen-reader review]
    H --> I[Documentation build]
    I --> J[Release review]
```

Use synthetic data only. Tests should not require a real roster, production database, or actual student contact information.

## Adding a feature page

A typical new page requires coordinated changes:

1. Create a page module in `StudentDataGUI/appPages/`.
2. Add a route registration in `StudentDataGUI/main.py`.
3. Add a navigation item in `StudentDataGUI/appTheming/menu.py`.
4. Define or reuse a progress type and assessment-part catalog.
5. Implement required-field validation and persistence.
6. Add history/review behavior if appropriate.
7. Add focused tests for valid saves, invalid input, and retrieval.
8. Add documentation to the feature reference and data model if the schema changes.
9. Review accessibility of labels, error messages, keyboard order, and dialogs.

Keep page-specific scoring semantics explicit. Do not reuse a score range merely because another page has similar-looking numeric controls.

## Database changes

The schema is currently declared in `StudentDataGUI/appHelpers/sqlgenerate.py`. The startup initializer creates a new database but does not migrate an existing one. Any schema change must include a deliberate migration strategy and tests against a copy of synthetic prior-version data. See [Data model and persistence](data-model.md).

## Artifact writer changes

The shared artifact writer is in `StudentDataGUI/appHelpers/artifacts.py`. Its public entry point is `write_session_artifacts()`. Tests should cover:

- Name/path sanitization, including empty and reserved-character inputs.
- Normalization of integer scores and tuple/list `(part_id, score)` values.
- Horizontal CSV header/row behavior.
- Vertical CSV quoting and notes normalization.
- JSON snapshot fields and schema version.
- Behavior when filesystem writes fail.
- Concurrent writes where the target platform supports advisory file locking.

Do not assume CSV and SQLite writes are atomic as a single unit.

## Documentation workflow

Documentation is built with Zensical using `mkdocs.yml`. Preview and build commands are documented in [Local preview](local-preview.md). GitHub Actions builds the site and deploys it to GitHub Pages when documentation-related paths change on the configured branches.

Before merging documentation:

1. Check all relative links and route names against the current source.
2. Keep examples synthetic.
3. Render Mermaid diagrams in the built site.
4. Run the docs workflow and inspect the published site.
5. Avoid documenting behavior that is only proposed or planned.

## Contribution quality checklist

- Add tests with the change.
- Keep database operations parameterized.
- Preserve existing data unless a migration explicitly transforms it.
- Keep runtime data, local databases, logs, exports, and generated files out of commits.
- Use clear, descriptive labels and field-level validation.
- Document score ranges and units.
- Verify keyboard and screen-reader interaction.
- Update documentation when routes, schema, storage paths, dependencies, or deployment behavior change.


## Automated test workflow

The `.github/workflows/tests.yml` workflow runs on pushes and pull requests targeting `main`. It installs the lightweight pytest runner, executes the isolated artifact-helper regression tests, and compiles the application Python source to catch syntax errors. The first test slice deliberately targets the standard-library-only artifact module so it does not need a production database, live roster, GUI display server, or student data.

Run the same checks locally:

```bash
python -m pip install pytest
python -m pytest
python -m compileall -q StudentDataGUI/appHelpers StudentDataGUI/appPages StudentDataGUI/appTheming StudentDataGUI/main.py
```

The older modules directly under `tests/` and the page-specific modules under `StudentDataGUI/test/` are retained as legacy diagnostics/integration tests. They are deliberately excluded from the default `tests/unit` collection until their import paths, database isolation, and UI fixtures are modernized. The boolean-returning environment diagnostic functions have been renamed so they cannot be mistaken for assertion-based pytest tests.
