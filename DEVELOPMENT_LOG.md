# HealthScope – Development Log

## Project Information

| Information | Details |
|---|---|
| Student Name | Saimon Bhuiyan |
| Student ID (RegNum) | 2515865 |
| University | St Mary's University, Twickenham |
| Programme | BSc (Hons) Computer Science |
| Module Code | CPS4003 |
| Module Title | Programming Principles and Techniques |
| Assessment | Assessment 2 |
| Project | HealthScope – Healthcare Analytics Dashboard |
| Programming Language | Python 3.12.10 |
| Development Environment | PyCharm |
| Submission Deadline | Friday, 11 December 2026 |

## Purpose of the Development Log

This development log documents the progression of the
HealthScope healthcare analytics application.

It records implementation activities, technical decisions,
problems encountered, testing procedures, improvements
and development outcomes.

Early development entries are retrospective summaries.
Where the precise development date cannot be independently
confirmed, the date is identified as approximate.

---

## Entry 01 – Initial Project Planning and Dataset Exploration

**Retrospective Date:** Thursday, 19 November 2026

**Date Status:** Approximate

**Development Stage:** Planning and requirements analysis

### Activities

- Reviewed the assessment requirements.
- Identified the principal healthcare analysis requirements.
- Examined the structure of the healthcare dataset.
- Identified numerical, categorical and date-based fields.
- Planned a modular Python application.
- Considered suitable statistical and graphical techniques.

### Technical Decisions

The application was organised around separate modules for
data loading, statistical analysis and graphical presentation.

This structure was selected to improve maintainability,
readability and independent testing.

### Outcome

Established the initial project structure and development
objectives.

---

## Entry 02 – Statistical Analysis and Data Quality Planning

**Retrospective Date:** Saturday, 21 November 2026

**Date Status:** Approximate

**Development Stage:** Analytical functionality

### Activities

- Developed descriptive statistical calculations.
- Implemented frequency analysis.
- Examined healthcare billing values.
- Considered potential inconsistencies in healthcare data.
- Investigated hospital length-of-stay calculations.
- Planned data quality monitoring functionality.

### Technical Decisions

Potentially unusual healthcare values were retained rather
than automatically removed.

The Interquartile Range method was selected for identifying
potential billing outliers.

### Outcome

Established the analytical and data quality foundations
of the application.

---

## Entry 03 – Dataset Validation and Graphical Interface

**Retrospective Date:** Thursday, 26 November 2026

**Date Status:** Approximate

**Development Stage:** Core implementation

### Activities

- Developed CSV loading and validation functionality.
- Implemented required column validation.
- Added numerical and date conversion.
- Added missing field and invalid value handling.
- Developed the graphical dashboard.
- Implemented patient record presentation.
- Introduced statistical summaries and visualisations.

### Problems Encountered

The dataset contained different field types requiring
appropriate validation and conversion.

The graphical patient table also required improvements
to display information clearly.

### Solutions

- Implemented separate validation functions.
- Introduced consistent date handling.
- Applied numerical validation.
- Improved table organisation.
- Separated data processing from graphical presentation.

### Outcome

Established a functional healthcare dashboard capable
of processing and presenting healthcare records.

---

## Entry 04 – Automated Testing and Reliability Improvements

**Retrospective Date:** Wednesday, 2 December 2026

**Date Status:** Approximate

**Development Stage:** Software testing

### Activities

- Reviewed the analytical functions.
- Developed automated unit tests.
- Tested valid and invalid inputs.
- Evaluated numerical boundary conditions.
- Tested empty dataset behaviour.
- Improved exception handling.
- Reviewed data quality calculations.

### Technical Decisions

Python's unittest framework was selected to provide
repeatable automated testing without requiring an
additional testing dependency.

### Outcome

Established an automated testing framework for evaluating
the reliability of the application's core functionality.

---

## Entry 05 – CSV Integration Testing

**Date:** Thursday, 3 December 2026

**Development Stage:** Integration testing

### Activities

