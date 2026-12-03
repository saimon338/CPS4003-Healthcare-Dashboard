# HealthScope — Development Diary

## Project Information

Student: Saimon Bhuiyan
University: St Mary's University, London
Programme: BSc (Hons) Computer Science
Module: CPS4003 — Programming Principles and Techniques
Assessment: Assessment 2
Submission Deadline: 11 December 2026

## Development Objectives

The objective of this project is to develop a reliable,
interactive healthcare dashboard using Python that
demonstrates programming principles, statistical analysis,
data validation, software testing and secure programming.

---

## Entry 01 — Thursday, 19 November 2026

### Activity
Initial development and statistical analysis.

### Work Undertaken
- Reviewed the healthcare dashboard assessment requirements.
- Worked on healthcare data analysis.
- Developed statistical calculation functions.
- Worked on automated testing.

### Learning and Reflection
Separating statistical calculations from the graphical
interface helps improve maintainability and makes
individual functions easier to test.

---

## Entry 02 — Saturday, 21 November 2026

### Activity
Data quality analysis and outlier detection.

### Work Undertaken
- Worked on healthcare data quality checks.
- Investigated unusual billing values.
- Developed approaches to identifying invalid hospital stays.
- Worked on statistical outlier detection.

### Learning and Reflection
Unusual healthcare records should be flagged for review
rather than automatically removed. An unusual value
does not necessarily represent an incorrect value.

---

## Entry 03 — Thursday, 26 November 2026

### Activity
Code refinement and data validation.

### Work Undertaken
- Worked on improving existing Python functions.
- Reviewed CSV validation procedures.
- Worked on regression testing.
- Investigated potential data processing problems.

### Learning and Reflection
Validating data before performing statistical calculations
reduces the risk of misleading results and improves
application reliability.

---

## Entry 04 — Wednesday, 2 December 2026

### Activity
Automated testing and data loader preparation.

### Work Undertaken
- Reviewed automated test discovery.
- Worked on data loader testing.
- Prepared additional validation test cases.
- Reviewed the organisation of the project files.

### Learning and Reflection
Automated tests provide a repeatable method of checking
software behaviour whenever changes are introduced.

---

## Entry 05 — Thursday, 3 December 2026

### Activity
CSV integration testing and statistical verification.

### Work Undertaken
- Developed CSV integration tests.
- Tested valid and invalid healthcare records.
- Reviewed missing fields and malformed CSV data.
- Checked numerical and date validation.
- Reviewed exception handling.
- Expanded the automated test suite to 78 tests.

### Dataset Results
- Total records processed: 499
- Valid records: 499
- Rejected records: 0
- Average age: approximately 50 years
- Average hospital stay: approximately 15.9 days
- Total billing: £12,481,078.27

### Learning and Reflection
Integration testing complements individual unit tests
by examining how different parts of the data processing
system work together.

---

## Entry 06 — Thursday, 3 December 2026

### Activity
Interactive dashboard development.

### Work Undertaken
- Improved the graphical interface using Tkinter.
- Developed reusable statistical summary cards.
- Added patient and doctor search functionality.
- Implemented combined healthcare record filters.
- Added horizontal and vertical table scrollbars.
- Added individual patient record details.
- Integrated interactive Matplotlib charts.
- Added chart navigation and zoom controls.
- Developed dynamic analytics filtering.

### Charts
- Medical condition distribution
- Admission type distribution
- Monthly admission trends
- Average billing by medical condition

### Learning and Reflection
Interactive visualisations allow users to explore
healthcare information more effectively than static
tables alone.

---

## Entry 07 — Thursday, 3 December 2026

### Activity
Code quality and defensive programming.

### Problems Identified
- Variable shadowing.
- Ambiguous type inference.
- Unresolved references in test mocks.
- Potential CSV export security risks.

### Solutions Implemented
- Renamed variables to improve readability.
- Introduced explicit type annotations.
- Refined mocking approaches in automated tests.
- Added original dataset overwrite protection.
- Added CSV filename extension validation.
- Introduced spreadsheet formula injection mitigation.
- Improved patient record selection checks.

### Learning and Reflection
Readable code and defensive programming techniques
are important for long-term software maintainability.

---

## Entry 08 — Thursday, 3 December 2026

### Activity
Advanced automated testing.

### Work Undertaken
Added 15 automated dashboard security tests covering:

- Normal text values.
- Empty text values.
- Positive and negative numerical values.
- Spreadsheet formula prefixes.
- Whitespace and control-character prefixes.
- Original dataset overwrite protection.
- Equivalent file paths.
- Simulated file aliases.
- Alternative export destinations.

### Recorded Test Results

| Test Category | Number of Tests |
|---------------|-----------------|
| Statistical analysis | 18 |
| Data quality | 8 |
| Data loader | 37 |
| CSV integration | 15 |
| Dashboard security | 15 |
| Total | 93 |

A recorded execution of the complete test suite
reported 93 successful tests.

Recorded execution time: 0.053 seconds.

The dashboard security tests were subsequently refined
to address PyCharm inspection warnings. The final
regression test result should be retained as evidence.

### Learning and Reflection
Testing security-related functionality is important
because successful statistical calculations alone
do not demonstrate that an application handles
data safely.

---

## Entry 09 — Thursday, 3 December 2026

### Activity
Static security analysis.

### Tool
Bandit version 1.9.4.

### Files Analysed
- dashboard.py
- analysis.py
- data_loader.py

### Recorded Results
- Lines of code scanned: 2,124
- Low severity issues: 0
- Medium severity issues: 0
- High severity issues: 0
- Files skipped: 0

### Evidence
security_report.txt

### Learning and Reflection
Static security analysis helps identify common
programming vulnerabilities. However, a successful
security scan does not guarantee complete security.

Manual testing and responsible data handling remain
necessary.

---

## Entry 10 — Thursday, 3 December 2026

### Activity
Project documentation and repository preparation.

### Documentation Prepared
- README.md
- requirements.txt
- .gitignore
- DEVELOPMENT_LOG.md

### Development Environment
- Python 3.12.10
- PyCharm
- Matplotlib 3.11.2
- Bandit 1.9.4

### Objectives
- Improve project reproducibility.
- Document application functionality.
- Record software dependencies.
- Exclude unnecessary files from version control.
- Prepare the project for GitHub.

### Learning and Reflection
Documentation is an essential part of software
development because it helps other users understand,
install, test and maintain an application.

---

## Version Control Statement

Initial development was undertaken locally in PyCharm.

This development diary retrospectively documents
earlier development activities. GitHub commit dates
represent the actual dates on which commits are made.

Historical commits have not been fabricated or backdated.

---

## Ethical Considerations

The application uses synthetic healthcare information
for educational purposes.

Identified outliers should not be interpreted as
confirmed medical or financial errors.

The application must not be used for clinical
decision-making.

Real patient information must not be uploaded to
public repositories without appropriate authorization.

---

## Generative AI Acknowledgement

Generative AI was used to assist with:

- Understanding programming concepts.
- Code generation and refinement.
- Debugging.
- Automated test development.
- Security improvement suggestions.
- Project documentation.

AI-assisted outputs require independent review,
testing and verification.

---

## Remaining Activities

- Confirm final automated regression test results.
- Complete manual graphical interface testing.
- Create and configure the GitHub repository.
- Upload the project using Git.
- Complete the assessment report.
- Review the assessment marking criteria.
- Prepare the final submission files.

Further diary entries will be added when these
activities have actually been completed.
