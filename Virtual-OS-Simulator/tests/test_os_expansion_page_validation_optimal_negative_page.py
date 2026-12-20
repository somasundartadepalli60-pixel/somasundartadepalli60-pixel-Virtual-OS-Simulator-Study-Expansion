import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_page_validation_optimal_negative_page(self):
        with self.assertRaises(ValueError):
            paging([-1], 2, 'optimal')

