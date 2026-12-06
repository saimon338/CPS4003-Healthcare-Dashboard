# HealthScope – Healthcare Analytics Dashboard

## 1. Project Information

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

## 2. Project Overview

HealthScope is a desktop-based healthcare analytics application
designed to process, analyse and visualise healthcare records
from a structured CSV dataset.

The application provides an interactive graphical interface
through which users can explore patient information, examine
healthcare statistics, identify data quality issues and export
filtered records.

The project demonstrates practical applications of Python
programming, modular software development, statistical
analysis, data validation, graphical user interface design,
software testing and secure data handling.

## 3. Project Objectives

- Load and validate structured healthcare records.
- Handle missing, malformed and invalid data appropriately.
- Calculate descriptive healthcare statistics.
- Provide interactive patient and doctor search facilities.
- Support multiple simultaneous filtering conditions.
- Present healthcare information through interactive charts.
- Identify potential data quality issues.
- Export filtered healthcare records securely.
- Protect the original dataset from accidental modification.
- Maintain readable, modular and maintainable source code.
- Evaluate software reliability through systematic testing.

## 4. Main Application Features

### 4.1 Overview Dashboard

The overview dashboard presents key healthcare indicators:

- Total patient records.
- Average patient age.
- Average hospital stay.
- Total healthcare billing.

The interface provides straightforward navigation between
the main application sections.

### 4.2 Patient Records

The patient management interface supports:

- Case-insensitive patient name searching.
- Case-insensitive doctor name searching.
- Medical condition filtering.
- Admission type filtering.
- Test result filtering.
- Combined filtering.
- Filter reset functionality.
- Dynamic record counts.
- Sequential record numbering.
- Horizontal and vertical scrolling.
- Detailed patient information through a separate window.
- CSV export of filtered records.

### 4.3 Statistical Analysis

The analytical component calculates:

- Total healthcare records.
- Minimum, maximum, mean and median patient age.
- Medical condition frequencies.
- Admission type frequencies.
- Test result frequencies.
- Total, average and median billing.
- Minimum and maximum billing.
- Hospital length-of-stay statistics.
- Billing per hospital day.
- Monthly admission trends.
- Billing comparisons between medical conditions.
- Length-of-stay comparisons between categories.

### 4.4 Interactive Data Visualisation

The analytics interface contains four principal charts:

1. Medical condition distribution.
2. Admission type distribution.
3. Monthly admission trends.
4. Average billing by medical condition.

Users can filter the underlying records by medical condition,
admission type and test result.

The charts are regenerated according to the selected filters.

Monthly admission trends include months with zero admissions
to maintain a continuous chronological timeline.

### 4.5 Chart Navigation

The chart navigation implementation was revised following
manual testing of the original Matplotlib navigation toolbar.

The revised implementation provides:

- Controlled zoom-in functionality.
- Controlled zoom-out functionality.
- A displayed zoom percentage.
- Minimum and maximum zoom limits.
- Reset View functionality.
- PNG chart export.

The supported zoom range is approximately 100% to 305%.

The revised implementation uses centred zooming rather than
unrestricted rectangular zooming and panning.

Automated regression testing passed after the modification.
Complete manual verification of the revised chart controls
remains outstanding.

### 4.6 Data Quality Monitoring

The application identifies potential data quality issues,
including:

- Negative billing amounts.
- Invalid hospital stays.
- Zero-day hospital stays.
- Statistical billing outliers.

Billing outliers are identified using the Interquartile Range
(IQR) method with a multiplier of 1.5.

Flagged records can be inspected through a detailed patient
information window.

Potential anomalies are reported rather than automatically
removed or modified.

### 4.7 CSV Export

The application allows users to export filtered patient
records into a separate CSV file.

Export functionality includes:

- Sequential record numbering.
- Structured column headings.
- Formatted admission and discharge dates.
- Consistent billing values.
- UTF-8 encoding with a byte order mark.
- CSV formula injection mitigation.
- Original dataset overwrite protection.
- File extension validation.
- Error handling.

Manual testing demonstrated that filtered records could be
exported and opened in spreadsheet software.

A SHA-256 comparison also confirmed that the original dataset
remained unchanged during dataset protection testing.

However, the expected overwrite protection warning was not
observed during the manual test. This behaviour requires
further verification.

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12.10 | Core application development |
| Tkinter | Graphical user interface |
| ttk | Interface components |
| Matplotlib | Data visualisation |
| CSV | Dataset loading and export |
| Statistics | Statistical calculations |
| Collections | Frequency analysis |
| Datetime | Date validation and calculations |
| Math | Numerical validation |
| OS | File and path management |
| Unittest | Automated software testing |
| Bandit | Static security analysis |
| Git | Version control |
| GitHub | Repository management |
| PyCharm | Development environment |

The application does not directly import Pandas or NumPy
for healthcare data processing.

## 6. Project Structure

