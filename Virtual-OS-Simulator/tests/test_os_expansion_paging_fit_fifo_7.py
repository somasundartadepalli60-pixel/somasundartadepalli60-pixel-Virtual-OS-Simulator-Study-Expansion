import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_paging_fit_fifo_7(self):
        r = paging([0, 1, 2, 3, 4, 5, 6, 0, 1, 2, 3, 4, 5, 6, 0, 1, 2, 3, 4, 5, 6, 0, 1, 2, 3, 4, 5, 6], 7, 'fifo')
        self.assertEqual(r['faults'], 7)
        self.assertEqual(r['hits'], 21)
        self.assertEqual(len(r['steps']), 28)
        self.assertTrue(all(len(s['frames']) <= 7 for s in r['steps']))

