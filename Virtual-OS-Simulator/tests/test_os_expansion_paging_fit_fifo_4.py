import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_paging_fit_fifo_4(self):
        r = paging([0, 1, 2, 3, 0, 1, 2, 3, 0, 1, 2, 3, 0, 1, 2, 3], 4, 'fifo')
        self.assertEqual(r['faults'], 4)
        self.assertEqual(r['hits'], 12)
        self.assertEqual(len(r['steps']), 16)
        self.assertTrue(all(len(s['frames']) <= 4 for s in r['steps']))

