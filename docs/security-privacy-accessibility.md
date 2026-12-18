# Security, privacy, and accessibility

## Security model and deployment boundary

StudentDataGUI stores sensitive education-related information, including student names, assessment scores, dates, contact details, observations, and free-text notes. Treat the database, roster, CSV/JSON exports, backups, and logs as sensitive records.

The current Compose configuration:

- Binds the application to `0.0.0.0` inside the container.
- Publishes container port 8080 on host port 8080.
- Persists `APP_HOME` through a host bind mount.
- Includes a basic HTTP health check.
- Does not configure application authentication, role-based authorization, TLS termination, audit logging, or tenant separation.

A bridge network and container boundary are not substitutes for an identity/access-control layer. Do not expose the default deployment directly to the public internet or an untrusted network.

## Data-flow boundary

```mermaid
flowchart LR
    U[Authorized staff browser] -->|HTTP on trusted network| APP[NiceGUI application]
    APP --> DB[(SQLite database)]
    APP --> FS[APP_HOME exports and logs]
    ADM[Authorized administrator] -->|Protected backup process| BK[Encrypted backup storage]
    DB --> ADM
    FS --> ADM
    X[Untrusted network] -. no direct access intended .-> APP
```

The diagram is a recommended deployment boundary, not a claim that the repository configures all of these controls.

## Minimum operational controls

Before using real records:

1. Restrict network access to approved staff and devices.
2. Place the service behind an appropriately configured reverse proxy or institutional gateway if remote access is required.
3. Provide TLS and an authentication/authorization layer outside the current application unless separately implemented and tested.
4. Limit filesystem permissions on `APP_HOME` and host backups.
5. Encrypt backups and protect backup credentials.
6. Establish retention, correction, export, and deletion procedures.
7. Keep application logs and crash reports within the same protection boundary as the underlying records.
8. Use unique staff accounts and least privilege in the surrounding infrastructure.
9. Test recovery from backup.
10. Review applicable institutional policies and legal obligations before deployment.

This guide is operational guidance, not a certification or legal compliance assessment.

## Data minimization

- Use only the fields needed for the instructional or administrative purpose.
- Avoid placing unnecessary personally identifying details in free-text notes.
- Do not paste full email threads into contact notes unless explicitly authorized and necessary.
- Prefer approved study/class codes in demonstrations and test fixtures.
- Do not include real records in screenshots, sample databases, bug reports, logs attached to issues, or public documentation.
- Keep runtime rosters outside the tracked source tree.

The tracked `json_Files/students.json.txt` is a Disney-character text placeholder. It is not a JSON file and is not consumed by the runtime roster loader. The repository does not need a committed production roster.

## File and database handling

The database and generated exports are separate persistence channels. CSV/JSON files may contain direct identifiers and assessment details. A sanitized folder name is not de-identification. File-name sanitization only replaces filesystem-reserved characters; it does not anonymize a student.

Protect:

- `APP_HOME/StudentDatabase/students20252026.db`
- `APP_HOME/StudentDatabase/errorLogs/`
- `APP_HOME/StudentDataFiles/`
- Any external `students.json` roster input.
- Backups, copied exports, temporary files, and screenshots.

When deleting or exporting records, check both SQLite and filesystem artifacts. Follow approved retention and deletion procedures.

## Accessibility implementation and validation

The application uses NiceGUI and includes the Atkinson Hyperlegible font files, shared theme components, keyboard-focus and error-description attributes in several forms, and page-specific dialogs and controls. Accessibility behavior is not guaranteed solely by the presence of these assets or attributes.

Validate the actual rendered application with:

- Keyboard-only navigation, including menu expansion, forms, dialogs, and chart controls.
- A screen reader such as NVDA on Windows and/or VoiceOver on macOS/iOS.
- Visible focus indicators at every interactive control.
- Correct accessible names, roles, states, and error associations.
- Logical heading and landmark structure.
- Dialog focus entry, containment, close behavior, and return focus.
- Status/error announcements without relying on color alone.
- Browser zoom and high-contrast/forced-colors settings.
- Plot alternatives or textual summaries for information conveyed visually.

Known risk areas to test include dynamic notifications, Plotly charts, dialogs, custom JavaScript, and controls generated from assessment-part catalogs. The repository's current automated tests do not constitute a complete assistive-technology audit.

## Incident and release checklist

If sensitive data is accidentally committed or exposed:

1. Restrict access and stop further publication where possible.
2. Notify the responsible institutional privacy/security contact.
3. Follow the organization's incident response and notification policy.
4. Remove the exposed data from active branches and releases.
5. Review all repository refs, forks, caches, Actions artifacts, Pages deployments, and downloaded copies. The current `main` branch was reset to a new root commit; that rewrite removes the old commit ancestry from the current branch but cannot revoke external copies already fetched by others.
6. Rotate credentials if any were included.
7. Document remediation and verify that new test fixtures are synthetic.

The current visible branch history begins at a parentless `Initial commit`, and the current branch tree contains no runtime roster JSON. Continue to review newly added files and generated artifacts before release.
