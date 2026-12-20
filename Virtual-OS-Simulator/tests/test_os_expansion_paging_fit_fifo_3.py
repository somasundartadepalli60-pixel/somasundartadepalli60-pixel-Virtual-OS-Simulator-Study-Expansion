import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_paging_fit_fifo_3(self):
        r = paging([0, 1, 2, 0, 1, 2, 0, 1, 2, 0, 1, 2], 3, 'fifo')
        self.assertEqual(r['faults'], 3)
        self.assertEqual(r['hits'], 9)
        self.assertEqual(len(r['steps']), 12)
        self.assertTrue(all(len(s['frames']) <= 3 for s in r['steps']))

