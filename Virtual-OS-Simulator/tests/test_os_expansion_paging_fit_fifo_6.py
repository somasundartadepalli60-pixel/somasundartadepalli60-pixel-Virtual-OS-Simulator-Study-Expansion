import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_paging_fit_fifo_6(self):
        r = paging([0, 1, 2, 3, 4, 5, 0, 1, 2, 3, 4, 5, 0, 1, 2, 3, 4, 5, 0, 1, 2, 3, 4, 5], 6, 'fifo')
        self.assertEqual(r['faults'], 6)
        self.assertEqual(r['hits'], 18)
        self.assertEqual(len(r['steps']), 24)
        self.assertTrue(all(len(s['frames']) <= 6 for s in r['steps']))

