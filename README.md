# HealthScope — Interactive Healthcare Dashboard

## Project Information

| Information | Details |
|---|---|
| Student | Saimon Bhuiyan |
| University | St Mary's University, London |
| Programme | BSc (Hons) Computer Science |
| Module | CPS4003 — Programming Principles and Techniques |
| Assessment | Assessment 2 |
| Submission Deadline | 11 December 2026 |
| Programming Language | Python 3.12.10 |
| Development Environment | PyCharm |

## 1. Project Overview

HealthScope is an interactive healthcare data analysis
dashboard developed as part of the CPS4003 Programming
Principles and Techniques assessment.

The application provides a user-friendly interface for
exploring, analysing and visualising healthcare records.

It demonstrates modular programming, data validation,
statistical analysis, graphical user interface development,
automated testing and defensive programming techniques.

The project uses synthetic healthcare data for educational
purposes.

## 2. Project Objectives

- Develop a functional and interactive healthcare dashboard.
- Implement reliable CSV data loading and validation.
- Perform descriptive statistical analysis.
- Provide interactive healthcare data visualisations.
- Implement patient searching and combined filtering.
- Identify potential data quality issues.
- Support secure CSV data exporting.
- Demonstrate systematic software testing.
- Maintain clear and organised project documentation.

## 3. Key Features

### Overview Dashboard

- Total healthcare records.
- Average patient age.
- Average hospital stay.
- Total healthcare billing.
- Summary statistics.

### Patient Records

- Patient name searching.
- Doctor name searching.
- Medical condition filtering.
- Admission type filtering.
- Test result filtering.
- Combined filtering.
- Individual patient record details.
- Horizontal and vertical table scrolling.
- Filtered CSV data export.

### Statistical Analysis

- Patient age statistics.
- Medical condition frequencies.
- Admission type frequencies.
- Test result frequencies.
- Healthcare billing statistics.
- Length of stay analysis.
- Billing per day calculations.
- Monthly admission trends.
- Comparative healthcare analysis.

### Interactive Visualisations

- Medical condition distribution bar chart.
- Admission type distribution pie chart.
- Monthly admission trends line chart.
- Average billing by medical condition bar chart.
- Interactive filtering.
- Chart navigation and zoom controls.

### Data Quality Monitoring

- Negative billing detection.
- Invalid hospital stay detection.
- Zero-day hospital stay detection.
- Billing outlier detection using the interquartile range.
- Individual data quality findings.
- Access to associated patient record details.

### Security Features

- CSV structure validation.
- Required field validation.
- Numerical and date validation.
- Exception handling.
- Spreadsheet formula injection mitigation.
- Original dataset overwrite protection.
- Export file extension validation.
- Defensive record selection checks.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12.10 | Application development |
| Tkinter | Graphical user interface |
| Matplotlib 3.11.2 | Data visualisation |
| CSV | Healthcare data processing |
| Statistics | Statistical calculations |
| Datetime | Date processing |
| Unittest | Automated software testing |
| Bandit 1.9.4 | Static security analysis |
| PyCharm | Development environment |
| Git | Version control |
| GitHub | Repository management |

## 5. Project Structure

    CPS4003_Healthcare_Dashboard/
    |
    |-- dashboard.py
    |-- analysis.py
    |-- data_loader.py
    |-- main.py
    |-- healthcare_dataset.csv
    |-- requirements.txt
    |-- README.md
    |-- DEVELOPMENT_LOG.md
    |-- security_report.txt
    |-- .gitignore
    |-- .gitattributes
    |
    |-- tests/
        |-- test_analysis.py
        |-- test_data_quality.py
        |-- test_data_loader.py
        |-- test_csv_integration.py
        |-- test_dashboard.py

### File Responsibilities

- dashboard.py: Graphical interface, interactive charts,
  filtering and CSV export functionality.

- analysis.py: Statistical calculations and healthcare
  data quality analysis.

- data_loader.py: CSV loading, validation and conversion
  of healthcare records.

- tests/: Automated unit, integration and security tests.

- requirements.txt: External Python dependencies.

- DEVELOPMENT_LOG.md: Dated development activities,
  technical improvements and reflections.

- security_report.txt: Recorded Bandit security analysis.

- .gitignore: Files excluded from version control.

- .gitattributes: Git file handling configuration.

## 6. Installation and Setup

### Prerequisites

