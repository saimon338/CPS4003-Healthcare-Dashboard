# HealthScope - Development Log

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

## 2. Purpose of the Development Log

This development log records the progress of HealthScope
throughout the development process.

It includes the main programming activities, technical
decisions, challenges, debugging experiences, testing
results and improvements made to the application.

The purpose of maintaining this log was to document how
the application developed over time and reflect on the
practical experience gained throughout the project.

---

## Entry 01 - Understanding the Assessment Requirements

**Development stage:** Initial planning

I started by reviewing the assessment requirements to
understand what the application needed to achieve.

The main requirements included loading healthcare records,
performing statistical calculations, searching records,
visualising information and implementing advanced features.

I divided the project into smaller tasks so that each
requirement could be addressed systematically.

### Main Activities

- Reviewed the assessment requirements.
- Identified the required application features.
- Considered suitable Python libraries.
- Planned the development structure.
- Identified testing and documentation requirements.

This initial planning helped establish a clear direction
for the project.

---

## Entry 02 - Development Environment Setup

**Development stage:** Initial setup

I prepared the development environment using PyCharm
and Python 3.12.10.

A virtual environment was used to manage project
dependencies separately from other Python projects.

### Main Activities

- Created the project directory.
- Configured the Python interpreter.
- Prepared the virtual environment.
- Installed the required libraries.
- Organised the initial project files.

Using a dedicated development environment made the
project easier to manage and reduced dependency conflicts.

---

## Entry 03 - Healthcare Dataset Exploration

**Development stage:** Data preparation

I examined the healthcare dataset to understand its
structure and the information available for analysis.

The dataset contained fields relating to patient details,
medical conditions, hospital admissions, billing amounts
and test results.

### Main Activities

- Examined the CSV column headings.
- Identified numerical and categorical fields.
- Reviewed admission and discharge date formats.
- Considered possible data quality issues.
- Identified suitable statistical calculations.

The supplied dataset contained 499 healthcare records.

Understanding the dataset before developing the application
helped me make more appropriate programming decisions.

---

## Entry 04 - Data Loading and Statistical Analysis

**Development stage:** Core implementation

I developed the initial data loading and analytical
functionality.

Python's csv.DictReader was used to represent healthcare
records as dictionaries.

This made it easier to access individual fields using
meaningful column names.

### Implemented Features

- CSV data loading.
- Total record counting.
- Age statistics.
- Medical condition frequencies.
- Admission type frequencies.
- Test result frequencies.
- Billing statistics.
- Patient searching.

The analytical functions were organised separately from
the data loading functionality to improve maintainability.

---

## Entry 05 - Improved Data Validation

**Date:** Thursday, 3 December 2026

I improved the validation process to ensure that unsuitable
records would not affect the application's calculations.

### Validation Improvements

- Required column checking.
- Duplicate heading detection.
- Missing field validation.
- Empty field validation.
- Age validation.
- Room number validation.
- Numerical billing validation.
- Date format validation.
- Exception handling.

Valid records were converted into suitable Python data
types before being passed to the analytical functions.

### Results

| Measurement | Result |
|---|---:|
| Records processed | 499 |
| Valid records | 499 |
| Rejected records | 0 |
| Validation success rate | 100% |

The validation process provided a more reliable foundation
for the remaining application features.

---

## Entry 06 - CSV Integration Testing

**Date:** Thursday, 3 December 2026

I expanded the automated testing suite to examine how the
data loading functions handled different CSV structures.

### Test Scenarios

- Valid healthcare records.
- Multiple valid records.
- Missing column headings.
- Empty CSV files.
- Invalid numerical values.
- Invalid date formats.
- Missing fields.
- Unexpected additional fields.
- Malformed CSV content.
- Negative billing values.

The integration tests used controlled CSV inputs to examine
the behaviour of the data loading functions.

The testing suite reached 78 automated tests during this
stage of development.

---

## Entry 07 - Graphical User Interface Development

**Date:** Thursday, 3 December 2026

