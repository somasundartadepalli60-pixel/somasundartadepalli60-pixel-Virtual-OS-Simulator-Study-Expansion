import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_validation_priority_excessive_burst(self):
        with self.assertRaises(ValueError):
            schedule([{'burst': 101}], 'priority')