- Python 3.12 or compatible later version.
- Git.
- Tkinter support.
- Access to the authorised healthcare dataset.

### Install Dependencies

Open a terminal inside the project directory and run:

    python -m pip install -r requirements.txt

### Dataset Setup

Place the authorised healthcare_dataset.csv file in
the main project directory.

The dataset is excluded from Git version control as
a precaution against unauthorised distribution.

Users must obtain the dataset through an authorised
source before running the application.

### Run the Application

    python dashboard.py

The HealthScope graphical dashboard should open.

## 7. Dataset Information

The dataset contains 15 healthcare-related fields:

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

### Recorded Data Validation Results

| Metric | Result |
|---|---:|
| Total records processed | 499 |
| Valid records | 499 |
| Rejected records | 0 |
| Validation success rate | 100% |

### Recorded Statistical Results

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

These results relate to the dataset used during
development and may change if the dataset is replaced.

## 8. Automated Testing

The project uses Python's unittest framework to
evaluate statistical calculations, data validation,
CSV integration and dashboard security functionality.

### Test Coverage

| Test Category | Number of Tests |
|---|---:|
| Statistical analysis | 18 |
| Data quality analysis | 8 |
| Data loader validation | 37 |
| CSV integration | 15 |
| Dashboard security | 15 |
| Total | 93 |

### Recorded Test Results

- Total tests executed: 93
- Successful tests: 93
- Failed tests: 0
- Recorded execution time: 0.053 seconds

These results represent a recorded development test
execution. Tests should be rerun after any code changes.

### Run Automated Tests

    python -m unittest discover -s tests -p "test_*.py" -v

## 9. Static Security Analysis

Bandit was used to identify common Python security
issues within the main application modules.

### Recorded Security Results

| Security Metric | Result |
|---|---:|
| Lines of code scanned | 2,124 |
| Low severity issues | 0 |
| Medium severity issues | 0 |
| High severity issues | 0 |
| Files skipped | 0 |

### Run Security Analysis

    python -m bandit dashboard.py analysis.py data_loader.py

### Generate Security Report

    python -m bandit dashboard.py analysis.py data_loader.py -f txt -o security_report.txt

The recorded security analysis is available in
security_report.txt.

A successful static security scan does not guarantee
that an application is completely free from vulnerabilities.

## 10. Software Design Principles

The project incorporates the following programming
and software development principles:

- Modular programming.
- Separation of concerns.
- Reusable functions.
- Object-oriented programming.
- Input validation.
- Exception handling.
- Defensive programming.
- Readable variable and function names.
- Automated regression testing.
- Maintainable documentation.

Separating the graphical interface, statistical
analysis and data loading functionality improves
maintainability and supports independent testing.

## 11. Ethical Considerations

HealthScope is intended exclusively for educational
and demonstration purposes.

The application is not designed to provide medical
diagnoses, treatment recommendations or clinical
decision-making support.

Potential data quality issues and statistical outliers
are identified for further investigation rather than
automatically classified as incorrect records.

Real patient information must not be uploaded to
GitHub or distributed without appropriate authorisation.

Exported healthcare information should be handled
responsibly and securely.

## 12. Current Limitations

- The application uses a local CSV dataset.
- Real-time healthcare database integration is unavailable.
- The application does not provide user authentication.
- Statistical outliers require human interpretation.
- Automated tests do not cover every graphical
  interface interaction.
- Static security analysis cannot identify every
  possible security vulnerability.

## 13. Potential Future Improvements

- Database integration.
- Additional statistical visualisations.
- Advanced reporting functionality.
- Improved accessibility.
- Additional graphical interface testing.
- Role-based access controls for authorised users.
- Enhanced audit logging.

## 14. Development Diary and Version Control

Development activities, technical challenges, solutions,
testing outcomes and reflections are documented in:

    DEVELOPMENT_LOG.md

Git commits record the actual dates of repository
changes. Earlier local development activities are
documented retrospectively in the development diary.

### GitHub Repository

https://github.com/saimon338/CPS4003-Healthcare-Dashboard

The repository is private to protect academic work
and prevent unauthorised distribution.

## 15. Author

Saimon Bhuiyan

BSc (Hons) Computer Science

St Mary's University, London

CPS4003 — Programming Principles and Techniques

Academic Year: 2026

---

HealthScope — Healthcare Data Analysis and Visualisation

Developed for educational and academic purposes.