I developed the graphical interface using Tkinter.

The aim was to make healthcare information easier to
explore without requiring users to interact directly
with the Python terminal.

The application was named HealthScope.

### Main Interface Sections

- Overview.
- Patients.
- Analytics.
- Data Quality.

A consistent colour scheme and sidebar navigation were
introduced to make the interface easier to understand.

The Overview page displayed the main statistical
indicators in separate summary cards.

---

## Entry 08 - Advanced Analytical Features

**Date:** Thursday, 3 December 2026

I extended the analytical functionality beyond the
basic statistical requirements.

### Additional Features

- Average hospital stay.
- Median hospital stay.
- Hospital stay comparisons.
- Billing comparisons.
- Billing per day calculations.
- Monthly admission trends.
- Data quality monitoring.
- Statistical outlier detection.

Hospital stays were calculated using the difference
between admission and discharge dates.

Billing per day calculations excluded non-positive stay
durations to avoid division-by-zero errors.

The Interquartile Range method was introduced to identify
potential billing outliers.

These features made the application more useful for
exploring healthcare information.

---

## Entry 09 - Defensive Programming Improvements

**Date:** Thursday, 3 December 2026

I introduced additional defensive programming measures
to improve the reliability of the application.

### Improvements

- File handling exceptions.
- Numerical input validation.
- Date validation.
- Empty dataset handling.
- Spreadsheet formula injection mitigation.
- Export file extension validation.
- Source dataset overwrite protection.

These measures were introduced because an application
should respond appropriately to unexpected situations
rather than assuming that every input will be valid.

---

## Entry 10 - Expanded Automated Testing

**Date:** Thursday, 3 December 2026

I expanded the testing suite to cover additional dashboard
helper functions and security-related behaviour.

### Testing Areas

| Test Category | Number of Tests |
|---|---:|
| Statistical analysis | 18 |
| Data loading and validation | 37 |
| CSV integration | 15 |
| Data quality | 8 |
| Dashboard helper functions | 15 |
| Total | 93 |

The automated testing suite increased from 78 to 93 tests.

Additional tests examined spreadsheet formula injection
mitigation and source dataset path protection.

Automated testing made it easier to identify whether
changes affected existing functionality.

---

## Entry 11 - Initial Security Analysis and Version Control

**Date:** Thursday, 3 December 2026

I used Bandit to examine the main Python modules for
potential security issues.

The earlier security scan covered 2124 lines of code
and reported no identified security findings.

I also introduced Git and GitHub to maintain the
project's development history.

### Main Activities

- Reviewed static security analysis results.
- Prepared the project repository.
- Organised tracked project files.
- Excluded unnecessary local files.
- Maintained development documentation.

The healthcare dataset was excluded from the repository
to avoid unnecessary data disclosure.

---

## Entry 12 - Overview Dashboard Verification

**Date:** Saturday, 5 December 2026

I manually tested the Overview page to ensure that
the displayed statistics matched the analytical results.

### Verified Results

| Measurement | Result |
|---|---:|
| Total records | 499 |
| Average patient age | 50.00 |
| Average hospital stay | 15.90 days |
| Total billing | GBP 12,481,078.27 |

The Overview page displayed the main healthcare
indicators in a clear and accessible format.

This test helped confirm that the analytical functions
were correctly connected to the graphical interface.

---

## Entry 13 - Patient and Doctor Searching

**Date:** Saturday, 5 December 2026

I tested the Patient Explorer's searching functionality.

The search feature supports partial and case-insensitive
matching for both patient and doctor names.

### Main Activities

- Tested patient name searching.
- Tested partial doctor name searching.
- Reviewed matching patient records.
- Checked search result counts.

A partial search for "amanda ga" successfully identified
a record associated with Amanda Garcia.

This feature makes it easier to locate relevant records
without entering a complete name.

---

## Entry 14 - Interactive Filtering and Patient Details

**Date:** Saturday, 5 December 2026

I tested the individual and combined filtering options
available in the Patient Explorer.

### Filtering Results

