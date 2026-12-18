# Accessibility test plan

## Purpose

This plan provides a repeatable manual validation procedure for the running StudentDataGUI interface. The application uses NiceGUI and includes Atkinson Hyperlegible font assets and some ARIA associations, but those implementation details do not establish conformance. Test the rendered application with the actual browsers and assistive technologies used by staff.

## Test environment

Record:

- Application commit/release.
- Operating system and version.
- Browser and version.
- Screen reader and version, if applicable.
- Display scaling and browser zoom.
- Keyboard-only versus pointer-assisted operation.
- Any external authentication gateway or reverse proxy in the deployment.

Use a test database and synthetic roster. Do not perform accessibility testing with real student data unless specifically authorized.

## Keyboard-only test matrix

| Area | Test | Expected result |
|---|---|---|
| Initial load | Load the homepage and begin navigating with Tab. | Focus is visible and follows a logical reading/interaction order. |
| Navigation | Reach and activate every menu item using keyboard controls. | Each destination can be opened without a pointer. |
| Page forms | Move through student, date, score, and notes controls. | Every input can receive focus and has a meaningful accessible name. |
| Required fields | Submit with required fields empty. | The error is visible, programmatically associated with the field, and focus remains usable. |
| Numeric controls | Change score values using keyboard input. | Values can be entered and constrained values are communicated. |
| Save action | Save a synthetic session using keyboard only. | Save can be activated and the result/status is communicated. |
| Plot action | Open a plot or history view. | Controls remain keyboard-operable; chart content has an equivalent text summary where needed. |
| Dialogs | Open and close observation/history dialogs. | Focus enters the dialog, remains usable, and returns to the triggering control on close. |
| Zoom | Test at 200% and 400% where supported. | Content remains usable without loss of essential controls or information. |
| Contrast | Test high-contrast/forced-colors settings. | Focus, labels, errors, and controls remain perceivable. |

## Screen-reader test matrix

Test at minimum with the screen reader/browser combinations supported by the deployment environment. Examples include NVDA with Firefox or Chrome on Windows and VoiceOver with Safari on macOS.

- Confirm page title and heading structure.
- Confirm the navigation menu's expanded/collapsed state is announced.
- Confirm each input's label, role, and required state.
- Confirm validation messages are announced and associated with the relevant control.
- Confirm dynamic save notifications are announced.
- Confirm dialog title, dialog semantics, and close control are announced.
- Confirm chart titles, axes, legends, and data can be understood without relying solely on visual position or color.
- Confirm all icons and image-based controls have useful accessible names or are hidden from the accessibility tree when decorative.
- Confirm that focus is not lost after a route change or dialog closes.

## Page coverage

Run the common tests against representative pages from each interaction family:

| Interaction family | Representative pages |
|---|---|
| Assessment-part score forms | Abacus, Braille, CVI, Digital Literacy, iOS, Screen Reader |
| Specialized measurement form | Keyboarding |
| Multi-trial form | Session Notes |
| Free-text entry and history dialog | Observations |
| Structured contact form | Contact Log |
| Navigation and document links | Home and Instructional Materials |

A single page passing does not prove that all page modules behave identically.

## Plot and dynamic-content considerations

Plotly charts and dynamically created notifications require particular attention. Provide a textual summary or an accessible data table when a chart communicates information that cannot be obtained through keyboard/screen-reader interaction alone. Do not use color as the only indicator of score or status.

## Defect reporting

For each issue, record:

1. Page and route.
2. Exact control or content.
3. Browser/OS/screen-reader combination.
4. Keyboard steps or spoken output.
5. Expected and observed behavior.
6. Severity and whether a workaround exists.
7. A synthetic reproduction case.

Do not attach screenshots, logs, or screen-reader transcripts containing real student names or records.

## Release gate

Before a release intended for assistive-technology users, complete keyboard and screen-reader checks on representative pages, verify dialogs and plots, and document known limitations. Automated unit tests are useful but do not replace this manual validation.
