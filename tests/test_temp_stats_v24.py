import unittest
from modules.temp_stats_v24 import temp_range_ok


class TestTempStatsV24(unittest.TestCase):
    def test_behavior(self):
        assert temp_range_ok([3.0, 5.5, 7.2]) is True


if __name__ == "__main__":
    unittest.main()
