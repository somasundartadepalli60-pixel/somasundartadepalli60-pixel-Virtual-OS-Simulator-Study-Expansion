import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_single_fcfs_50(self):
        r = schedule([{'arrival': 0, 'burst': 50}], 'fcfs')
        p = r['processes'][0]
        self.assertEqual(p['finish'], 50)
        self.assertEqual(p['waiting'], 0)
        self.assertEqual(p['turnaround'], 50)
        self.assertEqual(r['utilization'], 100.0)
        self.assertEqual(r['waiting'], 0)

