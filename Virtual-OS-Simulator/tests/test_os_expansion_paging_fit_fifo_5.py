import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_paging_fit_fifo_5(self):
        r = paging([0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4], 5, 'fifo')
        self.assertEqual(r['faults'], 5)
        self.assertEqual(r['hits'], 15)
        self.assertEqual(len(r['steps']), 20)
        self.assertTrue(all(len(s['frames']) <= 5 for s in r['steps']))

