import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_page_validation_optimal_empty_trace(self):
        with self.assertRaises(ValueError):
            paging([], 2, 'optimal')

