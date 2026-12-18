# Data model and persistence

## Database location

The SQLite database path is resolved by `StudentDataGUI/appHelpers/helpers.py`:

```text
APP_HOME/
└── StudentDatabase/
    └── students20252026.db
```

The default Compose service sets `APP_HOME=/app/home`, which is mounted from host `./app_home`.

## Entity relationship diagram

The schema is declared in `StudentDataGUI/appHelpers/sqlgenerate.py`. The following diagram reflects the declared foreign-key relationships.

```mermaid
erDiagram
    Student ||--o{ ProgressSession : has
    ProgressType ||--o{ ProgressSession : classifies
    ProgressType ||--o{ AssessmentPart : defines
    ProgressSession ||--o{ AssessmentResult : records
    AssessmentPart ||--o{ AssessmentResult : scored_as
    ProgressSession ||--o{ KeyboardingResult : records
    ProgressSession ||--o{ TrialResult : contains
    ProgressSession ||--o| TrialSessionSummary : summarizes

    Student {
        integer id PK
        text name
        text birthdate
        text notes
    }
    ProgressType {
        integer id PK
        text name UK
        text description
    }
    ProgressSession {
        integer id PK
        integer student_id FK
        integer progress_type_id FK
        text date
        text notes
    }
    AssessmentPart {
        integer id PK
        integer progress_type_id FK
        text code
        text description
    }
    AssessmentResult {
        integer id PK
        integer session_id FK
        integer part_id FK
        integer score
    }
    KeyboardingResult {
        integer id PK
        integer session_id FK
        text program
        text topic
        integer speed
        integer accuracy
    }
    TrialResult {
        integer id PK
        integer session_id FK
        text task
        text lesson
        text session_label
        integer trial_number
        integer score
    }
    TrialSessionSummary {
        integer id PK
        integer session_id FK_UK
        float median
        text notes
    }
```

## Table reference

| Table | Purpose | Important fields |
|---|---|---|
| `Student` | One row per student record. | `id`, `name`, optional `birthdate`, `notes`. |
| `ProgressType` | Catalog of assessment/progression types. | Unique `name`, optional description. |
| `ProgressSession` | Dated event connecting a student to a progress type. | `student_id`, `progress_type_id`, `date`, optional notes. |
| `AssessmentPart` | Part/code catalog scoped to a progress type. | `progress_type_id`, `code`, optional description; the pair is unique. |
| `AssessmentResult` | Score for one assessment part in one session. | `session_id`, `part_id`, nullable integer `score`. |
| `KeyboardingResult` | Keyboarding-specific measurement. | Program, topic, speed, accuracy. |
| `TrialResult` | Individual trial-level observation. | Task, lesson, session label, trial number, optional score. |
| `TrialSessionSummary` | Optional summary for a trial-based session. | Unique session link, median, notes. |

## Relationships and invariants

- A student can have many progress sessions.
- Each progress session references one student and one progress type.
- A progress type can define multiple assessment parts.
- Each assessment result references a session and an assessment part.
- A session can have multiple keyboarding results or trial results where those workflows use them.
- A trial session can have at most one summary row because `TrialSessionSummary.session_id` is declared unique.
- `AssessmentPart` prevents duplicate part codes within a progress type through a composite uniqueness constraint.

The schema does not declare a unique constraint on `Student.name`; application code commonly looks up students by name before inserting them. It also does not encode a database-level constraint that the `AssessmentPart` referenced by an `AssessmentResult` belongs to the same `ProgressType` as the session. Preserve these invariants in application logic and test coverage.

The schema declares foreign keys with cascading deletes. The current connection helper does not explicitly issue `PRAGMA foreign_keys = ON`; SQLite foreign-key enforcement is connection-configurable, so do not assume cascades are enforced unless the connection configuration is updated and verified.

## Session write sequence

For a part-based assessment, page modules generally perform these operations:

1. Find the student by name; insert and commit a student row if no match exists.
2. Find or create the progress type; a newly inserted type is committed.
3. Find or create assessment-part catalog entries; newly seeded parts are committed.
4. Insert and commit the progress-session row.
5. Insert result rows and commit the results.
6. For pages using the artifact helper, append CSV output and write a timestamped JSON snapshot.

The current page helpers commit at several stages rather than wrapping the entire workflow in one explicit transaction. A session row can therefore be committed before all result rows have been written.

```mermaid
sequenceDiagram
    participant UI as NiceGUI page
    participant DB as SQLite
    participant FS as Artifact filesystem
    UI->>DB: SELECT Student by name
    alt Student not found
        UI->>DB: INSERT Student
        UI->>DB: COMMIT
    end
    UI->>DB: SELECT ProgressType
    alt ProgressType not found
        UI->>DB: INSERT ProgressType
        UI->>DB: COMMIT
    end
    UI->>DB: SELECT AssessmentPart catalog
    opt Parts need seeding
        UI->>DB: INSERT OR IGNORE parts
        UI->>DB: COMMIT
    end
    UI->>DB: INSERT ProgressSession
    UI->>DB: COMMIT
    loop Each assessment part
        UI->>DB: INSERT AssessmentResult
    end
    UI->>DB: COMMIT results
    opt Artifact-enabled page
        UI->>FS: Append CSV session output
        UI->>FS: Write timestamped JSON snapshot
    end
    UI-->>UI: Refresh history / plot
```

The database commits and file operations are separate. There is no single transaction coordinating student/type/part creation, the session, result rows, and filesystem exports. A failure partway through can leave a student/type/session without the full expected result set. A failure after the results commit can leave database records without matching CSV/JSON artifacts. Check the session and both persistence channels when reconciling an incomplete save.

## Database initialization and schema changes

`initialize_database()` creates tables when the database file is absent. When the file already exists, it logs that the database is present and does not apply a migration sequence.

For schema changes:

1. Back up the full `APP_HOME` directory.
2. Identify the old and new schema.
3. Write and test an explicit migration against a copy of representative synthetic data.
4. Verify row counts, relationships, and application queries.
5. Deploy the migration with a rollback plan.
6. Retain a verified backup until the upgraded application has been validated.

Do not delete the live database to force initialization in a production environment.

## Data retention and export handling

Names, dates, contact details, notes, assessment scores, and trial-level data can be sensitive education records. Restrict database and export permissions, encrypt backups, avoid copying records into issue reports, and apply the governing retention/deletion policy. CSV and JSON exports are not automatically de-identified.
