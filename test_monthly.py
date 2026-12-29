import subprocess
import sys
import unittest
from pathlib import Path


class MonthlyCompoundingTest(unittest.TestCase):
    def test_monthly_compounding_with_annual_contributions(self):
        output = subprocess.check_output(
            [sys.executable, str(Path(__file__).with_name("InvestSense.py"))],
            input="1000\n12\n100\n2\n4\n",
            universal_newlines=True,
        )
        self.assertIn("4. Monthly", output)
        self.assertIn("Compounding Frequency: Monthly (12x per year)", output)
        # At 1% per month, the two $100 contributions grow for 24 and 12 months.
        self.assertIn("Contribution-less total: $1,269\n", output)
        self.assertIn("Total with Contribution(compounded): $1,509\n", output)
