import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_page_validation_fifo_excessive_capacity(self):
        with self.assertRaises(ValueError):
            paging([1], 31, 'fifo')

