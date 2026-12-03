
import unittest
from datetime import date

from analysis import (
    get_record_count,
    get_age_statistics,
    get_frequency,
    get_billing_statistics,
    search_patients,
    calculate_length_of_stay,
    compare_length_of_stay,
    compare_billing,
    calculate_billing_per_day,
    get_monthly_admissions,
    get_data_quality_warnings
)


class TestHealthcareAnalysis(unittest.TestCase):

    def setUp(self):
        self.records = [
            {
                "Name": "Alice Smith",
                "Age": 20,
                "Medical Condition": "Asthma",
                "Admission Type": "Urgent",
                "Test Results": "Normal",
                "Billing Amount": 1000.0,
                "Date of Admission": date(2024, 1, 1),
                "Discharge Date": date(2024, 1, 6)
            },
            {
                "Name": "Bob Jones",
                "Age": 40,
                "Medical Condition": "Diabetes",
                "Admission Type": "Emergency",
                "Test Results": "Abnormal",
                "Billing Amount": 3000.0,
                "Date of Admission": date(2024, 1, 10),
                "Discharge Date": date(2024, 1, 20)
            }
        ]

    def test_record_count(self):
        self.assertEqual(
            get_record_count(self.records), 2
        )

    def test_empty_record_count(self):
        self.assertEqual(get_record_count([]), 0)

    def test_age_statistics(self):
        result = get_age_statistics(self.records)

        self.assertEqual(result["minimum"], 20)
        self.assertEqual(result["maximum"], 40)
        self.assertEqual(result["average"], 30)
        self.assertEqual(result["median"], 30)

    def test_empty_age_statistics(self):
        self.assertIsNone(get_age_statistics([]))

    def test_condition_frequency(self):
        result = get_frequency(
            self.records, "Medical Condition"
        )

        self.assertEqual(result["Asthma"], 1)
        self.assertEqual(result["Diabetes"], 1)

    def test_billing_statistics(self):
        result = get_billing_statistics(self.records)

        self.assertEqual(result["total"], 4000)
        self.assertEqual(result["average"], 2000)
        self.assertEqual(result["median"], 2000)

    def test_patient_search_case_insensitive(self):
        result = search_patients(
            self.records, "ALICE"
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(
            result[0]["Name"], "Alice Smith"
        )

    def test_patient_search_no_match(self):
        result = search_patients(
            self.records, "Charlie"
        )

        self.assertEqual(result, [])

    def test_empty_patient_search(self):
        result = search_patients(
            self.records, "   "
        )

        self.assertEqual(result, [])

    def test_length_of_stay(self):
        result = calculate_length_of_stay(
            self.records[0]
        )

        self.assertEqual(result, 5)

    def test_invalid_length_of_stay(self):
        record = self.records[0].copy()
        record["Discharge Date"] = date(2023, 12, 31)

        self.assertIsNone(
            calculate_length_of_stay(record)
        )

    def test_average_stay_by_condition(self):
        result = compare_length_of_stay(
            self.records, "Medical Condition"
        )

        self.assertEqual(
            result["Asthma"]["average_days"], 5
        )
        self.assertEqual(
            result["Diabetes"]["average_days"], 10
        )

    def test_billing_by_condition(self):
        result = compare_billing(
            self.records, "Medical Condition"
        )

        self.assertEqual(
            result["Asthma"]["total"], 1000
        )
        self.assertEqual(
            result["Diabetes"]["total"], 3000
        )

    def test_billing_per_day(self):
        result = calculate_billing_per_day(
            self.records[0]
        )

        self.assertEqual(result, 200)

    def test_zero_day_billing_per_day(self):
        record = self.records[0].copy()
        record["Discharge Date"] = date(2024, 1, 1)

        self.assertIsNone(
            calculate_billing_per_day(record)
        )

    def test_monthly_admissions(self):
        result = get_monthly_admissions(self.records)

        self.assertEqual(result["2024-01"], 2)

    def test_negative_billing_warning(self):
        record = self.records[0].copy()
        record["Billing Amount"] = -100.0

        result = get_data_quality_warnings([record])

        self.assertEqual(
            result["negative_billing"], 1
        )

    def test_invalid_stay_warning(self):
        record = self.records[0].copy()
        record["Discharge Date"] = date(2023, 12, 31)

        result = get_data_quality_warnings([record])

        self.assertEqual(
            result["invalid_stay"], 1
        )


if __name__ == "__main__":
    unittest.main()
