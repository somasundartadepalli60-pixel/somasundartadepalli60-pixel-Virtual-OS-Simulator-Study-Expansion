import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_paging_fit_fifo_10(self):
        r = paging([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 10, 'fifo')
        self.assertEqual(r['faults'], 10)
        self.assertEqual(r['hits'], 30)
        self.assertEqual(len(r['steps']), 40)
        self.assertTrue(all(len(s['frames']) <= 10 for s in r['steps']))

