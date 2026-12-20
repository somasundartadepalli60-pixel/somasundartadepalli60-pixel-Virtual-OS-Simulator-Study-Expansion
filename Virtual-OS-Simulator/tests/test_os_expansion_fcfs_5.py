import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_fcfs_5(self):
        r = schedule([{'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}], 'fcfs')
        self.assertEqual([p['finish'] for p in r['processes']], [2, 4, 6, 8, 10])
        self.assertEqual([p['waiting'] for p in r['processes']], [0, 2, 4, 6, 8])
        self.assertEqual(r['waiting'], 4)
        self.assertEqual(r['turnaround'], 6)
        self.assertEqual(r['utilization'], 100.0)

