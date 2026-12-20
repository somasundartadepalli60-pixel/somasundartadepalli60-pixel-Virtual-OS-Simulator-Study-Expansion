import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_page_validation_fifo_excessive_page(self):
        with self.assertRaises(ValueError):
            paging([10001], 2, 'fifo')