```text
CPS4003_Healthcare_Dashboard/
│
├── main.py
├── dashboard.py
├── analysis.py
├── data_loader.py
├── requirements.txt
├── security_report.txt
├── README.md
├── DEVELOPMENT_LOG.md
├── .gitignore
├── .gitattributes
│
├── healthcare_dataset.csv
│
└── tests/
    ├── test_analysis.py
    ├── test_csv_integration.py
    ├── test_dashboard.py
    ├── test_data_loader.py
    └── test_data_quality.py
```

### File Responsibilities

| File | Responsibility |
|---|---|
| main.py | Supporting application entry point |
| dashboard.py | Graphical interface and user interaction |
| analysis.py | Statistical analysis and data quality calculations |
| data_loader.py | CSV loading, validation and conversion |
| requirements.txt | External package requirements |
| security_report.txt | Bandit security analysis results |
| README.md | Project documentation |
| DEVELOPMENT_LOG.md | Development history and testing activities |
| tests/ | Automated software testing |
| .gitignore | Version control exclusions |
| .gitattributes | Git file handling configuration |

The healthcare dataset is maintained locally and excluded
from the GitHub repository.

## 7. Installation and Execution

### Prerequisites

- Python 3.12 or a compatible later version.
- Tkinter support.
- Access to the authorised healthcare dataset.
- Required external Python packages.

### Install Dependencies

Open a terminal in the project directory and execute:

```bash
python -m pip install -r requirements.txt
```

### Prepare the Dataset

Place the authorised healthcare dataset in the project root
directory using the following filename:

```text
healthcare_dataset.csv
```

### Launch the Application

```bash
python dashboard.py
```

The HealthScope graphical dashboard should open after
successful dataset loading and validation.

## 8. Dataset Information

The application processes a structured educational
healthcare dataset containing 499 valid patient records.

### Dataset Fields

1. Name
2. Age
3. Gender
4. Blood Type
5. Medical Condition
6. Date of Admission
7. Doctor
8. Hospital
9. Insurance Provider
10. Billing Amount
11. Room Number
12. Admission Type
13. Discharge Date
14. Medication
15. Test Results

### Dataset Validation Results

| Metric | Result |
|---|---:|
| Total records processed | 499 |
| Valid records | 499 |
| Rejected records | 0 |
| Validation success rate | 100% |

Successful structural validation does not mean that every
record is free from potential data quality issues.

## 9. Statistical Results

### 9.1 Age Statistics

| Metric | Result |
|---|---:|
| Minimum age | 18 |
| Maximum age | 85 |
| Average age | 50.00 |
| Median age | 49 |

### 9.2 Medical Condition Distribution

| Medical Condition | Records |
|---|---:|
| Diabetes | 91 |
| Cancer | 85 |
| Hypertension | 85 |
| Asthma | 83 |
| Obesity | 80 |
| Arthritis | 75 |
| Total | 499 |

### 9.3 Admission Type Distribution

| Admission Type | Records |
|---|---:|
| Elective | 200 |
| Urgent | 159 |
| Emergency | 140 |
| Total | 499 |

### 9.4 Test Result Distribution

| Test Result | Records |
|---|---:|
| Abnormal | 172 |
| Normal | 171 |
| Inconclusive | 156 |
| Total | 499 |

### 9.5 Billing Statistics

| Metric | Result |
|---|---:|
| Total billing | £12,481,078.27 |
| Average billing | £25,012.18 |
| Median billing | £24,870.10 |
| Minimum billing | -£502.51 |
| Maximum billing | £51,587.94 |

### 9.6 Additional Analytical Results

| Metric | Result |
|---|---:|
| Average hospital stay | 15.90 days |
| Average billing per day | £2,618.28 |

### 9.7 Data Quality Results

| Quality Issue | Identified Records |
|---|---:|
| Negative billing | 1 |
| Invalid hospital stay | 0 |
| Zero-day hospital stay | 0 |
| Statistical billing outliers | 0 |

The negative billing record contains a billing amount of
-£502.51 and is retained for investigation.

The application does not assume that every unusual value
represents an error.

## 10. Automated Testing

Automated testing was implemented using Python's unittest
framework.

The test suite evaluates normal inputs, boundary conditions,
invalid inputs, statistical calculations, CSV integration,
data quality detection and export security helpers.

### Test Coverage Summary

| Test Module | Tests |
|---|---:|
| test_analysis.py | 18 |
| test_data_loader.py | 37 |
| test_csv_integration.py | 15 |
| test_data_quality.py | 8 |
| test_dashboard.py | 15 |
| Total | 93 |

### Latest Regression Test Results

| Metric | Result |
|---|---|
| Test date | Saturday, 5 December 2026 |
| Tests executed | 93 |
| Tests passed | 93 |
| Tests failed | 0 |
| Execution time | 0.058 seconds |
| Test success rate | 100% |

### Execute Automated Tests

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

Latest recorded output:

```text
Ran 93 tests in 0.058s

OK
```

The automated tests provide evidence of the tested
functionality but do not constitute complete graphical
interface testing or measured code coverage.