- Expanded the automated testing suite.
- Implemented CSV integration tests.
- Tested valid and malformed CSV structures.
- Tested missing and unexpected columns.
- Tested empty datasets.
- Tested missing and invalid field values.
- Tested quoted CSV values.
- Evaluated file-reading exception handling.

### Results

| Metric | Result |
|---|---:|
| Automated tests executed | 78 |
| Tests passed | 78 |
| Tests failed | 0 |
| Valid healthcare records | 499 |
| Rejected healthcare records | 0 |

### Outcome

The expanded testing suite demonstrated successful
operation of the tested analytical and data loading
functionality.

---

## Entry 06 – Graphical Interface Improvements

**Date:** Thursday, 3 December 2026

**Development Stage:** Interface development

### Activities

- Improved the dashboard layout.
- Refined the navigation sidebar.
- Improved overview statistic cards.
- Added sequential patient record numbering.
- Improved patient name presentation.
- Added doctor information to the patient table.
- Implemented horizontal and vertical scrolling.
- Improved detailed patient information windows.
- Added dynamic record counts.

### Problems Encountered

The original patient table did not provide convenient
access to every displayed column.

Some information was difficult to inspect because of
the available window dimensions.

### Solutions

Horizontal and vertical scrollbars were implemented.

Patient details were presented in a separate scrollable
window containing the complete record.

### Outcome

Improved usability, readability and access to patient
information.

---

## Entry 07 – Interactive Analytics and Advanced Features

**Date:** Thursday, 3 December 2026

**Development Stage:** Advanced functionality

### Activities

- Implemented interactive analytical filters.
- Added medical condition filtering.
- Added admission type filtering.
- Added test result filtering.
- Implemented combined filtering.
- Added filter reset functionality.
- Improved monthly admission trend presentation.
- Implemented data quality monitoring.
- Added detailed inspection of flagged records.

### Technical Decisions

The analytical charts were designed to regenerate using
the currently selected filter conditions.

Monthly admission trends were structured to include
months with zero admissions.

### Outcome

Established interactive analytical functionality and
advanced data quality monitoring.

---

## Entry 08 – Defensive Programming and Export Security

**Date:** Thursday, 3 December 2026

**Development Stage:** Security and code quality

### Activities

- Reviewed file export functionality.
- Implemented CSV formula injection mitigation.
- Added original dataset path protection.
- Added file extension validation.
- Improved export exception handling.
- Reviewed numerical validation.
- Improved handling of empty filtered datasets.
- Developed automated tests for export security helpers.

### Technical Decisions

The original dataset was treated as a protected input
file rather than an export destination.

Text values beginning with potentially executable
spreadsheet formula characters were handled defensively.

### Outcome

Improved defensive programming and reduced risks
associated with CSV export.

---

## Entry 09 – Expanded Automated Regression Testing

**Date:** Thursday, 3 December 2026

**Development Stage:** Regression testing

### Activities

- Added automated dashboard security helper tests.
- Tested spreadsheet formula injection mitigation.
- Tested equivalent dataset paths.
- Tested alternative export paths.
- Tested dataset file alias protection.
- Executed the complete automated testing suite.

### Results

| Test Category | Tests |
|---|---:|
| Statistical analysis | 18 |
| Data loader validation | 37 |
| CSV integration | 15 |
| Data quality | 8 |
| Dashboard security helpers | 15 |
| Total | 93 |

All 93 automated tests passed.

### Outcome

The expanded regression suite provided evidence that
the tested functionality operated successfully after
the latest modifications.

---

## Entry 10 – Static Security Analysis

**Date:** Thursday, 3 December 2026

**Development Stage:** Security evaluation

### Activities

- Configured Bandit security analysis.
- Scanned the principal application modules.
- Reviewed the reported security findings.
- Generated a security analysis report.

### Command

```bash
python -m bandit dashboard.py analysis.py data_loader.py -f txt -o security_report.txt
```

### Results

| Metric | Result |
|---|---:|
| Lines scanned | 2,124 |
| High-severity issues | 0 |
| Medium-severity issues | 0 |
| Low-severity issues | 0 |

