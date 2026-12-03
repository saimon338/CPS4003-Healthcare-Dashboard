import csv
import unittest
from unittest.mock import patch, mock_open

from data_loader import (
    REQUIRED_COLUMNS,
    load_healthcare_data
)


class TestCSVIntegration(unittest.TestCase):

    def setUp(self):
        self.headers = ",".join(REQUIRED_COLUMNS)

        self.valid_row = [
            "Test Patient",
            "45",
            "Male",
            "A+",
            "Diabetes",
            "01/01/2025",
            "Test Doctor",
            "Test Hospital",
            "Test Insurance",
            "1500.50",
            "101",
            "Elective",
            "06/01/2025",
            "Test Medication",
            "Normal"
        ]

    def load_csv(self, content):
        """Load simulated CSV content through the actual loader."""

        with patch(
            "builtins.open",
            mock_open(read_data=content)
        ):
            with patch("builtins.print"):
                return load_healthcare_data("test.csv")

    def create_csv(self, rows):
        """Build CSV content from synthetic records."""

        lines = [self.headers]

        for row in rows:
            lines.append(",".join(row))

        return "\n".join(lines) + "\n"

    def test_valid_csv(self):
        content = self.create_csv([self.valid_row])

        records = self.load_csv(content)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["Age"], 45)
        self.assertEqual(
            records[0]["Billing Amount"], 1500.50
        )

    def test_multiple_valid_records(self):
        content = self.create_csv([
            self.valid_row,
            self.valid_row.copy()
        ])

        records = self.load_csv(content)

        self.assertEqual(len(records), 2)

    def test_mixed_valid_invalid_records(self):
        invalid_row = self.valid_row.copy()
        invalid_row[1] = "-10"

        content = self.create_csv([
            self.valid_row,
            invalid_row,
            self.valid_row.copy()
        ])

        records = self.load_csv(content)

        self.assertEqual(len(records), 2)

    def test_all_records_invalid(self):
        invalid_row = self.valid_row.copy()
        invalid_row[1] = "Unknown"

        content = self.create_csv([invalid_row])

        records = self.load_csv(content)

        self.assertEqual(records, [])

    def test_missing_column(self):
        content = "Name,Age\nTest Patient,45\n"

        with self.assertRaises(ValueError):
            self.load_csv(content)

    def test_empty_csv(self):
        with self.assertRaises(ValueError):
            self.load_csv("")

    def test_header_only_csv(self):
        content = self.headers + "\n"

        records = self.load_csv(content)

        self.assertEqual(records, [])

    def test_additional_field(self):
        invalid_row = self.valid_row.copy()
        invalid_row.append("Unexpected value")

        content = self.create_csv([invalid_row])

        records = self.load_csv(content)

        self.assertEqual(records, [])

    def test_missing_field(self):
        invalid_row = self.valid_row[:-1]

        content = self.create_csv([invalid_row])

        records = self.load_csv(content)

        self.assertEqual(records, [])

    def test_empty_required_value(self):
        invalid_row = self.valid_row.copy()
        invalid_row[0] = ""

        content = self.create_csv([invalid_row])

        records = self.load_csv(content)

        self.assertEqual(records, [])

    def test_malformed_csv(self):
        content = (
            self.headers
            + '\n"Unclosed quotation mark\n'
        )

        with self.assertRaises(ValueError):
            self.load_csv(content)

    def test_negative_billing_preserved(self):
        row = self.valid_row.copy()
        row[9] = "-502.51"

        content = self.create_csv([row])

        records = self.load_csv(content)

        self.assertEqual(len(records), 1)
        self.assertAlmostEqual(
            records[0]["Billing Amount"],
            -502.51
        )

    def test_invalid_date_rejected(self):
        row = self.valid_row.copy()
        row[5] = "31/02/2025"

        content = self.create_csv([row])

        records = self.load_csv(content)

        self.assertEqual(records, [])

    def test_quoted_csv_value(self):
        row = self.valid_row.copy()
        row[0] = '"Patient, Test"'

        content = self.create_csv([row])

        records = self.load_csv(content)

        self.assertEqual(len(records), 1)
        self.assertEqual(
            records[0]["Name"],
            "Patient, Test"
        )

    def test_csv_reading_error(self):
        with patch(
            "builtins.open",
            side_effect=csv.Error("Invalid CSV")
        ):
            with self.assertRaises(ValueError):
                load_healthcare_data("test.csv")


if __name__ == "__main__":
    unittest.main()
