import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_single_fcfs_75(self):
        r = schedule([{'arrival': 0, 'burst': 75}], 'fcfs')
        p = r['processes'][0]
        self.assertEqual(p['finish'], 75)
        self.assertEqual(p['waiting'], 0)
        self.assertEqual(p['turnaround'], 75)
        self.assertEqual(r['utilization'], 100.0)
        self.assertEqual(r['waiting'], 0)

