# User workflows and feature reference

This guide describes the feature pages registered in the current application. It explains the implemented workflows and data categories; it does not prescribe instructional goals, assessment validity, or scoring interpretation.

## Navigation and page families

```mermaid
flowchart TD
    H[Home] --> A[Abacus]
    H --> B[Braille]
    H --> BN[BrailleNote]
    H --> C[Contact log]
    H --> CVI[CVI progression]
    H --> DL[Digital literacy]
    H --> IOS[iOS / iPadOS]
    H --> K[Keyboarding]
    H --> O[Observations]
    H --> SR[Screen reader]
    H --> SN[Session notes]
    H --> IM[Instructional materials]
```

## Common assessment workflow

For a typical skill-progression page:

1. Open the desired page from the navigation menu.
2. Select a student from the roster selector.
3. Select the session date.
4. Enter the values displayed for the assessment parts.
5. Add optional notes where the page provides a notes field.
6. Save the session.
7. Select the plot/history action to review previously stored sessions for that student and progression type.

A missing student or date prevents a save on pages that implement the shared required-field validation. The page displays an error near the relevant field. Assessment controls and score ranges are page-specific; do not transfer score meanings from one page to another.

## Feature reference

| Feature | Route | Input and record model | Review/output |
|---|---|---|---|
| Home | `/` | Navigation landing page. | Links to the application modules. |
| Abacus | `/abacus_skills_ui` | Student, date, part-level numeric scores, optional notes. | History and plot; shared CSV/JSON artifact writer. |
| Braille | `/braille_skills_ui` | Student, date, part-level numeric scores, optional notes. | History and plot; shared CSV/JSON artifact writer. |
| BrailleNote | `/braillenote_skills_ui` | Student, date, part-level numeric scores, optional notes. | History and plot. |
| Contact log | `/contactlog_ui` | Guardian/contact name, method, phone/email fields, response, topic, date, notes. | Stored contact entries and plot/history view. |
| CVI progression | `/cvi_skills_ui` | Student, date, part-level numeric scores, optional notes. | History and plot. |
| Digital literacy | `/digitalliteracy_skills_ui` | Student, date, part-level numeric scores, optional notes. | History and plot; shared CSV/JSON artifact writer. |
| iOS / iPadOS | `/ios_skills_ui` | Student, date, part-level numeric scores, optional notes. | History and plot. |
| Keyboarding | `/keyboarding_skills_ui` | Program, topic, speed in WPM, accuracy percentage, student, date, optional notes. | History and plot. |
| Observations | `/observations_ui` | Student, date, required free-text observation notes. | Show all observations for a selected student. |
| Screen reader | `/screenreader_skills_ui` | Student, date, part-level numeric scores, optional notes. | History and plot; shared CSV/JSON artifact writer. |
| Session notes | `/sessionnotes_ui` | Student, date, task/lesson/session label, trial scores, optional median and notes. | Trial history and plot. |
| Instructional materials | `/instructionalmaterials` | Browse reference documents and templates. | Opens linked materials in a new browser tab. |

## Contact-log workflow

The contact-log page records a communication event. The current form includes:

- Guardian/contact name.
- Contact method (Phone, Text, In-Person, Email).
- Phone number and email address fields.
- Response status (for example, answered, message left, unable to leave a message, disconnected).
- General and specific topic classifications.
- Date and free-text notes.

Only enter information that is appropriate for the record and authorized for the application's use. Do not paste an entire email thread or unnecessary sensitive details into the notes field. The implementation includes a prompt that permits copying email content; that does not make unrestricted email storage appropriate.

## Observation workflow

The observation page requires a selected student, date, and observation text. The page provides a way to display observations for the selected student. Use factual, relevant, objective language; distinguish direct observation from interpretation and avoid including unnecessary third-party details.

## Session-notes and trial workflow

The session-notes page supports optional task, lesson, and session labels, a series of trial scores, an optional median, and notes. Trial scores are stored in `TrialResult`; a session-level median/notes record is stored in `TrialSessionSummary`. The current controls use a bounded numeric scale for individual trials. Consult the page's labels and code before interpreting any stored score.

## Keyboarding workflow

The keyboarding page captures a program, topic, typing speed (words per minute), and accuracy percentage for a dated session. The visible numeric controls constrain speed and accuracy to the ranges encoded by the page. These measurements are not interchangeable: speed is a rate, while accuracy is a percentage.

## Plotting and review

Plot actions retrieve prior records for the selected student and progress type. A plot is a derived view of those stored records. If a plot appears incomplete:

1. Confirm the correct student is selected.
2. Confirm that sessions exist for the selected feature.
3. Confirm the dates and score fields were saved.
4. Check the database and relevant artifact directory if the page writes CSV/JSON exports.
5. Review application logs for query or rendering errors.

## Instructional materials

The materials page groups links into Abacus, Braille, Screen Reader, Data Sheets, and Assessment Forms. The repository also bundles selected documents under `StudentDataGUI/appHelpers/instructionMaterials/`, `datasheets/`, and `visionAssessments/`. Some links on the page point to a separate Materials repository; the external target is the source of truth for those files.

The application code is licensed under Apache-2.0, but individual instructional documents, manuals, forms, and bundled third-party materials may have separate terms. Confirm each item's rights and attribution requirements before redistribution.
