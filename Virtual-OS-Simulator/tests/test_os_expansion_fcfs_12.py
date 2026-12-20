import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_fcfs_12(self):
        r = schedule([{'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 2}], 'fcfs')
        self.assertEqual([p['finish'] for p in r['processes']], [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24])
        self.assertEqual([p['waiting'] for p in r['processes']], [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22])
        self.assertEqual(r['waiting'], 11)
        self.assertEqual(r['turnaround'], 13)
        self.assertEqual(r['utilization'], 100.0)

