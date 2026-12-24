import unittest

import pandas as pd

from energy_utils import calculate_summary, make_recommendations


class EnergyUtilsTests(unittest.TestCase):
    def setUp(self):
        self.data = pd.DataFrame(
            {
                "energy_consumed_kwh": [100.0, 80.0],
                "recoverable_energy_kwh": [20.0, 10.0],
                "recovered_energy_kwh": [10.0, 5.0],
            }
        )

    def test_calculate_summary(self):
        result = calculate_summary(self.data)
        self.assertEqual(result["consumed"], 180.0)
        self.assertEqual(result["recoverable"], 30.0)
        self.assertEqual(result["recovered"], 15.0)
        self.assertEqual(result["unrecovered"], 15.0)
        self.assertEqual(result["efficiency"], 50.0)

    def test_zero_recoverable_energy(self):
        data = self.data.copy()
        data["recoverable_energy_kwh"] = 0.0
        result = calculate_summary(data)
        self.assertEqual(result["efficiency"], 0.0)

    def test_recommendations_are_returned(self):
        recommendations = make_recommendations(self.data)
        self.assertTrue(recommendations)
        self.assertIn("50%", recommendations[0])


if __name__ == "__main__":
    unittest.main()
