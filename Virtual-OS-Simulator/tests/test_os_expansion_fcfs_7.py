import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_fcfs_7(self):
        r = schedule([{'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}], 'fcfs')
        self.assertEqual([p['finish'] for p in r['processes']], [2, 4, 6, 8, 10, 12, 14])
        self.assertEqual([p['waiting'] for p in r['processes']], [0, 2, 4, 6, 8, 10, 12])
        self.assertEqual(r['waiting'], 6)
        self.assertEqual(r['turnaround'], 8)
        self.assertEqual(r['utilization'], 100.0)