### Outcome

No security issues were identified by Bandit during
this recorded scan.

The results were treated as static analysis evidence
rather than a guarantee of complete software security.

---

## Entry 11 – Documentation and GitHub Deployment

**Date:** Thursday, 3 December 2026

**Development Stage:** Documentation and version control

### Activities

- Prepared project documentation.
- Created the development log.
- Prepared dependency information.
- Configured the Git ignore file.
- Established the GitHub repository.
- Connected the local project to GitHub.
- Resolved the initial repository history differences.
- Uploaded the initial project source code and tests.

### Technical Decisions

The following items were excluded from version control:

- Virtual environments.
- Python cache files.
- IDE configuration files.
- Healthcare dataset.
- Generated CSV exports.
- Temporary files.
- Backup files.

### Outcome

Established a functioning version-controlled project
repository.

Repository:

https://github.com/saimon338/CPS4003-Healthcare-Dashboard

---

## Entry 12 – Manual Dashboard Testing

**Date:** Saturday, 5 December 2026

**Development Stage:** Functional testing

### Activities

- Launched the healthcare dashboard.
- Verified overview statistics.
- Tested patient name searching.
- Tested doctor name searching.
- Tested individual filtering.
- Tested combined filtering.
- Tested filter reset functionality.
- Inspected patient details.
- Tested horizontal and vertical scrolling.

### Recorded Results

| Functionality | Observed Result |
|---|---|
| Total records | 499 |
| Average age | 50.0 years |
| Average hospital stay | 15.9 days |
| Total billing | Approximately £12.48 million |
| Diabetes filter | 91 records |
| Emergency filter | 140 records |
| Abnormal result filter | 172 records |
| Combined Diabetes, Emergency and Abnormal filters | 10 records |
| Reset filters | 499 records |

### Observations

Doctor searching successfully returned the expected
matching record using a partial case-insensitive query.

Patient details were accessible through a separate
window.

Horizontal and vertical scrolling provided access to
additional columns and records.

Some filtering screenshots did not display every
relevant column, so complete independent verification
of those filtered rows remained outstanding.

### Outcome

The principal dashboard interactions were functionally
demonstrated, with additional evidence required for
some filtering scenarios.

---

## Entry 13 – Interactive Chart Testing

**Date:** Saturday, 5 December 2026

**Development Stage:** Visualisation testing

### Activities

- Tested the medical condition distribution chart.
- Tested the admission type distribution chart.
- Tested monthly admission trends.
- Tested average billing comparisons.
- Applied analytical filters.
- Inspected chart updates.
- Tested analytical filter reset functionality.

### Observations

All four principal chart types rendered successfully.

Applying the Diabetes filter reduced the analytical
dataset to 91 records.

The charts updated to represent the filtered records.

The monthly admission chart retained a continuous
timeline, including months with zero admissions.

Resetting the analytical filters restored the complete
record count.

### Limitations

Exact monthly admission values and every average
billing value were not independently recalculated
during the graphical test.

### Outcome

Interactive chart rendering and filtering were
functionally demonstrated.

---

## Entry 14 – Chart Navigation Problem and Implementation Revision

**Date:** Saturday, 5 December 2026

**Development Stage:** Problem investigation and refinement

### Problem Identified

During manual testing, the original Matplotlib
navigation toolbar did not provide the expected
zooming behaviour.

Although the toolbar was visible, zooming produced
unexpected graphical behaviour.

### Investigation

- Reviewed the chart embedding implementation.
- Examined the scrollable graphical container.
- Investigated the Matplotlib navigation toolbar.
- Conducted a separate chart navigation diagnostic.
- Observed similar zooming behaviour in the diagnostic.

The exact underlying cause was not conclusively
established.

### Solution Implemented

The original navigation toolbar was replaced with
controlled chart navigation functionality.

The revised implementation included:

- Zoom In.
- Zoom Out.
- Reset View.
- Save Chart.
- Current zoom percentage.
- Minimum zoom boundary.
- Maximum zoom boundary.

