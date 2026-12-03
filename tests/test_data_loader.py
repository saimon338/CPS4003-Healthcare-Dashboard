import unittest
from datetime import date

from data_loader import (
    REQUIRED_COLUMNS,
    validate_headers,
    validate_required_fields,
    parse_age,
    parse_room_number,
    parse_billing,
    parse_date,
    validate_record,
    load_healthcare_data
)


class TestHealthcareDataLoader(unittest.TestCase):

    def setUp(self):
        """Create a synthetic healthcare record for testing."""

        self.valid_record = {
            "Name": "Test Patient",
            "Age": "45",
            "Gender": "Male",
            "Blood Type": "A+",
            "Medical Condition": "Diabetes",
            "Date of Admission": "01/01/2025",
            "Doctor": "Test Doctor",
            "Hospital": "Test Hospital",
            "Insurance Provider": "Test Insurance",
            "Billing Amount": "£1,500.50",
            "Room Number": "101",
            "Admission Type": "Elective",
            "Discharge Date": "06/01/2025",
            "Medication": "Test Medication",
            "Test Results": "Normal"
        }

    # ==========================================
    # HEADER VALIDATION TESTS
    # ==========================================

    def test_valid_headers(self):
        validate_headers(list(REQUIRED_COLUMNS))

    def test_missing_header(self):
        headers = list(REQUIRED_COLUMNS)
        headers.remove("Age")

        with self.assertRaises(ValueError):
            validate_headers(headers)

    def test_duplicate_header(self):
        headers = list(REQUIRED_COLUMNS)
        headers.append("Age")

        with self.assertRaises(ValueError):
            validate_headers(headers)

    def test_empty_headers(self):
        with self.assertRaises(ValueError):
            validate_headers([])

    def test_unexpected_header(self):
        headers = list(REQUIRED_COLUMNS)
        headers.append("Unknown Column")

        with self.assertRaises(ValueError):
            validate_headers(headers)

    # ==========================================
    # REQUIRED FIELD VALIDATION TESTS
    # ==========================================

    def test_valid_required_fields(self):
        validate_required_fields(self.valid_record)

    def test_missing_field(self):
        record = self.valid_record.copy()
        del record["Name"]

        with self.assertRaises(ValueError):
            validate_required_fields(record)

    def test_empty_field(self):
        record = self.valid_record.copy()
        record["Name"] = ""

        with self.assertRaises(ValueError):
            validate_required_fields(record)

    def test_whitespace_field(self):
        record = self.valid_record.copy()
        record["Name"] = "   "

        with self.assertRaises(ValueError):
            validate_required_fields(record)

    def test_additional_field_values(self):
        record = self.valid_record.copy()
        record[None] = ["Unexpected value"]

        with self.assertRaises(ValueError):
            validate_required_fields(record)

    # ==========================================
    # AGE VALIDATION TESTS
    # ==========================================

    def test_valid_age(self):
        self.assertEqual(parse_age("45"), 45)

    def test_negative_age(self):
        with self.assertRaises(ValueError):
            parse_age("-5")

    def test_excessive_age(self):
        with self.assertRaises(ValueError):
            parse_age("150")

    def test_non_numeric_age(self):
        with self.assertRaises(ValueError):
            parse_age("Unknown")

    def test_decimal_age(self):
        with self.assertRaises(ValueError):
            parse_age("45.5")

    def test_age_boundaries(self):
        self.assertEqual(parse_age("0"), 0)
        self.assertEqual(parse_age("120"), 120)

    # ==========================================
    # ROOM NUMBER VALIDATION TESTS
    # ==========================================

    def test_valid_room_number(self):
        self.assertEqual(
            parse_room_number("101"), 101
        )

    def test_zero_room_number(self):
        with self.assertRaises(ValueError):
            parse_room_number("0")

    def test_negative_room_number(self):
        with self.assertRaises(ValueError):
            parse_room_number("-10")

    def test_invalid_room_number(self):
        with self.assertRaises(ValueError):
            parse_room_number("ABC")

    # ==========================================
    # BILLING VALIDATION TESTS
    # ==========================================

    def test_valid_billing(self):
        self.assertAlmostEqual(
            parse_billing("£1,500.50"),
            1500.50
        )

    def test_negative_billing_retained(self):
        self.assertAlmostEqual(
            parse_billing("-£502.51"),
            -502.51
        )

    def test_zero_billing(self):
        self.assertEqual(
            parse_billing("£0.00"), 0.0
        )

    def test_invalid_billing(self):
        with self.assertRaises(ValueError):
            parse_billing("Unknown")

    def test_infinite_billing(self):
        with self.assertRaises(ValueError):
            parse_billing("inf")

    def test_nan_billing(self):
        with self.assertRaises(ValueError):
            parse_billing("nan")

    # ==========================================
    # DATE VALIDATION TESTS
    # ==========================================

    def test_valid_date(self):
        result = parse_date(
            "01/01/2025",
            "Date of Admission"
        )

        self.assertEqual(
            result,
            date(2025, 1, 1)
        )

    def test_invalid_date_format(self):
        with self.assertRaises(ValueError):
            parse_date(
                "2025-01-01",
                "Date of Admission"
            )

    def test_impossible_date(self):
        with self.assertRaises(ValueError):
            parse_date(
                "31/02/2025",
                "Date of Admission"
            )

    def test_valid_leap_year_date(self):
        result = parse_date(
            "29/02/2024",
            "Date of Admission"
        )

        self.assertEqual(
            result,
            date(2024, 2, 29)
        )

    def test_invalid_leap_year_date(self):
        with self.assertRaises(ValueError):
            parse_date(
                "29/02/2025",
                "Date of Admission"
            )

    # ==========================================
    # COMPLETE RECORD VALIDATION TESTS
    # ==========================================

    def test_complete_valid_record(self):
        record = validate_record(
            self.valid_record
        )

        self.assertEqual(record["Age"], 45)

        self.assertEqual(
            record["Room Number"], 101
        )

        self.assertAlmostEqual(
            record["Billing Amount"], 1500.50
        )

        self.assertEqual(
            record["Date of Admission"],
            date(2025, 1, 1)
        )

        self.assertEqual(
            record["Discharge Date"],
            date(2025, 1, 6)
        )

    def test_original_record_preserved(self):
        original = self.valid_record.copy()

        validate_record(self.valid_record)

        self.assertEqual(
            self.valid_record,
            original
        )

    def test_invalid_record_rejected(self):
        record = self.valid_record.copy()
        record["Age"] = "-20"

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_negative_stay_retained(self):
        record = self.valid_record.copy()

        record["Discharge Date"] = "31/12/2024"

        validated = validate_record(record)

        self.assertLess(
            validated["Discharge Date"],
            validated["Date of Admission"]
        )

    def test_zero_day_stay_retained(self):
        record = self.valid_record.copy()

        record["Discharge Date"] = (
            record["Date of Admission"]
        )

        validated = validate_record(record)

        self.assertEqual(
            validated["Discharge Date"],
            validated["Date of Admission"]
        )

    # ==========================================
    # FILE ERROR HANDLING TEST
    # ==========================================

    def test_missing_csv_file(self):
        with self.assertRaises(FileNotFoundError):
            load_healthcare_data(
                "nonexistent_test_dataset_12345.csv"
            )


if __name__ == "__main__":
    unittest.main()