import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_validation_priority_zero_burst(self):
        with self.assertRaises(ValueError):
            schedule([{'burst': 0}], 'priority')

