import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_banker_safe_1(self):
        r = banker([1], [[1]], [[2]])
        self.assertTrue(r['safe'])
        self.assertEqual(r['sequence'], [0])
        self.assertEqual(r['unfinished'], [])
        self.assertEqual(r['available_after'], [2])

