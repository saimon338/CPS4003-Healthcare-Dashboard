# HealthScope — Development Diary

## Project Information

- Student: Saimon Bhuiyan
- University: St Mary's University, London
- Programme: BSc (Hons) Computer Science
- Module: CPS4003 — Programming Principles and Techniques
- Assessment: Assessment 2
- Submission Deadline: 11 December 2026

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

| Metric | Result |
|---|---:|
| Total records processed | 499 |
| Valid records | 499 |
| Rejected records | 0 |
| Validation success rate | 100% |
| Average age | Approximately 50 years |
| Average hospital stay | 15.90 days |
| Total billing | £12,481,078.27 |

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

### Charts Implemented
- Medical condition distribution.
- Admission type distribution.
- Monthly admission trends.
- Average billing by medical condition.

### Learning and Reflection
Interactive visualisations allow users to explore
healthcare information more effectively than static
tables alone. Filtering also allows users to focus
on specific categories of healthcare records.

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

Security considerations should be incorporated
throughout development rather than treated as
a separate activity at the end of the project.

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
|---|---:|
| Statistical analysis | 18 |
| Data quality | 8 |
| Data loader | 37 |
| CSV integration | 15 |
| Dashboard security | 15 |
| Total | 93 |

### Recorded Test Execution

- Total tests executed: 93
- Successful tests: 93
- Failed tests: 0
- Recorded execution time: 0.053 seconds

A recorded execution of the complete test suite
reported 93 successful tests.

The dashboard security tests were subsequently refined
to address PyCharm inspection warnings. The final
regression test result should be retained as evidence.

### Learning and Reflection
Testing security-related functionality is important
because successful statistical calculations alone
do not demonstrate that an application handles
data safely.

Automated tests also help identify unintended changes
when existing functions are modified.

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

| Technology | Version |
|---|---|
| Python | 3.12.10 |
| Development environment | PyCharm |
| Matplotlib | 3.11.2 |
| Bandit | 1.9.4 |
| Git | 2.45.1.windows.1 |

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

Recording dependencies also helps other developers
reproduce the development environment.

---

## Entry 11 — Thursday, 3 December 2026

### Activity
Git version control and GitHub repository deployment.

### Work Undertaken
- Verified Git installation.
- Initialised the local Git repository.
- Configured the .gitignore file.
- Verified excluded files and directories.
- Staged the 14 project files.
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
without deleting existing commits or using a forced
push.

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
| Upload status | Successful |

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

### Outcome

The Healthcare Dashboard project was successfully
uploaded to GitHub, with three commits recorded at
the time of verification.

The repository remains private to protect academic
work and prevent unauthorised distribution.

### Learning and Reflection

Version control helps maintain an organised development
history, preserve source code and manage changes
throughout the software development lifecycle.

This activity also demonstrates the importance of
understanding the relationship between local and
remote repositories.

Merging independent repository histories preserves
existing development records without unnecessarily
overwriting previous commits.

### Repository Link

https://github.com/saimon338/CPS4003-Healthcare-Dashboard

---

## Version Control Statement

Initial development was undertaken locally in PyCharm
before the project was uploaded to GitHub.

This development diary retrospectively documents
earlier development activities.

GitHub commit dates represent the actual dates on
which commits are made.

Historical commits have not been fabricated or
backdated.

The dates and activities recorded in Entries 01–04
are retrospective and require confirmation against
the original development records.

---

## Ethical Considerations

The application uses synthetic healthcare information
for educational purposes.

Identified outliers should not be interpreted as
confirmed medical or financial errors.

The application must not be used for clinical
decision-making.

Real patient information must not be uploaded to
repositories without appropriate authorisation.

The healthcare dataset has been excluded from the
GitHub repository as a precaution until distribution
permission is confirmed.

Exported healthcare information should be handled
responsibly and securely.

---

## Generative AI Acknowledgement

Generative AI tools, including ChatGPT, were used
during the development process to assist with:

- Understanding programming concepts.
- Code generation and refinement.
- Debugging and troubleshooting.
- Automated test development.
- Security improvement suggestions.
- Project documentation.
- Git and GitHub configuration guidance.

AI-assisted outputs require independent review,
understanding, testing and verification.

The use of generative AI must be declared in
accordance with the university's assessment
requirements.

---

## Current Project Status

| Activity | Status |
|---|---|
| Data loading and validation | Implemented |
| Statistical analysis | Implemented |
| Interactive graphical dashboard | Implemented |
| Patient searching and filtering | Implemented |
| Interactive visualisations | Implemented |
| Data quality monitoring | Implemented |
| CSV export security measures | Implemented |
| Automated testing | 93 tests previously passed |
| Static security analysis | Completed |
| README documentation | Uploaded |
| Dependency documentation | Uploaded |
| Development diary | Prepared |
| GitHub repository creation | Completed |
| GitHub project upload | Completed |
| Repository verification | Completed at file-list level |
| Final regression testing | Pending confirmation |
| Manual graphical interface testing | Pending verification |
| Lecturer repository access | Pending confirmation |
| Dataset distribution permission | Pending confirmation |
| Assessment report | Pending |
| Final assessment submission | Pending |

---

## Remaining Activities

- Confirm final automated regression test results.
- Complete manual graphical interface testing.
- Verify the contents of the uploaded tests directory.
- Confirm lecturer access to the private GitHub repository.
- Confirm healthcare dataset distribution permission.
- Complete the assessment report.
- Review the assessment marking criteria.
- Organise screenshots and supporting evidence.
- Prepare the final submission files.
- Submit the assessment before the deadline.

Further development diary entries will be added when
these activities have actually been completed.

---

## Overall Development Reflection

The HealthScope project brings together several
important aspects of software development, including
data processing, statistical analysis, graphical
interface development, software testing, security
and version control.

The development process demonstrates the importance
of breaking a complex application into smaller,
manageable and reusable components.

Automated testing and static security analysis provide
useful evidence of software reliability, while
documentation and version control support future
maintenance and reproducibility.

Further manual verification and final assessment
preparation are necessary before the project can
be considered ready for submission.

---

HealthScope — Interactive Healthcare Dashboard

CPS4003 — Programming Principles and Techniques

St Mary's University, London

Academic Year: 2026

Developed for educational and academic purposes.
