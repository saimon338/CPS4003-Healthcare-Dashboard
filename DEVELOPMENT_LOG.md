# HealthScope — Development Diary

## Project Information

| Information | Details |
|---|---|
| Student | Saimon Bhuiyan |
| University | St Mary's University, London |
| Programme | BSc (Hons) Computer Science |
| Module | CPS4003 — Programming Principles and Techniques |
| Assessment | Assessment 2 |
| Project | HealthScope — Interactive Healthcare Dashboard |
| Submission Deadline | 11 December 2026 |
| Programming Language | Python 3.12.10 |
| Development Environment | PyCharm |
| Last Updated | Friday, 4 December 2026 |

## Development Objectives

The objective of this project is to develop a reliable,
interactive healthcare dashboard using Python.

The project demonstrates programming principles,
statistical analysis, data validation, graphical
interface development, software testing, defensive
programming and version control.

The main objectives include:

- Developing a modular Python application.
- Processing and validating healthcare records.
- Performing descriptive statistical analysis.
- Developing interactive healthcare visualisations.
- Implementing patient searching and filtering.
- Identifying potential data quality issues.
- Providing secure CSV export functionality.
- Conducting systematic software testing.
- Maintaining professional project documentation.
- Using Git and GitHub for version control.

---

## Entry 01 — Thursday, 19 November 2026
(Retrospective date — confirmation required)

### Activity

Initial development and statistical analysis.

### Work Undertaken

- Reviewed the healthcare dashboard assessment requirements.
- Examined the structure of healthcare records.
- Worked on healthcare data analysis.
- Developed statistical calculation functions.
- Worked on automated testing.

### Technical Focus

- Python functions.
- Lists and dictionaries.
- Statistical calculations.
- Modular programming.
- Basic automated testing.

### Learning and Reflection

Separating statistical calculations from the graphical
interface helps improve maintainability and makes
individual functions easier to test.

Breaking the project into smaller components also
makes complex programming tasks more manageable.

---

## Entry 02 — Saturday, 21 November 2026
(Retrospective date — confirmation required)

### Activity

Data quality analysis and statistical outlier detection.

### Work Undertaken

- Worked on healthcare data quality checks.
- Investigated unusual billing values.
- Developed approaches to identifying invalid hospital stays.
- Reviewed zero-day hospital stays.
- Worked on statistical outlier detection.

### Technical Focus

- Conditional statements.
- Numerical validation.
- Statistical quartiles.
- Interquartile range.
- Data quality classification.

### Learning and Reflection

Unusual healthcare records should be flagged for
further investigation rather than automatically removed.

An unusual value does not necessarily represent
an incorrect value.

Preserving the original information supports
transparency and responsible data analysis.

---

## Entry 03 — Thursday, 26 November 2026
(Retrospective date — confirmation required)

### Activity

Code refinement and data validation.

### Work Undertaken

- Worked on improving existing Python functions.
- Reviewed CSV validation procedures.
- Investigated potential data processing problems.
- Worked on regression testing.
- Reviewed exception handling.
- Improved the organisation of analytical functions.

### Technical Focus

- CSV processing.
- Data type conversion.
- Input validation.
- Exception handling.
- Function reusability.

### Learning and Reflection

Validating data before performing statistical calculations
reduces the risk of misleading results.

Organised functions and meaningful variable names
also make software easier to understand and maintain.

---

## Entry 04 — Wednesday, 2 December 2026
(Retrospective date — confirmation required)

### Activity

Automated testing and data loader preparation.

### Work Undertaken

- Reviewed automated test discovery.
- Worked on data loader testing.
- Prepared additional validation test cases.
- Reviewed the organisation of project files.
- Examined boundary values and invalid inputs.

### Technical Focus

- Python unittest framework.
- Test case development.
- Boundary value testing.
- Invalid input testing.
- Software reliability.

### Learning and Reflection

Automated testing provides a repeatable method of
checking software behaviour whenever changes are
introduced.

Testing invalid inputs is particularly important
because applications must respond appropriately
when unexpected data is encountered.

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
- Verified healthcare dataset processing.
- Reviewed statistical analysis results.

### Dataset Validation Results

| Metric | Result |
|---|---:|
| Total records processed | 499 |
| Valid records | 499 |
| Rejected records | 0 |
| Validation success rate | 100% |

### Statistical Analysis Results