The implementation uses centred axis scaling.

### Supported Zoom Levels

| Level | Approximate Zoom |
|---|---:|
| Default | 100% |
| Level 1 | 125% |
| Level 2 | 156% |
| Level 3 | 195% |
| Level 4 | 244% |
| Level 5 | 305% |

### Technical Considerations

The revised implementation provides predictable
zoom boundaries but does not reproduce unrestricted
rectangular zooming or chart panning.

Temporary diagnostic scripts and source backups
were retained locally during development.

### Outcome

The chart navigation implementation was revised.

Subsequent automated regression testing passed.

Complete manual verification of the revised controls
and chart image export remains outstanding.

---

## Entry 15 – Regression Testing Following Chart Improvements

**Date:** Saturday, 5 December 2026

**Development Stage:** Regression testing

### Activities

- Executed the complete automated testing suite.
- Reviewed statistical analysis tests.
- Reviewed data loading tests.
- Reviewed CSV integration tests.
- Reviewed data quality tests.
- Reviewed dashboard security helper tests.

### Command

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

### Results

| Metric | Result |
|---|---|
| Tests executed | 93 |
| Tests passed | 93 |
| Tests failed | 0 |
| Execution time | 0.058 seconds |
| Success rate | 100% |

### Recorded Terminal Output

```text
Ran 93 tests in 0.058s

OK
```

### Outcome

All existing automated tests passed following the
chart navigation modifications.

The tests do not directly verify every graphical
chart navigation interaction.

---

## Entry 16 – Updated Static Security Analysis

**Date:** Saturday, 5 December 2026

**Development Stage:** Security regression testing

### Activities

- Repeated static security analysis.
- Scanned the updated application modules.
- Reviewed the security analysis results.
- Regenerated security_report.txt.

### Command

```bash
python -m bandit dashboard.py analysis.py data_loader.py -f txt -o security_report.txt
```

### Results

| Metric | Result |
|---|---|
| Scan timestamp | 2026-12-05 22:06:34 UTC |
| Lines scanned | 2,290 |
| Lines skipped | 0 |
| Files skipped | 0 |
| High-severity issues | 0 |
| Medium-severity issues | 0 |
| Low-severity issues | 0 |

### Recorded Output

```text
No issues identified.
```

### Outcome

The updated application modules produced no reported
Bandit security findings.

The scan results do not establish that every possible
security vulnerability has been eliminated.

---

## Entry 17 – Data Quality Verification

**Date:** Saturday, 5 December 2026

**Development Stage:** Advanced feature testing

### Activities

- Opened the Data Quality section.
- Reviewed the quality summary indicators.
- Examined the flagged negative billing record.
- Inspected the detailed patient information.
- Reviewed the calculated IQR boundaries.

### Results

| Quality Category | Records |
|---|---:|
| Negative billing | 1 |
| Invalid hospital stay | 0 |
| Zero-day hospital stay | 0 |
| Billing outliers | 0 |

### IQR Results

| Metric | Result |
|---|---:|
| Lower boundary | -£23,914.29 |
| Upper boundary | £73,042.09 |

The flagged record contained a billing amount of
-£502.51 and a hospital stay of 18 days.

### Technical Considerations

The negative billing record was retained rather than
deleted or automatically corrected.

Potential data quality issues require appropriate
contextual investigation.

### Outcome

The data quality monitoring interface successfully
identified and displayed the recorded negative
billing issue.

---

## Entry 18 – CSV Export Testing

**Date:** Saturday, 5 December 2026

**Development Stage:** Integration and functional testing

### Activities

- Applied multiple patient filters.
- Exported filtered patient records.
- Opened the generated CSV in spreadsheet software.
- Inspected exported record numbering.
- Reviewed exported column headings.
- Repeated export using a single medical condition
  filter.

### Observed Results

| Export Scenario | Records Observed |
|---|---:|
| Diabetes and Emergency | 23 |
| Diabetes only | 91 |

### Observations

The exported CSV files displayed sequential record
numbers and structured healthcare fields.

