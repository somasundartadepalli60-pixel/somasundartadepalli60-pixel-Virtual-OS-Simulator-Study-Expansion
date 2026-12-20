import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_validation_priority_excessive_arrival(self):
        with self.assertRaises(ValueError):
            schedule([{'arrival': 201, 'burst': 2}], 'priority')

