import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_paging_fit_fifo_1(self):
        r = paging([0, 0, 0, 0], 1, 'fifo')
        self.assertEqual(r['faults'], 1)
        self.assertEqual(r['hits'], 3)
        self.assertEqual(len(r['steps']), 4)
        self.assertTrue(all(len(s['frames']) <= 1 for s in r['steps']))

