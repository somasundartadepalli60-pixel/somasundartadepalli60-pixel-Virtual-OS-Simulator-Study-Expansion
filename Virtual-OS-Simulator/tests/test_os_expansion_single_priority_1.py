import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_single_priority_1(self):
        r = schedule([{'arrival': 0, 'burst': 1}], 'priority')
        p = r['processes'][0]
        self.assertEqual(p['finish'], 1)
        self.assertEqual(p['waiting'], 0)
        self.assertEqual(p['turnaround'], 1)
        self.assertEqual(r['utilization'], 100.0)
        self.assertEqual(r['waiting'], 0)

