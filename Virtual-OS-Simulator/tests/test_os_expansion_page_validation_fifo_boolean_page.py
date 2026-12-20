import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_page_validation_fifo_boolean_page(self):
        with self.assertRaises(ValueError):
            paging([True], 2, 'fifo')