The visible exported records matched the selected
medical condition and admission type filters.

Some date values appeared as hash characters in the
spreadsheet because of the available column width.

### Outstanding Verification

Independent terminal-based verification of the
exported record count and complete column contents
remains outstanding.

### Outcome

CSV export functionality was visually demonstrated
using single and combined filtering scenarios.

---

## Entry 19 – Original Dataset Integrity Testing

**Date:** Saturday, 5 December 2026

**Development Stage:** Data protection testing

### Activities

- Created a backup of the original healthcare dataset.
- Generated a SHA-256 hash of the original file.
- Conducted a manual dataset overwrite protection test.
- Compared the original dataset against its backup.

### Backup Command

```powershell
Copy-Item .\healthcare_dataset.csv .\healthcare_dataset.csv.bak
```

### Integrity Verification Command

```powershell
(Get-FileHash .\healthcare_dataset.csv).Hash -eq (Get-FileHash .\healthcare_dataset.csv.bak).Hash
```

### Recorded Result

```text
True
```

### Observations

The original dataset remained identical to its backup.

However, the expected graphical overwrite protection
warning was not observed during the manual test.

### Outcome

The dataset integrity comparison passed.

The complete graphical overwrite protection scenario
requires further verification because the expected
warning behaviour was not confirmed.

---

## Entry 20 – Documentation Review and Final Preparation

**Date:** Sunday, 6 December 2026

**Development Stage:** Documentation and submission preparation

### Activities

- Reviewed the latest development progress.
- Consolidated automated testing results.
- Reviewed the updated security analysis results.
- Documented the chart navigation implementation.
- Recorded manual testing observations.
- Identified outstanding verification activities.
- Updated README documentation.
- Updated development log documentation.
- Prepared the next GitHub update.

### Technical Decisions

Testing results were documented according to the
available evidence.

Partially verified functionality was not classified
as fully tested.

The original dataset, temporary diagnostic scripts
and backup files were designated for exclusion from
the GitHub update.

### Outcome

Updated documentation was saved locally and prepared
for the next version control commit.

---

## Entry 21 – GitHub Repository Update and Verification

**Date:** Sunday, 6 December 2026

**Development Stage:** Version control and deployment

### Activities

- Reviewed the local Git repository status.
- Inspected the previous Git commit.
- Identified four modified project files.
- Staged the updated project files.
- Created a new Git commit.
- Pushed the changes to the main branch.
- Opened the GitHub repository.
- Verified the updated files.
- Confirmed the latest commit and repository history.

### Files Updated

- dashboard.py
- security_report.txt
- README.md
- DEVELOPMENT_LOG.md

### Git Commands

```bash
git status
git add DEVELOPMENT_LOG.md README.md dashboard.py security_report.txt
git diff --cached --stat
git commit -m "Improve chart navigation and update testing, security and development documentation"
git push origin main
```

### Verified GitHub Results

| Metric | Result |
|---|---|
| Branch | main |
| Latest verified commit | 17d2e66 |
| Total commits at verification | 7 |
| Updated files | 4 |
| Upload status | Successful |

### Repository

https://github.com/saimon338/CPS4003-Healthcare-Dashboard

### Outcome

The updated dashboard implementation, security report
and project documentation were successfully uploaded
to GitHub.

The repository listing confirmed the presence of all
four updated files.

The original healthcare dataset and temporary backup
files were absent from the visible repository listing.

---

## Entry 22 – Student Identification and Documentation Refinement

**Date:** Sunday, 6 December 2026

**Development Stage:** Academic documentation

### Activities

- Reviewed the project identification information.
- Prepared the student ID update for README.md.
- Prepared the student ID update for DEVELOPMENT_LOG.md.
- Standardised the student identification format.
- Prepared documentation for a further GitHub commit.

### Student Identification

| Information | Details |
|---|---|
| Student Name | Saimon Bhuiyan |
| Student ID (RegNum) | 2515865 |
| Module Code | CPS4003 |
| Assessment | Assessment 2 |

### Technical Considerations

The student identification information is intended
for academic project identification.

