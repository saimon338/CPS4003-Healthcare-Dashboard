# HealthScope - Healthcare Analytics Dashboard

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
| Project | HealthScope - Healthcare Analytics Dashboard |
| Programming Language | Python 3.12.10 |
| Development Environment | PyCharm |
| Submission Deadline | Friday, 11 December 2026 |

## 2. Project Overview

HealthScope is a desktop application developed to make healthcare data easier to understand, analyse and explore.

The application provides an interactive graphical interface where users can search patient records, apply filters, view statistical summaries, explore charts and identify potential data quality issues.

The main aim of this project was to apply fundamental programming principles to a practical data analysis problem while developing an application that is organised, reliable and easy to use.

## 3. Project Objectives

- Load and validate healthcare records from a CSV file.
- Calculate meaningful healthcare statistics.
- Provide interactive patient and doctor searching.
- Allow users to combine multiple filters.
- Present healthcare information through charts.
- Identify unusual or potentially problematic records.
- Export filtered records and analytical charts.
- Protect the original healthcare dataset.
- Maintain readable, modular and testable source code.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12.10 | Application development |
| Tkinter | Graphical user interface |
| Matplotlib | Data visualisation |
| CSV | Data loading and exporting |
| Statistics | Statistical calculations |
| Datetime | Date processing |
| Unittest | Automated testing |
| Bandit | Static security analysis |
| Git | Version control |
| GitHub | Repository management |
| PyCharm | Development environment |
| PowerShell | Independent file verification |

## 5. Project Structure

    CPS4003_Healthcare_Dashboard/
    |
    |-- analysis.py
    |-- dashboard.py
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
        |-- test_csv_integration.py
        |-- test_dashboard.py
        |-- test_data_loader.py
        |-- test_data_quality.py

Temporary testing files, backups and virtual environment files are not intended to form part of the final software submission.

## 6. System Architecture

The application is divided into three main modules.

### data_loader.py

Responsible for loading, validating and converting healthcare records into suitable Python data structures.

### analysis.py

Responsible for statistical calculations, healthcare comparisons, admission trends and data quality monitoring.

### dashboard.py

Responsible for the graphical interface, searching, filtering, chart generation and export functionality.

Separating these responsibilities makes the application easier to maintain and allows analytical functions to be tested independently of the graphical interface.

## 7. Main Application Features

### Overview

The Overview page provides a summary of the healthcare dataset, including:

- Total healthcare records.
- Average patient age.
- Average hospital stay.
- Total billing amount.

### Patient Explorer

The Patient Explorer allows users to:

- Search by patient or doctor name.
- Filter by medical condition.
- Filter by admission type.
- Filter by test result.
- Combine multiple filters.
- Reset filtering selections.
- View individual patient details.
- Navigate records using scrollbars.
- Export filtered records.

### Healthcare Analytics

The Analytics page provides four visualisations:

1. Patients by medical condition.
2. Admission type distribution.
3. Monthly admission trends.
4. Average billing by medical condition.

Users can apply filters, zoom in, zoom out, reset chart views and save charts as PNG images.

### Data Quality

The Data Quality page identifies:

- Negative billing amounts.
- Invalid hospital stays.
- Zero-day hospital stays.
- Statistical billing outliers.

Users can inspect flagged records without modifying the original dataset.

## 8. Dataset Validation

The application checks the dataset before performing statistical calculations.

Validation includes:

- Required column headings.
- Duplicate column headings.
- Missing or empty fields.
- Valid patient ages.
- Valid room numbers.
- Numerical billing values.
- Admission and discharge date formats.
- Unexpected CSV fields.

Invalid records are reported rather than silently accepted.

### Validation Results

| Measurement | Result |
|---|---:|
| Total records processed | 499 |
| Valid records loaded | 499 |
| Rejected records | 0 |
| Validation success rate | 100% |

Although the assessment brief refers to 500 records, the supplied dataset processed by HealthScope contains 499 records.

## 9. Statistical Results

