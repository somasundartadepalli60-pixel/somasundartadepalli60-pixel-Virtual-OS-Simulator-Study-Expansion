import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_paging_fit_fifo_2(self):
        r = paging([0, 1, 0, 1, 0, 1, 0, 1], 2, 'fifo')
        self.assertEqual(r['faults'], 2)
        self.assertEqual(r['hits'], 6)
        self.assertEqual(len(r['steps']), 8)
        self.assertTrue(all(len(s['frames']) <= 2 for s in r['steps']))