Repository access should remain restricted to
authorised individuals.

### Outcome

Updated documentation containing the student
identification information was prepared.

The subsequent GitHub commit remains to be verified.

---

## Current Project Status

| Component | Status |
|---|---|
| Dataset loading | Completed |
| Dataset validation | Completed |
| Statistical analysis | Completed |
| Patient searching | Implemented |
| Interactive filtering | Implemented |
| Graphical dashboard | Implemented |
| Analytical charts | Implemented |
| Revised chart navigation | Implemented; manual checks pending |
| Data quality monitoring | Verified |
| CSV export | Visually verified |
| Dataset integrity | Verified |
| Overwrite warning behaviour | Verification pending |
| Automated testing | 93 tests passed |
| Static security analysis | No issues identified |
| README documentation | Updated version prepared |
| Development log | Updated version prepared |
| Software GitHub update | Verified |
| Student ID documentation update | Prepared |
| Assessment report | Pending |
| Final submission package | Pending |

## Final Recorded Automated Testing Summary

| Metric | Result |
|---|---:|
| Total automated tests | 93 |
| Passed | 93 |
| Failed | 0 |
| Success rate | 100% |
| Execution time | 0.058 seconds |

Latest recorded execution date:

Saturday, 5 December 2026.

## Final Recorded Security Analysis Summary

| Metric | Result |
|---|---:|
| Lines scanned | 2,290 |
| High-severity issues | 0 |
| Medium-severity issues | 0 |
| Low-severity issues | 0 |

Latest recorded scan date:

Saturday, 5 December 2026.

## Manual Testing Summary

| Test ID | Functionality | Status |
|---|---|---|
| MT01 | Application launch | Passed |
| MT02 | Overview statistics | Passed |
| MT03 | Patient searching | Partially verified |
| MT04 | Doctor searching | Passed |
| MT05 | Individual filtering | Partially verified |
| MT06 | Combined filtering | Partially verified |
| MT07 | Filter reset | Passed |
| MT08 | Patient details | Passed |
| MT09 | Table scrolling | Passed |
| MT10 | Chart rendering | Visually verified |
| MT11 | Interactive analytics filtering | Functionally verified |
| MT12 | Revised chart navigation | Verification pending |
| MT13 | Data quality monitoring | Passed |
| MT14 | CSV export | Visually verified |
| MT15 | Dataset overwrite protection | Partially verified |
| MT16 | Application closure | Confirmation pending |

## Outstanding Activities

- Confirm revised chart navigation behaviour.
- Verify chart PNG export.
- Complete outstanding manual filtering checks.
- Independently verify CSV export contents.
- Investigate the overwrite protection warning.
- Confirm application closure behaviour.
- Save the updated student identification documentation.
- Commit and push the documentation changes.
- Prepare the assessment report.
- Organise testing evidence.
- Prepare the final submission package.
- Verify submission requirements.

## Development Reflection

The development of HealthScope involved applying
fundamental programming principles to a practical
healthcare data analysis problem.

The project progressed from initial dataset exploration
and statistical calculations to a modular desktop
application containing interactive visualisations,
advanced filtering and data quality monitoring.

Automated testing supported the identification and
evaluation of potential software problems.

Manual testing also demonstrated the importance of
evaluating graphical functionality separately from
automated analytical and validation tests.

The chart navigation investigation highlighted how
unexpected interface behaviour can require alternative
implementation approaches.

Defensive programming, dataset preservation and
transparent reporting were important considerations
throughout development.

Version control provided a structured approach to
maintaining development history and recording
significant project improvements.

Further improvements could include database integration,
enhanced access controls, more comprehensive graphical
testing and improved support for larger datasets.

## Author

**Student Name:** Saimon Bhuiyan

**Student ID (RegNum):** 2515865

**Programme:** BSc (Hons) Computer Science

**University:** St Mary's University, Twickenham, London

**Module:** CPS4003 – Programming Principles and Techniques

**Academic Year:** 2026

**Last Documentation Update:** Sunday, 6 December 2026