| Metric | Result |
|---|---:|
| Minimum age | 18 years |
| Maximum age | 85 years |
| Average age | Approximately 50 years |
| Median age | 49 years |
| Total billing | £12,481,078.27 |
| Average billing | £25,012.18 |
| Median billing | £24,870.10 |
| Average hospital stay | 15.90 days |
| Average billing per day | £2,618.28 |

### Medical Condition Distribution

| Medical Condition | Records |
|---|---:|
| Arthritis | 75 |
| Asthma | 83 |
| Cancer | 85 |
| Diabetes | 91 |
| Hypertension | 85 |
| Obesity | 80 |
| Total | 499 |

### Admission Type Distribution

| Admission Type | Records |
|---|---:|
| Elective | 200 |
| Emergency | 140 |
| Urgent | 159 |
| Total | 499 |

### Test Result Distribution

| Test Result | Records |
|---|---:|
| Normal | 171 |
| Abnormal | 172 |
| Inconclusive | 156 |
| Total | 499 |

### Testing Outcome

The recorded automated test execution completed
successfully with 78 passing tests.

### Learning and Reflection

Integration testing complements individual unit tests
by examining how different parts of the data processing
system work together.

Comparing statistical results with the processed
dataset provides additional confidence in the
accuracy of analytical functions.

---

## Entry 06 — Thursday, 3 December 2026

### Activity

Interactive healthcare dashboard development.

### Work Undertaken

- Improved the graphical interface using Tkinter.
- Developed a consistent dashboard colour scheme.
- Developed reusable statistical summary cards.
- Added patient name searching.
- Added doctor name searching.
- Implemented combined healthcare record filters.
- Added horizontal and vertical table scrollbars.
- Added individual patient record details.
- Integrated interactive Matplotlib charts.
- Added chart navigation and zoom controls.
- Developed dynamic analytics filtering.
- Improved the presentation of patient information.
- Added data quality monitoring functionality.

### Dashboard Sections

1. Overview
2. Patients
3. Analytics
4. Data Quality

### Charts Implemented

- Medical condition distribution bar chart.
- Admission type distribution pie chart.
- Monthly admission trends line chart.
- Average billing by medical condition bar chart.

### Interactive Features

- Patient and doctor searching.
- Medical condition filtering.
- Admission type filtering.
- Test result filtering.
- Combined filtering.
- Filter resetting.
- Individual patient record details.
- CSV export.
- Interactive chart navigation.

### Learning and Reflection

Interactive visualisations allow users to explore
healthcare information more effectively than static
tables alone.

Filtering enables users to focus on specific
categories of healthcare records.

A consistent graphical layout improves usability
and makes analytical information easier to interpret.

---

## Entry 07 — Thursday, 3 December 2026

### Activity

Code quality improvement and defensive programming.

### Problems Identified

- Variable shadowing.
- Ambiguous type inference.
- Unresolved references in test mocks.
- Potential CSV export security risks.
- Potential accidental overwriting of the original dataset.

### Solutions Implemented

- Renamed variables to improve readability.
- Introduced explicit type annotations.
- Refined mocking approaches in automated tests.
- Added original dataset overwrite protection.
- Added CSV filename extension validation.
- Introduced spreadsheet formula injection mitigation.
- Improved patient record selection checks.
- Improved exception handling.
- Reviewed reusable graphical interface components.

### Security Measures

- Required field validation.
- Numerical and date validation.
- CSV structure validation.
- Invalid input rejection.
- Spreadsheet formula injection mitigation.
- Dataset overwrite protection.
- Defensive record selection checks.
- Controlled CSV export functionality.

### Learning and Reflection

Readable code and defensive programming techniques
are important for long-term software maintainability.

Security considerations should be incorporated
throughout development rather than treated as
a separate activity at the end of the project.

Protecting the original dataset also helps preserve
data integrity.

---

## Entry 08 — Thursday, 3 December 2026

### Activity

Advanced automated testing.

### Work Undertaken

Added 15 automated dashboard security tests covering:

- Normal text values.
- Empty text values.
- Positive numerical values.
- Negative numerical values.
- Spreadsheet formula prefixes.
- Whitespace prefixes.
- Control-character prefixes.
- Original dataset overwrite protection.
- Equivalent file paths.
- Simulated file aliases.
- Alternative export destinations.

### Automated Test Distribution

| Test Category | Number of Tests |
|---|---:|
| Statistical analysis | 18 |
| CSV integration | 15 |
| Dashboard security | 15 |
| Data loader validation | 37 |
| Data quality analysis | 8 |
| Total | 93 |

### Recorded Test Execution

- Total tests executed: 93
- Successful tests: 93
- Failed tests: 0
- Success rate: 100%
- Execution time: 0.053 seconds