| Measurement | Result |
|---|---:|
| Total records | 499 |
| Minimum age | 18 |
| Maximum age | 85 |
| Average age | 50.00 |
| Median age | 49 |
| Average hospital stay | 15.90 days |
| Total billing | GBP 12,481,078.27 |
| Average billing | GBP 25,012.18 |
| Median billing | GBP 24,870.10 |
| Minimum billing | GBP -502.51 |
| Maximum billing | GBP 51,587.94 |
| Average billing per day | GBP 2,618.28 |

### Medical Condition Distribution

| Medical Condition | Records |
|---|---:|
| Cancer | 85 |
| Obesity | 80 |
| Diabetes | 91 |
| Asthma | 83 |
| Hypertension | 85 |
| Arthritis | 75 |
| Total | 499 |

### Admission Type Distribution

| Admission Type | Records |
|---|---:|
| Urgent | 159 |
| Emergency | 140 |
| Elective | 200 |
| Total | 499 |

### Test Result Distribution

| Test Result | Records |
|---|---:|
| Normal | 171 |
| Inconclusive | 156 |
| Abnormal | 172 |
| Total | 499 |

## 10. Advanced Features

### Interactive Filtering

The application allows users to combine search terms and categorical filters.

Filtered records are stored separately so that the original dataset remains unchanged.

### Outlier Detection

The Interquartile Range (IQR) method is used to identify potential billing outliers.

    IQR = Q3 - Q1

    Lower boundary = Q1 - 1.5 * IQR

    Upper boundary = Q3 + 1.5 * IQR

Negative billing amounts are investigated separately.

The application identified one negative billing record of GBP -502.51.

### Interactive Chart Navigation

The original Matplotlib navigation toolbar was replaced with controlled chart navigation after unexpected zoom behaviour was observed during manual testing.

The revised controls include:

- Zoom In.
- Zoom Out.
- Reset View.
- Save Chart.

Manual testing confirmed zoom levels of 100%, 125% and 156%.

Zooming can restrict the visible chart area, but the reset function restores the original axis ranges.

## 11. Export Functionality

### CSV Export

Users can export filtered healthcare records into a separate CSV file.

The exported file includes structured headings, record numbering and formatted values.

Spreadsheet formula injection mitigation and file extension checks are included.

On Sunday, 6 December 2026, the Diabetes filter was applied and 91 records were exported.

Independent PowerShell verification confirmed that the exported file contained exactly 91 records, all belonging to the Diabetes category.

### PNG Export

Analytical charts can be exported as PNG images.

The medical condition chart was successfully exported and opened independently on 6 December 2026.

The exported image retained its chart title, axis labels and all six medical condition categories.

The verified test image had a resolution of 1375 x 582 pixels.

## 12. Automated Testing

The application uses Python's unittest framework.

Tests cover normal inputs, invalid inputs, boundary conditions, exception handling and selected security-related functions.

| Test Category | Tests Passed |
|---|---:|
| Statistical analysis | 18 |
| Data loading and validation | 37 |
| CSV integration | 15 |
| Data quality | 8 |
| Dashboard helper functions | 15 |
| Total | 93 |

### Latest Verified Results

Date: Sunday, 6 December 2026

    Ran 93 tests in 0.124s

    OK

All 93 automated tests passed successfully.

Automated testing does not cover every possible graphical interaction, so manual testing was also conducted.

## 13. Manual Testing

Manual testing was used to evaluate the graphical interface and application behaviour.

| Test | Observed Result |
|---|---|
| Dataset loading | 499 valid records |
| Patient and doctor searching | Demonstrated |
| Diabetes filtering | 91 records |
| Emergency filtering | 140 records |
| Abnormal test result filtering | 172 records |
| Combined filtering | 10 records |
| Filter reset | 499 records restored |
| Patient details | Displayed successfully |
| Table scrolling | Demonstrated |
| Chart visualisation | Four charts displayed |
| Interactive analytics filtering | Demonstrated |
| Chart zoom in | 156% verified |
| Chart zoom out | 125% verified |
| Chart reset | 100% verified |
| PNG chart export | Passed |
| CSV export verification | 91 Diabetes records |
| Negative billing detection | One record identified |
| Application closure | Exit code 0 |
| Dataset overwrite protection | Passed |
| Dataset integrity | Hash comparisons returned True |

