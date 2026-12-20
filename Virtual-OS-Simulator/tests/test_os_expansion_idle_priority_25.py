import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_idle_priority_25(self):
        r = schedule([{'arrival': 25, 'burst': 10}], 'priority')
        self.assertEqual(r['timeline'][0]['id'], 'Idle')
        self.assertEqual(r['timeline'][0]['end'], 25)
        self.assertEqual(r['processes'][0]['finish'], 35)
        self.assertEqual(r['waiting'], 0)
        self.assertAlmostEqual(r['utilization'], 28.571428571428573)