### Further Improvements

Dashboard security tests were subsequently refined
to address PyCharm inspection warnings.

A further regression test was planned to verify
the updated implementation.

### Learning and Reflection

Testing security-related functionality is important
because successful statistical calculations alone
do not demonstrate that an application handles
data safely.

Automated tests help identify unintended changes
when existing functions are modified.

---

## Entry 09 — Thursday, 3 December 2026

### Activity

Static security analysis.

### Tool Used

Bandit version 1.9.4.

### Files Analysed

- dashboard.py
- analysis.py
- data_loader.py

### Command Executed

    python -m bandit dashboard.py analysis.py data_loader.py -f txt -o security_report.txt

### Recorded Security Results

| Security Metric | Result |
|---|---:|
| Lines of code scanned | 2,124 |
| Low severity issues | 0 |
| Medium severity issues | 0 |
| High severity issues | 0 |
| Files skipped | 0 |

### Evidence

    security_report.txt

### Learning and Reflection

Static security analysis helps identify common
programming vulnerabilities.

However, a successful security scan does not
guarantee complete application security.

Manual testing, responsible data handling and
appropriate validation remain necessary.

---

## Entry 10 — Thursday, 3 December 2026

### Activity

Project documentation and repository preparation.

### Documentation Prepared

- README.md
- requirements.txt
- .gitignore
- DEVELOPMENT_LOG.md
- security_report.txt

### Development Environment

| Technology | Version |
|---|---|
| Python | 3.12.10 |
| Development environment | PyCharm |
| Matplotlib | 3.11.2 |
| Bandit | 1.9.4 |
| Git | 2.45.1.windows.1 |

### Work Undertaken

- Documented project functionality.
- Recorded installation instructions.
- Recorded external dependencies.
- Documented automated testing procedures.
- Documented security analysis procedures.
- Prepared Git exclusion rules.
- Organised development activities.
- Prepared the project for GitHub.

### Learning and Reflection

Documentation is an essential part of software
development because it helps users understand,
install, test and maintain an application.

Recording software dependencies helps improve
reproducibility.

A structured development diary also provides
a record of technical progress and challenges.

---

## Entry 11 — Thursday, 3 December 2026

### Activity

Git version control and GitHub repository deployment.

### Work Undertaken

- Verified Git installation.
- Initialised the local Git repository.
- Configured the .gitignore file.
- Verified excluded files and directories.
- Staged 14 project files.
- Created the initial local Git commit.
- Created a private GitHub repository.
- Connected the local repository to GitHub.
- Merged independent repository histories.
- Successfully uploaded the project.
- Verified the uploaded files through GitHub.

### Challenges Identified

The initial GitHub repository contained a separate
initial commit created through GitHub Desktop.

The local PyCharm project and the GitHub repository
therefore had independent commit histories.

### Solutions Implemented

The local project was connected to the existing
GitHub repository using its HTTPS URL.

The independent repository histories were merged
without deleting existing commits or using a
forced push.

The merged project was subsequently uploaded to
GitHub and verified through the web interface.

### Git Commands Used

    git init
    git branch -M main
    git status
    git add .
    git commit
    git remote add origin
    git pull origin main --allow-unrelated-histories --no-rebase --no-edit
    git push -u origin main

### Repository Information

| Information | Details |
|---|---|
| Repository name | CPS4003-Healthcare-Dashboard |
| Platform | GitHub |
| Visibility | Private |
| Main branch | main |
| Commits at initial verification | 3 |
| Initial upload status | Successful |

### Verified Repository Contents

- .gitattributes
- .gitignore
- DEVELOPMENT_LOG.md
- README.md
- analysis.py
- dashboard.py
- data_loader.py
- main.py
- requirements.txt
- security_report.txt
- tests/

### Excluded Files and Directories

- Virtual environment files.
- PyCharm configuration files.
- Python cache files.
- Temporary CSV export files.
- Original healthcare dataset pending distribution permission.

### Repository Link

https://github.com/saimon338/CPS4003-Healthcare-Dashboard

### Learning and Reflection

Version control helps maintain an organised
development history, preserve source code and
manage changes throughout the software
development lifecycle.

This activity demonstrates the importance of
understanding the relationship between local
and remote repositories.

Merging independent repository histories preserves
existing development records without unnecessarily
overwriting previous commits.

---

## Entry 12 — Friday, 4 December 2026

### Activity

Documentation refinement and GitHub synchronisation.

### Work Undertaken