The final eight planned evidence categories were completed on Sunday, 6 December 2026.

## 14. Security Analysis

Bandit was used to examine the main Python modules for potential security issues.

Latest verified scan: Saturday, 5 December 2026.

| Security Measurement | Result |
|---|---:|
| Lines of code scanned | 2290 |
| High severity findings | 0 |
| Medium severity findings | 0 |
| Low severity findings | 0 |
| Lines skipped | 0 |
| Files skipped | 0 |

The scan reported no identified security issues.

These results provide useful static analysis evidence but do not guarantee complete application security.

## 15. Dataset Protection and Integrity

The application includes protection against accidentally overwriting its source healthcare dataset.

On Sunday, 6 December 2026, a temporary copy of the application and dataset was created to test this feature safely.

An attempt was made to export 91 filtered records using the temporary source dataset's filename.

The application displayed the following warning:

    The original healthcare dataset cannot be overwritten.
    Please select a different filename.

SHA-256 hash comparisons were performed after the test.

| Integrity Check | Result |
|---|---|
| Temporary dataset before and after testing | True |
| Original project dataset and current backup | True |

The results confirmed that the tested overwrite attempt did not modify the temporary dataset.

The original project dataset also remained identical to its newly established backup.

The backup comparison establishes integrity relative to the testing baseline rather than proving that the dataset has never been modified historically.

## 16. Installation and Execution

### Requirements

- Python 3.12 or later.
- Required packages listed in requirements.txt.
- Healthcare dataset placed in the project directory.

### Install Dependencies

    python -m pip install -r requirements.txt

### Launch the Application

    python dashboard.py

### Run Automated Tests

    python -m unittest discover -s tests -p "test_*.py" -v

### Run Security Analysis

    python -m bandit dashboard.py analysis.py data_loader.py -f txt -o security_report.txt

### Verify Application Closure

After closing the application in PowerShell:

    $LASTEXITCODE

An exit code of zero indicates successful process termination.

## 17. Version Control and Development History

Git and GitHub were used to maintain the project's development history.

The development log records important implementation decisions, testing activities, debugging experiences and improvements.

Repository:

https://github.com/saimon338/CPS4003-Healthcare-Dashboard

The healthcare dataset is excluded from the GitHub repository to avoid unnecessary data disclosure.

## 18. Ethical Considerations

HealthScope was developed for educational purposes.

Healthcare records should be handled responsibly, and unusual values should be investigated rather than automatically removed or modified.

The application is not intended to provide medical advice or support clinical decision-making.

The analytical results should not be generalised beyond the supplied dataset.

## 19. Limitations and Future Improvements

Although the application provides the planned analytical features, several areas could be improved.

Current limitations include:

- Dependence on local CSV storage.
- No user authentication.
- No database integration.
- Limited chart navigation compared with unrestricted panning.
- Chart content may become cropped at higher zoom levels.
- Limited automated graphical interface testing.
- Potential performance limitations with substantially larger datasets.

Future improvements could include:

- Database integration.
- Improved accessibility.
- Additional healthcare visualisations.
- More flexible chart navigation.
- Automated graphical interface testing.
- Stronger data access controls.

## 20. Conclusion

HealthScope brings together data validation, statistical analysis, interactive visualisation and data quality monitoring within a single desktop application.

Developing this project provided practical experience in modular programming, debugging, exception handling, testing and version control.

The final testing activities demonstrated the importance of independently verifying application behaviour rather than relying only on success messages.

All eight planned final evidence categories were completed on 6 December 2026.

The application provides a functional foundation for further development while demonstrating the programming principles explored throughout CPS4003.

---

Last updated: Sunday, 6 December 2026.