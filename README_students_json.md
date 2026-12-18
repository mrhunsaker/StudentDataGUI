# Runtime roster configuration

StudentDataGUI reads an optional JSON roster at runtime. The repository does not need to contain a production roster. The tracked `json_Files/students.json.txt` file is a Disney-character text placeholder and is not parsed by the application.

## JSON format

Provide a UTF-8 JSON file containing an object with a `students` array of strings:

```json
{
  "students": [
    "Example Student A",
    "Example Student B"
  ]
}
```

Use synthetic names in tests and documentation. For real deployments, place the roster in an access-controlled runtime data location and do not commit it.

## Search order

The loader in `StudentDataGUI/appHelpers/helpers.py` checks the first existing path in this order:

1. `StudentDataGUI/json_Files/students.json`
2. `StudentDataGUI/json_files/students.json`
3. Repository-root `json_Files/students.json`
4. Repository-root `json_files/students.json`
5. `APP_HOME/json_Files/students.json`
6. `APP_HOME/json_files/students.json`

When a roster is found outside the package-local location, the helper attempts to copy it to `StudentDataGUI/json_Files/students.json` for subsequent reads. If no candidate exists, it attempts to create an empty package-local roster. A read-only application image or filesystem may prevent that creation/copy operation; in that case, check the application log and supply a readable runtime roster.

## Normalization behavior

- The loader accepts an object with a `students` array or a top-level JSON list.
- Non-string array entries are ignored.
- Leading/trailing whitespace is removed and internal whitespace is collapsed.
- Empty values are ignored.
- Duplicate strings are removed while preserving the first occurrence order.

The roster is used to populate the student selector. It is not a replacement for the `Student` table in SQLite: session persistence resolves or creates a database student record as needed.

## Operational cautions

- Keep production roster files outside Git.
- Restrict read permissions to authorized application users.
- Back up roster inputs according to institutional policy.
- Do not put names or other identifiers in screenshots, test fixtures, issue reports, or documentation.
- If the roster appears empty, inspect the actual `APP_HOME`, file permissions, JSON syntax, and application logs.
- See [Roster and data lifecycle](docs/roster-and-data-lifecycle.md) for storage, generated exports, and backup procedures.