## 11. Manual Testing

Manual testing was conducted to evaluate the graphical
interface and practical user interactions.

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
| MT12 | Revised chart navigation | Manual verification pending |
| MT13 | Data quality monitoring | Passed |
| MT14 | CSV export | Visually verified |
| MT15 | Dataset overwrite protection | Partially verified |
| MT16 | Application closure | Confirmation pending |

Manual tests are recorded according to the available
evidence rather than being automatically classified as
successful.

## 12. Security Analysis

Bandit was used to perform static security analysis on
the principal application modules.

### Security Analysis Command

```bash
python -m bandit dashboard.py analysis.py data_loader.py -f txt -o security_report.txt
```

### Latest Security Results

| Metric | Result |
|---|---|
| Scan date | Saturday, 5 December 2026 |
| Total lines scanned | 2,290 |
| Lines skipped | 0 |
| Files skipped | 0 |
| High-severity issues | 0 |
| Medium-severity issues | 0 |
| Low-severity issues | 0 |

Bandit reported:

```text
No issues identified.
```

### Defensive Programming Measures

- Structured CSV header validation.
- Required field validation.
- Numerical range validation.
- Date format validation.
- Non-finite billing value rejection.
- Controlled exception handling.
- CSV formula injection mitigation.
- Original dataset path protection.
- Export file extension validation.
- Empty dataset handling.
- Restricted chart zoom limits.

### Dataset Integrity Verification

The original healthcare dataset was backed up before
manual overwrite protection testing.

SHA-256 hashes of the original dataset and its backup
were compared after the test.

The comparison returned True, confirming that the original
dataset contents remained identical to the backup.

The expected graphical warning was not observed, so
complete overwrite protection behaviour remains subject
to further verification.

Static security analysis cannot guarantee that software
is completely free from vulnerabilities.

## 13. Software Design Principles

The project applies several fundamental programming and
software engineering principles:

- Modular programming.
- Object-oriented programming.
- Separation of responsibilities.
- Reusable functions.
- Descriptive variable and function names.
- Defensive programming.
- Exception handling.
- Input validation.
- Maintainability.
- Version control.
- Systematic software testing.

Data loading, analytical calculations and graphical
presentation are maintained in separate modules to reduce
unnecessary dependencies between components.

## 14. Ethical and Data Protection Considerations

HealthScope is intended for educational healthcare data
analysis rather than operational clinical decision-making.

The project considers:

- Responsible handling of healthcare information.
- Preservation of the original dataset.
- Avoidance of unnecessary public data disclosure.
- Transparent statistical calculations.
- Responsible interpretation of unusual data.
- Secure export practices.
- Recognition of analytical limitations.

The healthcare dataset, generated exports and temporary
backup files are excluded from the GitHub repository.

The application should not be used with identifiable
real-world patient information without appropriate
authorisation and additional security controls.

## 15. Project Limitations

- The application uses a local CSV dataset.
- No live healthcare database is connected.
- User authentication and role-based access are not
  implemented.
- The interface is designed primarily for desktop use.
- Statistical outliers require contextual interpretation.
- Automated tests do not cover every graphical interaction.
- The revised chart navigation requires further manual
  verification.
- Centred zooming does not provide unrestricted chart
  panning or rectangular zoom selection.
- Static security analysis cannot identify every possible
  security vulnerability.
- Some manual testing results remain partially verified.

## 16. Future Improvements

Potential future improvements include:

- Database integration.
- Role-based authentication.
- Encrypted storage.
- More advanced analytical techniques.
- Additional graphical visualisations.
- Improved accessibility.
- Automated graphical interface testing.
- More flexible chart navigation.
- Larger dataset performance testing.
- Enhanced audit logging.
- More comprehensive export validation.

## 17. Version Control

Git and GitHub are used to maintain the development
history of the application.

Repository:

https://github.com/saimon338/CPS4003-Healthcare-Dashboard

The repository contains application source code, automated
tests, project documentation and security analysis results.

The original healthcare dataset and temporary development
files are maintained outside version control.

### Verified GitHub Update

| Information | Details |
|---|---|
| Date | Sunday, 6 December 2026 |
| Branch | main |
| Verified commit | 17d2e66 |
| Total commits at verification | 7 |
| Upload status | Successful |

The verified update included:

- dashboard.py
- security_report.txt
- README.md
- DEVELOPMENT_LOG.md

The student identification information was subsequently
added to the project documentation.

## 18. Development Documentation

The DEVELOPMENT_LOG.md file provides a chronological
record of project development, implementation decisions,
testing activities, identified problems and improvements.

## 19. Author

**Student Name:** Saimon Bhuiyan

**Student ID (RegNum):** 2515865

**Programme:** BSc (Hons) Computer Science

**University:** St Mary's University, Twickenham, London

**Module:** CPS4003 – Programming Principles and Techniques

**Academic Year:** 2026

**Last Documentation Update:** Sunday, 6 December 2026