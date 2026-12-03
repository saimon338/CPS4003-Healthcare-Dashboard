
import csv
import math
from datetime import datetime


# ==========================================
# DATASET CONFIGURATION
# ==========================================

REQUIRED_COLUMNS = (
    "Name",
    "Age",
    "Gender",
    "Blood Type",
    "Medical Condition",
    "Date of Admission",
    "Doctor",
    "Hospital",
    "Insurance Provider",
    "Billing Amount",
    "Room Number",
    "Admission Type",
    "Discharge Date",
    "Medication",
    "Test Results"
)

DATE_FORMAT = "%d/%m/%Y"
FILE_ENCODING = "cp1252"


# ==========================================
# CSV HEADER VALIDATION
# ==========================================

def validate_headers(headers):
    """Check that the CSV contains the required columns."""

    if not headers:
        raise ValueError(
            "The CSV file is empty or has no column headings."
        )

    if len(headers) != len(set(headers)):
        raise ValueError(
            "The CSV contains duplicate column headings."
        )

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in headers
    ]

    if missing_columns:
        raise ValueError(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )

    unexpected_columns = [
        column
        for column in headers
        if column not in REQUIRED_COLUMNS
    ]

    if unexpected_columns:
        raise ValueError(
            "Unexpected columns: "
            + ", ".join(unexpected_columns)
        )


# ==========================================
# REQUIRED FIELD VALIDATION
# ==========================================

def validate_required_fields(row):
    """Check for missing, empty or additional field values."""

    if None in row:
        raise ValueError(
            "The record contains additional field values."
        )

    for column in REQUIRED_COLUMNS:
        value = row.get(column)

        if value is None:
            raise ValueError(
                f"Missing value in '{column}'."
            )

        if not str(value).strip():
            raise ValueError(
                f"Empty value in '{column}'."
            )


# ==========================================
# AGE VALIDATION
# ==========================================

def parse_age(value):
    """Convert and validate a patient's age."""

    try:
        age = int(value)

    except (ValueError, TypeError) as error:
        raise ValueError(
            "Age must be a whole number."
        ) from error

    if not 0 <= age <= 120:
        raise ValueError(
            "Age must be between 0 and 120."
        )

    return age


# ==========================================
# ROOM NUMBER VALIDATION
# ==========================================

def parse_room_number(value):
    """Convert and validate a hospital room number."""

    try:
        room_number = int(value)

    except (ValueError, TypeError) as error:
        raise ValueError(
            "Room number must be a whole number."
        ) from error

    if room_number <= 0:
        raise ValueError(
            "Room number must be greater than zero."
        )

    return room_number


# ==========================================
# BILLING VALIDATION
# ==========================================

def parse_billing(value):
    """Convert billing text into a finite numerical value."""

    cleaned_value = (
        str(value)
        .replace("£", "")
        .replace(",", "")
        .strip()
    )

    try:
        billing = float(cleaned_value)

    except (ValueError, TypeError) as error:
        raise ValueError(
            "Billing amount must be numerical."
        ) from error

    if not math.isfinite(billing):
        raise ValueError(
            "Billing amount must be a finite number."
        )

    # Negative billing is deliberately retained.
    # It is investigated by the Data Quality module.

    return billing


# ==========================================
# DATE VALIDATION
# ==========================================

def parse_date(value, field_name):
    """Convert a date using the expected dataset format."""

    try:
        return datetime.strptime(
            value.strip(),
            DATE_FORMAT
        ).date()

    except (ValueError, TypeError, AttributeError) as error:
        raise ValueError(
            f"Invalid date in '{field_name}'. "
            "Expected format: DD/MM/YYYY."
        ) from error


# ==========================================
# INDIVIDUAL RECORD VALIDATION
# ==========================================

def validate_record(row):
    """Validate and convert one healthcare record."""

    validate_required_fields(row)

    # Create a new dictionary to preserve the original row.

    record = {
        column: row[column].strip()
        for column in REQUIRED_COLUMNS
    }

    record["Age"] = parse_age(
        record["Age"]
    )

    record["Room Number"] = parse_room_number(
        record["Room Number"]
    )

    record["Billing Amount"] = parse_billing(
        record["Billing Amount"]
    )

    record["Date of Admission"] = parse_date(
        record["Date of Admission"],
        "Date of Admission"
    )

    record["Discharge Date"] = parse_date(
        record["Discharge Date"],
        "Discharge Date"
    )

    # Negative and zero-day stays are retained.
    # The Data Quality module identifies these issues.

    return record


# ==========================================
# MAIN CSV DATA LOADER
# ==========================================

def load_healthcare_data(filename):
    """
    Load and validate healthcare records from a CSV file.

    Valid records are returned as a list of dictionaries.
    Invalid records are skipped and reported.

    File-level errors are raised so the calling application
    can display an appropriate error message.
    """

    records = []

    total_rows = 0
    rejected_rows = 0

    try:
        with open(
            filename,
            "r",
            encoding=FILE_ENCODING,
            newline=""
        ) as file:

            reader = csv.DictReader(
                file,
                strict=True
            )

            validate_headers(reader.fieldnames)

            for row in reader:
                total_rows += 1
                row_number = reader.line_num

                try:
                    record = validate_record(row)
                    records.append(record)

                except ValueError as error:
                    rejected_rows += 1

                    print(
                        f"Invalid data at CSV row "
                        f"{row_number}: {error}"
                    )

    except FileNotFoundError as error:
        raise FileNotFoundError(
            "The healthcare dataset could not be found."
        ) from error

    except UnicodeError as error:
        raise ValueError(
            "The dataset contains unsupported characters "
            "or uses an incorrect file encoding."
        ) from error

    except csv.Error as error:
        raise ValueError(
            f"The CSV file is malformed: {error}"
        ) from error

    except OSError as error:
        raise OSError(
            f"Unable to access the healthcare dataset: {error}"
        ) from error

    # ======================================
    # VALIDATION SUMMARY
    # ======================================

    print("\n" + "=" * 45)
    print("HEALTHCARE DATA VALIDATION SUMMARY")
    print("=" * 45)

    print(f"Total records processed: {total_rows}")
    print(f"Valid records loaded:    {len(records)}")
    print(f"Rejected records:        {rejected_rows}")

    if total_rows > 0:
        success_rate = (
            len(records) / total_rows
        ) * 100

        print(
            f"Validation success rate: "
            f"{success_rate:.2f}%"
        )

    else:
        print("Validation success rate: N/A")

    print("=" * 45)

    return records


# ==========================================
# STANDALONE DATA LOADER TEST
# ==========================================

def main():
    print("HealthScope | Healthcare Data Loader")

    try:
        data = load_healthcare_data(
            "healthcare_dataset.csv"
        )

    except (OSError, ValueError) as error:
        print(f"Dataset error: {error}")
        return

    if not data:
        print("No valid healthcare records were loaded.")
        return

    print("\nDataset loaded successfully.")
    print(f"Total valid records: {len(data)}")


if __name__ == "__main__":
    main()
