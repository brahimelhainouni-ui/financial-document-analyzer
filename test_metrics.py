import unittest
from io import StringIO

import pandas as pd

from metrics import load_financial_data


def sample(rows):
    return load_financial_data(StringIO("Year,Revenue,Net_Income,Debt\n" + rows))


class MetricsTests(unittest.TestCase):
    def test_included_demo(self):
        latest = load_financial_data().iloc[-1]
        self.assertEqual(latest.Year, 2025)
        self.assertAlmostEqual(latest.Profit_Margin, 240000 / 1700000 * 100)

    def test_known_margin(self):
        self.assertAlmostEqual(sample("2025,1000,150,20").iloc[0].Profit_Margin, 15)

    def test_zero_denominators(self):
        data = sample("2024,0,10,0\n2025,100,10,30")
        self.assertTrue(pd.isna(data.iloc[0].Profit_Margin))
        self.assertTrue(pd.isna(data.iloc[1].Revenue_Growth))
        self.assertTrue(pd.isna(data.iloc[1].Debt_Growth))

    def test_sort_before_growth(self):
        data = sample("2025,120,10,90\n2024,100,10,100")
        self.assertAlmostEqual(data.iloc[-1].Revenue_Growth, 20)
        self.assertAlmostEqual(data.iloc[-1].Debt_Growth, -10)

    def test_missing_column(self):
        with self.assertRaisesRegex(ValueError, "Missing column: Debt"):
            load_financial_data(StringIO("Year,Revenue,Net_Income\n2025,10,1"))

    def test_no_valid_rows(self):
        with self.assertRaisesRegex(ValueError, "no valid data"):
            sample("2025,invalid,10,20")
