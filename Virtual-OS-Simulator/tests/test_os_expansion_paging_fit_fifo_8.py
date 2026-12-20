import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_paging_fit_fifo_8(self):
        r = paging([0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7], 8, 'fifo')
        self.assertEqual(r['faults'], 8)
        self.assertEqual(r['hits'], 24)
        self.assertEqual(len(r['steps']), 32)
        self.assertTrue(all(len(s['frames']) <= 8 for s in r['steps']))

