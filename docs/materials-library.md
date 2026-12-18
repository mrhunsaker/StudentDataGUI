# Instructional materials library

## In-application materials page

The route `/instructionalmaterials` is registered from `StudentDataGUI/main.py` and rendered by `StudentDataGUI/appPages/InstructionalMaterials.py`. It groups learning resources and templates into the following categories:

- Abacus
- Braille
- Screen reader
- Data sheets
- Assessment forms

The page opens most external resources in a new browser tab. Some targets are stored in this repository; others are linked from the separate `mrhunsaker/Materials` repository. A link on the page is a convenience pointer, not a guarantee that an external file is permanently available.

## Bundled resource locations

| Repository path | Resource type |
|---|---|
| `StudentDataGUI/appHelpers/instructionMaterials/` | Abacus, Braille, screen-reader, and related instructional documents. |
| `StudentDataGUI/appHelpers/datasheets/` | Blank vision template, generic data sheets, and progress-monitoring PDF. |
| `StudentDataGUI/appHelpers/visionAssessments/` | Educational vision assessment reference PDF. |
| `StudentDataGUI/appTheming/fonts/` | Atkinson Hyperlegible and JetBrains Mono font files used by the interface. |
| `StudentDataGUI/appHelpers/fonts/` | Duplicate application font assets retained with helper resources. |

The exact filenames can be inspected in the repository tree. Large documents and archives may not be previewable in the browser; download and open them with an appropriate accessible reader.

## Resource selection guidance

- Select a resource that matches the learner's instructional context and the educator's training.
- Confirm that the version and jurisdiction are appropriate before using a guideline or manual.
- Treat forms and templates as prompts for professional practice, not as a substitute for individualized assessment or team judgment.
- Do not upload completed forms containing student information to public issue trackers or repositories.

## Copyright and redistribution

The application source is licensed under Apache License 2.0. That license does not automatically apply to every PDF, DOC, ZIP, font, logo, or externally linked resource. Before copying, modifying, or redistributing a resource:

1. Identify its author/publisher and source.
2. Check the resource's own license or permission statement.
3. Preserve attribution and notices where required.
4. Do not assume that public availability means unrestricted reuse.
5. Prefer linking to the authoritative source when redistribution rights are unclear.

## Updating the library

When adding or replacing a resource:

1. Place the file in the appropriate resource directory or link to its authoritative external location.
2. Verify that the file opens and is accessible.
3. Add a descriptive link label in `InstructionalMaterials.py`.
4. Check that the link target matches the displayed title.
5. Confirm license/permission and attribution requirements.
6. Update this page if the category or resource organization changes.
