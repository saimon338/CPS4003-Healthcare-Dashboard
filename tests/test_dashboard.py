"""Automated tests for dashboard export security."""

import os
import unittest
from unittest.mock import patch

from dashboard import HealthcareDashboard, DATASET_PATH


class TestDashboardExportSecurity(unittest.TestCase):
    """Verify CSV security and original dataset protection."""

    def test_normal_text(self):
        self.assertEqual(
            HealthcareDashboard.safe_csv_value("Diabetes"),
            "Diabetes"
        )

    def test_empty_text(self):
        self.assertEqual(
            HealthcareDashboard.safe_csv_value(""),
            ""
        )

    def test_positive_integer(self):
        self.assertEqual(
            HealthcareDashboard.safe_csv_value(25),
            25
        )

    def test_negative_number(self):
        self.assertEqual(
            HealthcareDashboard.safe_csv_value(-502.51),
            -502.51
        )

    def test_equals_formula(self):
        self.assertEqual(
            HealthcareDashboard.safe_csv_value("=SUM(A1:A5)"),
            "'=SUM(A1:A5)"
        )

    def test_plus_formula(self):
        self.assertEqual(
            HealthcareDashboard.safe_csv_value("+1+2"),
            "'+1+2"
        )

    def test_minus_formula(self):
        self.assertEqual(
            HealthcareDashboard.safe_csv_value("-1+2"),
            "'-1+2"
        )

    def test_at_formula(self):
        self.assertEqual(
            HealthcareDashboard.safe_csv_value("@SUM(A1:A5)"),
            "'@SUM(A1:A5)"
        )

    def test_whitespace_formula(self):
        self.assertEqual(
            HealthcareDashboard.safe_csv_value("  =1+2"),
            "'  =1+2"
        )

    def test_tab_prefix(self):
        self.assertEqual(
            HealthcareDashboard.safe_csv_value("\tExample"),
            "'\tExample"
        )

    def test_newline_prefix(self):
        self.assertEqual(
            HealthcareDashboard.safe_csv_value("\nExample"),
            "'\nExample"
        )

    def test_original_dataset_protected(self):
        self.assertTrue(
            HealthcareDashboard.is_protected_dataset(
                DATASET_PATH
            )
        )

    def test_equivalent_dataset_path(self):
        equivalent_path = os.path.join(
            os.path.dirname(DATASET_PATH),
            ".",
            os.path.basename(DATASET_PATH)
        )

        self.assertTrue(
            HealthcareDashboard.is_protected_dataset(
                equivalent_path
            )
        )

    def test_different_export_path(self):
        export_path = os.path.join(
            os.path.dirname(DATASET_PATH),
            "test_export.csv"
        )

        with patch("dashboard.os") as mocked_os:
            mocked_os.path.realpath.side_effect = (
                os.path.realpath
            )

            mocked_os.path.normcase.side_effect = (
                os.path.normcase
            )

            mocked_os.path.exists.return_value = False

            self.assertFalse(
                HealthcareDashboard.is_protected_dataset(
                    export_path
                )
            )

    def test_dataset_file_alias_protected(self):
        alias_path = os.path.join(
            os.path.dirname(DATASET_PATH),
            "dataset_alias.csv"
        )

        with patch("dashboard.os") as mocked_os:
            mocked_os.path.realpath.side_effect = (
                os.path.realpath
            )

            mocked_os.path.normcase.side_effect = (
                os.path.normcase
            )

            mocked_os.path.exists.return_value = True
            mocked_os.path.samefile.return_value = True

            self.assertTrue(
                HealthcareDashboard.is_protected_dataset(
                    alias_path
                )
            )


if __name__ == "__main__":
    unittest.main()