| Filter | Records Displayed |
|---|---:|
| Diabetes | 91 |
| Emergency admission | 140 |
| Abnormal test results | 172 |
| Diabetes, Emergency and Abnormal | 10 |
| Reset all filters | 499 |

I also tested the patient details window and the
horizontal and vertical scrollbars.

The patient details window displayed the available
healthcare information for the selected record.

These improvements made the Patient Explorer easier
to navigate and more useful for examining individual
healthcare records.

---

## Entry 15 - Healthcare Visualisation Testing

**Date:** Saturday, 5 December 2026

I manually tested the four analytical charts.

### Charts Tested

1. Patients by medical condition.
2. Admission type distribution.
3. Monthly admission trends.
4. Average billing by medical condition.

I also applied the Diabetes filter to examine whether
the charts responded to the selected category.

The charts updated according to the selected filters.

The reset function restored the complete dataset.

The graphical tests demonstrated the interactive
behaviour of the charts, although not every plotted
value was independently recalculated during testing.

---

## Entry 16 - Chart Navigation Debugging

**Date:** Saturday, 5 December 2026

During manual testing, I noticed unexpected behaviour
when using the original Matplotlib navigation toolbar.

The zoom functionality did not behave as intended.

A separate diagnostic test was used to investigate
the problem, and similar behaviour was observed.

The exact underlying cause was not established.

I decided to replace the original toolbar with
controlled navigation buttons.

### Revised Controls

- Zoom In.
- Zoom Out.
- Reset View.
- Save Chart.

This provided a more predictable approach to chart
navigation.

Further manual testing was required to verify the
revised functionality.

---

## Entry 17 - Regression Testing and Updated Security Scan

**Date:** Saturday, 5 December 2026

Following the dashboard improvements, the automated
testing suite was executed again.

### Automated Testing Results

- Tests executed: 93
- Tests passed: 93
- Execution time: 0.058 seconds
- Final result: OK

An updated Bandit security scan was also performed.

### Security Results

| Measurement | Result |
|---|---:|
| Lines of code scanned | 2290 |
| High severity findings | 0 |
| Medium severity findings | 0 |
| Low severity findings | 0 |
| Lines skipped | 0 |
| Files skipped | 0 |

The results showed that the tested functionality
continued to pass after the dashboard changes.

However, additional manual testing was still necessary
for graphical interactions.

---

## Entry 18 - Data Quality Monitoring Verification

**Date:** Saturday, 5 December 2026

I tested the Data Quality page to examine whether
unusual healthcare records were correctly identified.

### Data Quality Results

| Issue | Records Identified |
|---|---:|
| Negative billing | 1 |
| Invalid hospital stay | 0 |
| Zero-day hospital stay | 0 |
| Statistical billing outlier | 0 |

The application identified a negative billing amount
of GBP -502.51.

The flagged record could be opened through the
patient details window.

Rather than automatically removing the record,
the application retained it for further investigation.

This approach helps preserve the original information
and avoids making unsupported assumptions about
unusual healthcare values.

---

## Entry 19 - Initial Export and Dataset Protection Testing

**Date:** Saturday, 5 December 2026

I tested the CSV export functionality using selected
medical condition and admission type filters.

The exported files were opened to inspect their
structure and displayed records.

An initial attempt was also made to test the source
dataset overwrite protection.

Although the dataset hash comparison returned True,
the expected protection warning was not observed.

I therefore did not consider the overwrite protection
test fully verified at this stage.

A safer and more controlled test was planned using
a disposable copy of the application and dataset.

---

## Entry 20 - Project Documentation

**Date:** Sunday, 6 December 2026

I continued organising the project documentation.

The README was prepared to explain the application's
purpose, features, technical structure, installation
instructions and testing activities.

The development log was also maintained to record
the main stages of development.

Clear documentation is important because it helps
other users understand how to run, test and maintain
the application.

---

## Entry 21 - GitHub Repository Verification

**Date:** Sunday, 6 December 2026

I reviewed the GitHub repository to confirm that
the recent project changes were available.

