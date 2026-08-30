import unittest
from modules.moisture_ok_v8 import moisture_grade


class TestMoistureOkV8(unittest.TestCase):
    def test_behavior(self):
        assert moisture_grade(11.5) == 'export'


if __name__ == "__main__":
    unittest.main()
