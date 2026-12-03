
import unittest


def calculate_quality_issues(records):
    """Identify negative bills, invalid stays and zero-day stays."""

    counts = {
        "Negative billing": 0,
        "Invalid stay": 0,
        "Zero-day stay": 0,
        "Billing outlier": 0
    }

    bills = sorted(
        record["Billing Amount"]
        for record in records
        if record["Billing Amount"] >= 0
    )

    def percentile(values, fraction):
        if not values:
            return None

        position = (len(values) - 1) * fraction
        lower = int(position)
        upper = min(lower + 1, len(values) - 1)

        return (
            values[lower]
            + (values[upper] - values[lower])
            * (position - lower)
        )

    q1 = percentile(bills, 0.25)
    q3 = percentile(bills, 0.75)

    lower_limit = None
    upper_limit = None

    if q1 is not None:
        iqr = q3 - q1
        lower_limit = q1 - 1.5 * iqr
        upper_limit = q3 + 1.5 * iqr

    for record in records:
        bill = record["Billing Amount"]

        if bill < 0:
            counts["Negative billing"] += 1

        elif (
            lower_limit is not None
            and (
                bill < lower_limit
                or bill > upper_limit
            )
        ):
            counts["Billing outlier"] += 1

        stay = (
            record["Discharge Date"]
            - record["Date of Admission"]
        ).days

        if stay < 0:
            counts["Invalid stay"] += 1

        elif stay == 0:
            counts["Zero-day stay"] += 1

    return counts


class TestDataQuality(unittest.TestCase):

    def make_record(self, bill, admission, discharge):
        from datetime import datetime

        return {
            "Billing Amount": bill,
            "Date of Admission": datetime.strptime(
                admission, "%d/%m/%Y"
            ).date(),
            "Discharge Date": datetime.strptime(
                discharge, "%d/%m/%Y"
            ).date()
        }

    def test_empty_dataset(self):
        result = calculate_quality_issues([])
        self.assertEqual(
            result["Negative billing"], 0
        )

    def test_negative_billing(self):
        records = [
            self.make_record(
                -100, "01/01/2024", "05/01/2024"
            )
        ]
        result = calculate_quality_issues(records)
        self.assertEqual(
            result["Negative billing"], 1
        )

    def test_valid_billing(self):
        records = [
            self.make_record(
                500, "01/01/2024", "05/01/2024"
            )
        ]
        result = calculate_quality_issues(records)
        self.assertEqual(
            result["Negative billing"], 0
        )

    def test_invalid_stay(self):
        records = [
            self.make_record(
                500, "10/01/2024", "05/01/2024"
            )
        ]
        result = calculate_quality_issues(records)
        self.assertEqual(
            result["Invalid stay"], 1
        )

    def test_zero_day_stay(self):
        records = [
            self.make_record(
                500, "05/01/2024", "05/01/2024"
            )
        ]
        result = calculate_quality_issues(records)
        self.assertEqual(
            result["Zero-day stay"], 1
        )

    def test_valid_stay(self):
        records = [
            self.make_record(
                500, "01/01/2024", "10/01/2024"
            )
        ]
        result = calculate_quality_issues(records)
        self.assertEqual(
            result["Invalid stay"], 0
        )
        self.assertEqual(
            result["Zero-day stay"], 0
        )

    def test_billing_outlier(self):
        bills = [100, 110, 120, 130, 140, 1000]

        records = [
            self.make_record(
                bill, "01/01/2024", "05/01/2024"
            )
            for bill in bills
        ]

        result = calculate_quality_issues(records)

        self.assertEqual(
            result["Billing outlier"], 1
        )

    def test_multiple_issues(self):
        records = [
            self.make_record(
                -50, "10/01/2024", "05/01/2024"
            ),
            self.make_record(
                200, "05/01/2024", "05/01/2024"
            )
        ]

        result = calculate_quality_issues(records)

        self.assertEqual(
            result["Negative billing"], 1
        )
        self.assertEqual(
            result["Invalid stay"], 1
        )
        self.assertEqual(
            result["Zero-day stay"], 1
        )


if __name__ == "__main__":
    unittest.main()