- Reviewed the README documentation.
- Reviewed the development diary.
- Refined project documentation.
- Improved documentation consistency.
- Saved updated documentation locally.
- Staged and committed documentation changes.
- Uploaded updated documentation to GitHub.
- Confirmed the updated versions were visible.

### Challenges Identified

The updated local documentation was not immediately
reflected in the GitHub repository.

### Solutions Implemented

The local files and repository status were reviewed.

The documentation changes were committed and pushed
to the main branch.

The updated documentation was subsequently confirmed
through the GitHub interface.

### Git Commands Used

    git status
    git add README.md DEVELOPMENT_LOG.md
    git commit
    git push origin main

### Learning and Reflection

Saving files locally does not automatically update
a remote GitHub repository.

Changes must be staged, committed and pushed
before they become available remotely.

Verifying remote repository contents is an important
part of maintaining accurate project documentation.

---

## Entry 13 — Friday, 4 December 2026

### Activity

Final automated regression testing.

### Objective

To verify that the application continues to satisfy
the existing automated test cases following the
latest development changes.

### Command Executed

    python -m unittest discover -s tests -p "test_*.py" -v

### Final Automated Test Results

| Test Category | Passed | Failed |
|---|---:|---:|
| Statistical analysis | 18 | 0 |
| CSV integration | 15 | 0 |
| Dashboard security | 15 | 0 |
| Data loader validation | 37 | 0 |
| Data quality analysis | 8 | 0 |
| Total | 93 | 0 |

### Final Test Execution Summary

| Metric | Result |
|---|---|
| Total tests executed | 93 |
| Successful tests | 93 |
| Failed tests | 0 |
| Errors | 0 |
| Success rate | 100% |
| Execution time | 0.060 seconds |
| Final result | OK |

### Terminal Output

    ----------------------------------------------------------------------
    Ran 93 tests in 0.060s

    OK

### Testing Areas Verified

- Patient age statistics.
- Healthcare billing statistics.
- Medical condition frequencies.
- Patient search functionality.
- Length of stay calculations.
- Billing per day calculations.
- Monthly admission calculations.
- CSV integration.
- Missing and additional CSV fields.
- Invalid date handling.
- Numerical boundary validation.
- Data quality warnings.
- Statistical outlier detection.
- Spreadsheet formula injection mitigation.
- Original dataset overwrite protection.

### Outcome

All 93 automated tests completed successfully.

No failures or errors were reported during the
final regression test execution.

### Learning and Reflection

Regression testing provides evidence that existing
tested functionality continues to work following
software modifications.

The successful test execution demonstrates that
the tested application components satisfy the
expected test conditions.

However, automated testing does not independently
verify every possible graphical interface interaction
or guarantee that the software contains no defects.

---

## Entry 14 — Friday, 4 December 2026

### Activity

Manual graphical interface verification.

### Objective

To complement automated testing by reviewing
the dashboard's graphical interface, interactive
features and general usability.

### Application Launch Command

    python dashboard.py

### Manual Verification Checklist

The following areas were included in the
manual verification checklist:

| ID | Verification Area |
|---|---|
| MT01 | Overview record count |
| MT02 | Statistical summary cards |
| MT03 | Patient name searching |
| MT04 | Doctor name searching |
| MT05 | Individual category filters |
| MT06 | Combined filtering |
| MT07 | Reset Filters functionality |
| MT08 | Individual patient record details |
| MT09 | Horizontal and vertical scrollbars |
| MT10 | Four analytical charts |
| MT11 | Interactive analytics filtering |
| MT12 | Chart navigation and zoom |
| MT13 | Data quality warnings |
| MT14 | CSV export functionality |
| MT15 | Original dataset overwrite protection |
| MT16 | Application closure |

### Outcome

The manual dashboard verification checklist
was completed.

Individual observed results and screenshots
should be retained as supporting evidence.

### Learning and Reflection

Manual testing complements automated testing
by examining graphical interface behaviour
and interactive functionality.

An application may produce correct statistical
results while still having usability problems.

Reviewing both functional behaviour and usability
provides a more comprehensive approach to
software evaluation.

---

## Version Control Statement

Initial development was undertaken locally in PyCharm
before the project was uploaded to GitHub.

This development diary retrospectively documents
earlier development activities.

GitHub commit dates represent the actual dates
on which commits are made.

Historical commits have not been fabricated
or backdated.

The dates and activities recorded in Entries 01–04
are retrospective and require confirmation against
the original development records.

The repository is maintained using Git and GitHub
to support organised source code management.

---

