import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_paging_fit_fifo_9(self):
        r = paging([0, 1, 2, 3, 4, 5, 6, 7, 8, 0, 1, 2, 3, 4, 5, 6, 7, 8, 0, 1, 2, 3, 4, 5, 6, 7, 8, 0, 1, 2, 3, 4, 5, 6, 7, 8], 9, 'fifo')
        self.assertEqual(r['faults'], 9)
        self.assertEqual(r['hits'], 27)
        self.assertEqual(len(r['steps']), 36)
        self.assertTrue(all(len(s['frames']) <= 9 for s in r['steps']))