The verified commit was:

    17d2e66

The repository included updated dashboard code,
the security report and project documentation.

GitHub provided a record of the project's development
and helped maintain version control.

### Repository

https://github.com/saimon338/CPS4003-Healthcare-Dashboard

---

## Entry 22 - Project Identification and Documentation Review

**Date:** Sunday, 6 December 2026

I reviewed the project identification information
included in the documentation.

### Project Information

- Student Name: Saimon Bhuiyan
- Student ID (RegNum): 2515865
- Module Code: CPS4003
- Assessment: Assessment 2
- Project Name: HealthScope

The documentation was prepared to reflect the
correct assessment and student information.

---

## Entry 23 - Final Automated Testing

**Date:** Sunday, 6 December 2026

I ran the complete automated testing suite again
to ensure that the recent improvements had not
affected existing functionality.

### Command Used

    python -m unittest discover -s tests -p "test_*.py" -v

### Results

- Total tests executed: 93
- Tests passed: 93
- Execution time: 0.124 seconds
- Final result: OK

All 93 automated tests passed successfully.

This provided further confidence in the statistical
calculations, data validation, CSV integration,
data quality monitoring and dashboard helper functions.

---

## Entry 24 - Security Analysis Verification

**Date:** Sunday, 6 December 2026

I reviewed the Bandit security report generated
on Saturday, 5 December 2026.

### Command Used

    Get-Content security_report.txt

### Results

- Total lines scanned: 2290
- High severity findings: 0
- Medium severity findings: 0
- Low severity findings: 0
- Lines skipped: 0
- Files skipped: 0

No security issues were identified by the static
analysis.

However, static analysis alone cannot guarantee
complete application security.

Additional manual testing was therefore important
for examining application behaviour.

---

## Entry 25 - Dataset Integrity Baseline

**Date:** Sunday, 6 December 2026

During dataset integrity verification, I discovered
that the previous backup file was no longer available.

I checked the original dataset and confirmed that
it still contained 499 records.

A new backup was created to establish a baseline
for subsequent integrity testing.

### Commands Used

    Copy-Item .\healthcare_dataset.csv .\healthcare_dataset.csv.bak

    (Get-FileHash .\healthcare_dataset.csv).Hash -eq (Get-FileHash .\healthcare_dataset.csv.bak).Hash

### Results

| Measurement | Result |
|---|---|
| Original dataset records | 499 |
| Original dataset size | 72447 bytes |
| Hash comparison | True |

The original dataset and newly created backup
were identical.

This established a reliable testing baseline rather
than proving that the dataset had never been
modified historically.

---

## Entry 26 - Chart Navigation Testing

**Date:** Sunday, 6 December 2026

I tested the revised chart navigation controls
through the Healthcare Analytics page.

### Results

| Test | Expected | Actual | Status |
|---|---|---|---|
| Zoom In | 156% | 156% | Passed |
| Zoom Out | 125% | 125% | Passed |
| Reset View | 100% | 100% | Passed |

The revised controls responded as expected.

I noticed that some chart content became cropped
at higher zoom levels.

However, the reset function restored the original
axis ranges.

This remains a usability limitation that could
be improved in future development.

---

## Entry 27 - PNG Chart Export Testing

**Date:** Sunday, 6 December 2026

I tested the chart export feature by saving the
medical condition distribution chart as a PNG image.

Initially, the expected file could not be located
in the project directory.

I repeated the export using an explicit file path
and successfully opened the exported image.

### Results

| Measurement | Result |
|---|---|
| Filename | test_chart.png |
| File format | PNG |
| Resolution | 1375 x 582 pixels |
| File size | 30.7 KB |
| Export confirmation | Successful |
| Independent image verification | Passed |

The exported image retained its title, axis labels
and all six medical condition categories.

This demonstrated that the chart could be used
independently of the application.

---

## Entry 28 - CSV Export Verification

**Date:** Sunday, 6 December 2026

I applied the Diabetes filter in the Patient
Explorer and exported the matching records.

