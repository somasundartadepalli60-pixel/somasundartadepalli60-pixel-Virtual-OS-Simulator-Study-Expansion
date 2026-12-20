import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_single_sjf_20(self):
        r = schedule([{'arrival': 0, 'burst': 20}], 'sjf')
        p = r['processes'][0]
        self.assertEqual(p['finish'], 20)
        self.assertEqual(p['waiting'], 0)
        self.assertEqual(p['turnaround'], 20)
        self.assertEqual(r['utilization'], 100.0)
        self.assertEqual(r['waiting'], 0)

