import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_validation_fcfs_negative_priority(self):
        with self.assertRaises(ValueError):
            schedule([{'burst': 2, 'priority': -1}], 'fcfs')