Rather than relying entirely on the application's
success message, I checked the exported CSV
independently using PowerShell.

### Commands Used

    (Import-Csv .\test_export.csv).Count

    Import-Csv .\test_export.csv | Group-Object -Property "Medical Condition" | Select-Object Count, Name

### Results

| Measurement | Result |
|---|---|
| Expected records | 91 |
| Exported records | 91 |
| Medical condition | Diabetes |
| Unexpected medical conditions | None |
| Test status | Passed |

The exported file contained exactly 91 records,
all belonging to the selected medical condition.

This confirmed that the tested export correctly
respected the selected filter.

---

## Entry 29 - Application Closure Testing

**Date:** Sunday, 6 December 2026

I launched the application and tested its normal
closure behaviour.

After closing HealthScope, I checked the Python
process exit code using PowerShell.

### Command Used

    $LASTEXITCODE

### Result

    0

The application terminated successfully, with no
traceback visible in the terminal.

This provided evidence that the application could
complete a normal execution session successfully.

---

## Entry 30 - Dataset Overwrite Protection

**Date:** Sunday, 6 December 2026

I wanted to verify that users could not accidentally
overwrite the application's source healthcare dataset.

To avoid risking the original project files,
I created an isolated temporary copy of the
application and dataset.

I applied the Diabetes filter and attempted to
export the 91 matching records using the temporary
source dataset's filename.

The application displayed the following warning:

    The original healthcare dataset cannot be overwritten.
    Please select a different filename.

I then compared the SHA-256 hashes before and
after testing.

### Results

| Verification | Result |
|---|---|
| Dataset protection warning | Displayed |
| Temporary dataset integrity | True |
| Original dataset and backup comparison | True |
| Overwrite protection test | Passed |

The tested overwrite attempt was successfully
prevented, and the temporary dataset remained
unchanged.

This provided stronger evidence of the application's
defensive programming measures.

---

## Entry 31 - Final Testing Summary

**Date:** Sunday, 6 December 2026

All eight planned final testing evidence categories
were completed.

### Final Results

| Testing Category | Result |
|---|---|
| Dataset validation | 499 valid records |
| Rejected records | 0 |
| Validation success rate | 100% |
| Automated testing | 93 tests passed |
| Automated testing duration | 0.124 seconds |
| Security analysis | 2290 lines scanned |
| Security findings | 0 |
| Dataset integrity baseline | Verified |
| Chart navigation | Passed |
| PNG chart export | Passed |
| CSV export | Passed |
| Application closure | Passed |
| Dataset overwrite protection | Passed |

The final testing activities demonstrated the
importance of checking application behaviour
independently.

Checking exported files, comparing file hashes
and reviewing terminal results provided stronger
evidence than relying only on application messages.

---

## Entry 32 - Final Documentation Update

**Date:** Sunday, 6 December 2026

The README and development log were updated to
include the latest verified testing results,
application features, technical decisions and
known limitations.

The documentation provides instructions for
installing, running and testing HealthScope.

The remaining stage involves finalising the
assessment report, organising supporting evidence
and preparing the submission files.

---

## 3. Technical Decisions

### Modular Programming

The application was divided into separate modules
to improve readability, maintainability and testing.

The data loading, analytical calculations and
graphical interface were organised separately.

### Data Structures

A list of dictionaries was selected to represent
healthcare records.

This allowed individual values to be accessed using
meaningful column names.

### Graphical Interface

Tkinter was selected to provide a desktop-based
interface without requiring a web server.

### Data Visualisation

Matplotlib was used to present healthcare information
through bar charts, pie charts and line charts.

Different chart types were selected according to
the information being presented.

### Statistical Analysis

Python's statistics module was used for established
statistical calculations, including mean and median.

### Automated Testing

Python's unittest framework was selected to provide
repeatable tests for the application's functions.

### Security Analysis

Bandit was used to identify potential security
issues within the main Python modules.

### Version Control

Git and GitHub were used to maintain development
history and organise project changes.

