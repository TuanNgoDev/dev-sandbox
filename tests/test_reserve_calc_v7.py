import unittest
from modules.reserve_calc_v7 import min_reserve_xlm


class TestReserveCalcV7(unittest.TestCase):
    def test_behavior(self):
        assert min_reserve_xlm(2) == 2.0


if __name__ == "__main__":
    unittest.main()
