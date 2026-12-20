import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_banker_safe_6(self):
        r = banker([1], [[1], [1], [1], [1], [1], [1]], [[2], [2], [2], [2], [2], [2]])
        self.assertTrue(r['safe'])
        self.assertEqual(r['sequence'], [0, 1, 2, 3, 4, 5])
        self.assertEqual(r['unfinished'], [])
        self.assertEqual(r['available_after'], [7])

