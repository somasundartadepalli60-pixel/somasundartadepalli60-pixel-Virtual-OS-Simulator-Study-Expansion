import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_single_sjf_100(self):
        r = schedule([{'arrival': 0, 'burst': 100}], 'sjf')
        p = r['processes'][0]
        self.assertEqual(p['finish'], 100)
        self.assertEqual(p['waiting'], 0)
        self.assertEqual(p['turnaround'], 100)
        self.assertEqual(r['utilization'], 100.0)
        self.assertEqual(r['waiting'], 0)

