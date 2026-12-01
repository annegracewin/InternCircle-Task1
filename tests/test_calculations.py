import unittest
from decimal import Decimal
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import DISTANCE_TO_METRES

class ConversionTests(unittest.TestCase):
    def test_kilometre_to_metre(self):
        self.assertEqual(Decimal("2") * DISTANCE_TO_METRES["km"], Decimal("2000"))
    def test_mile_to_kilometre(self):
        km = DISTANCE_TO_METRES["mi"] / DISTANCE_TO_METRES["km"]
        self.assertEqual(km, Decimal("1.609344"))

if __name__ == "__main__":
    unittest.main()
