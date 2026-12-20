import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_page_validation_optimal_zero_capacity(self):
        with self.assertRaises(ValueError):
            paging([1], 0, 'optimal')