---

## 4. Final Statistical Results

| Measurement | Result |
|---|---:|
| Total healthcare records | 499 |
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

---

## 5. Challenges and Solutions

| Challenge | Response |
|---|---|
| Invalid healthcare values | Introduced structured validation |
| Large patient table | Added horizontal and vertical scrollbars |
| Missing doctor information in the table | Added doctor details |
| Difficult record navigation | Added sequential numbering |
| Unexpected chart zoom behaviour | Introduced controlled navigation |
| Potential spreadsheet formula injection | Added text sanitisation |
| Risk of dataset overwriting | Introduced source path protection |
| Missing dataset backup | Established a new integrity baseline |
| Exported PNG initially not located | Repeated export using an explicit path |
| Need for reliable export evidence | Verified exported files independently |

---

## 6. Ethical and Professional Considerations

Healthcare information should be handled responsibly,
even when used for educational purposes.

The application retains unusual records for
investigation rather than automatically removing
or modifying them.

The original healthcare dataset was excluded from
the GitHub repository to avoid unnecessary disclosure.

HealthScope is intended for educational data analysis
and should not be used for clinical decision-making.

The results should not be generalised beyond the
supplied dataset.

Generative AI was used during project planning,
code development, debugging, testing guidance and
documentation preparation. Suggestions were reviewed
through practical execution, automated testing and
manual verification.

The required academic declaration should accurately
describe the tools used and the extent of their
contribution.

---

## 7. Known Limitations

Although the application provides the planned
healthcare analytical features, some limitations
remain.

- The application depends on local CSV storage.
- User authentication is not implemented.
- Database integration is not implemented.
- Higher chart zoom levels may crop visible content.
- Unrestricted chart panning is not available.
- Automated graphical testing remains limited.
- Not every analytical chart value was independently
  recalculated during manual testing.
- Performance may decrease with substantially
  larger datasets.
- Static security analysis cannot guarantee
  complete application security.

These limitations provide opportunities for
future development.

---

## 8. Future Improvements

Possible future improvements include:

- Database integration.
- User authentication.
- Improved accessibility.
- More flexible chart navigation.
- Additional healthcare visualisations.
- Automated graphical interface testing.
- Stronger data access controls.
- Improved performance for larger datasets.
- More comprehensive export verification.

---

## 9. Personal Development Reflection

Developing HealthScope provided practical experience
in applying programming principles to a realistic
data analysis problem.

One of the most important lessons was the value
of breaking a larger problem into smaller,
manageable components.

Separating the application into modules made it
easier to identify problems and test individual
functions.

The debugging process also demonstrated that
functionality should not be considered complete
simply because the code executes successfully.

For example, the original chart navigation required
further investigation and modification after
unexpected behaviour was observed.

The export testing activities demonstrated the
importance of independently checking generated files.

Similarly, the dataset protection test showed how
potentially risky functionality could be tested
safely using an isolated environment.

Throughout the project, I developed a better
understanding of data validation, exception handling,
statistical analysis, graphical interfaces,
automated testing and version control.

The project also highlighted the importance of
responsible data handling and clear documentation.

---

## 10. Conclusion

HealthScope developed from a basic healthcare
data analysis project into an interactive desktop
application with statistical calculations,
visualisations, filtering and data quality monitoring.

The final automated testing suite contained
93 successfully passing tests.

The latest Bandit security scan covered 2290 lines
of code and reported no identified security findings.

All eight planned final testing evidence categories
were completed on Sunday, 6 December 2026.

Although opportunities for improvement remain,
the application demonstrates the practical use
of programming principles covered throughout
the CPS4003 module.

---

**Student Name:** Saimon Bhuiyan

**Student ID (RegNum):** 2515865

**Module:** CPS4003 - Programming Principles and Techniques

**Project:** HealthScope - Healthcare Analytics Dashboard

**Last Updated:** Sunday, 6 December 2026

**GitHub Repository:**

https://github.com/saimon338/CPS4003-Healthcare-Dashboard
