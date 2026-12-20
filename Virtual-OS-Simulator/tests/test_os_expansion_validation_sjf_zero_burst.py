import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_validation_sjf_zero_burst(self):
        with self.assertRaises(ValueError):
            schedule([{'burst': 0}], 'sjf')