## Ethical Considerations

HealthScope uses synthetic healthcare information
for educational purposes.

The application is not intended to provide medical
diagnoses, treatment recommendations or clinical
decision-making support.

Identified statistical outliers should not be
interpreted as confirmed medical or financial errors.

Real patient information must not be uploaded to
repositories without appropriate authorisation.

The healthcare dataset has been excluded from
the GitHub repository as a precaution until
distribution permission is confirmed.

Exported healthcare information should be handled
responsibly and securely.

Data integrity is supported through validation,
defensive programming and original dataset
overwrite protection.

---

## Final Technical Summary

| Metric | Recorded Result |
|---|---|
| Healthcare records processed | 499 |
| Valid healthcare records | 499 |
| Rejected healthcare records | 0 |
| Data validation success rate | 100% |
| Dataset fields | 15 |
| Dashboard sections | 4 |
| Interactive charts | 4 |
| Automated test categories | 5 |
| Automated tests | 93 |
| Successful automated tests | 93 |
| Failed automated tests | 0 |
| Final regression execution time | 0.060 seconds |
| Manual checklist items | 16 |
| Bandit lines scanned | 2,124 |
| Bandit low severity findings | 0 |
| Bandit medium severity findings | 0 |
| Bandit high severity findings | 0 |
| GitHub repository | Private |

---

## Current Project Status

| Activity | Status |
|---|---|
| Data loading and validation | Implemented |
| Statistical analysis | Implemented |
| Intermediate statistical analysis | Implemented |
| Interactive graphical dashboard | Implemented |
| Patient searching and filtering | Implemented |
| Interactive visualisations | Implemented |
| Data quality monitoring | Implemented |
| CSV export functionality | Implemented |
| CSV export security measures | Implemented |
| Automated testing | Completed |
| Final regression testing | Completed — 93/93 passed |
| Manual graphical interface testing | Checklist completed |
| Static security analysis | Completed |
| README documentation | Updated |
| Dependency documentation | Uploaded |
| Development diary | Updated locally |
| GitHub repository creation | Completed |
| GitHub project upload | Completed |
| Repository verification | Completed at file-list level |
| Latest documentation upload | Pending verification |
| Lecturer repository access | Pending confirmation |
| Dataset distribution permission | Pending confirmation |
| Assessment report | Pending |
| Final assessment submission | Pending |

---

## Current Limitations

- The application uses a local CSV dataset.
- Real-time healthcare database integration is unavailable.
- The application does not provide user authentication.
- Statistical outliers require human interpretation.
- Automated tests do not cover every possible
  graphical interface interaction.
- Static security analysis cannot identify every
  possible security vulnerability.
- Dataset distribution requires appropriate permission.

---

## Potential Future Improvements

- Database integration.
- Additional statistical visualisations.
- Advanced reporting functionality.
- Improved accessibility.
- Additional graphical interface automation tests.
- Role-based access controls for authorised users.
- Enhanced audit logging.
- Additional performance testing with larger datasets.

---

## Remaining Activities

- Upload and verify the latest development diary.
- Verify the contents of the uploaded tests directory.
- Confirm lecturer access to the private GitHub repository.
- Confirm healthcare dataset distribution permission.
- Confirm retrospective development dates.
- Complete the assessment report.
- Review the assessment marking criteria.
- Organise screenshots and supporting evidence.
- Prepare the final assessment submission files.
- Submit the assessment before the deadline.

Further development diary entries will be added
when these activities have actually been completed.

---

## Overall Development Reflection

The HealthScope project brings together several
important aspects of software development,
including data processing, statistical analysis,
graphical interface development, software testing,
security and version control.

The development process demonstrates the importance
of breaking a complex application into smaller,
manageable and reusable components.

Separating data loading, statistical analysis and
graphical interface functionality improves
maintainability and supports independent testing.

The development of automated tests provides
a systematic approach to verifying software
behaviour and identifying potential problems.

Static security analysis and defensive programming
provide additional support for responsible
software development.

Manual verification complements automated testing
by reviewing interactive functionality and usability.

Git and GitHub provide an organised approach to
managing source code and maintaining a record
of project changes.

The final regression test execution completed
successfully, with all 93 automated tests passing.

The project has now progressed to the final
assessment report and submission preparation stage.

---

HealthScope — Interactive Healthcare Dashboard

Saimon Bhuiyan

CPS4003 — Programming Principles and Techniques

BSc (Hons) Computer Science

St Mary's University, London

Academic Year: 2026

Developed for educational and academic purposes.
