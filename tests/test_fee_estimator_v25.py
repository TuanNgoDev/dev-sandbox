import unittest
from modules.fee_estimator_v25 import estimate_base_fee


class TestFeeEstimatorV25(unittest.TestCase):
    def test_behavior(self):
        assert estimate_base_fee(3, 1.5) == 450


if __name__ == "__main__":
    unittest.main()
