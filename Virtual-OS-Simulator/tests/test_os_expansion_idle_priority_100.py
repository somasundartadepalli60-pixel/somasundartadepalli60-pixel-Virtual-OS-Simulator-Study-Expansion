import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_idle_priority_100(self):
        r = schedule([{'arrival': 100, 'burst': 10}], 'priority')
        self.assertEqual(r['timeline'][0]['id'], 'Idle')
        self.assertEqual(r['timeline'][0]['end'], 100)
        self.assertEqual(r['processes'][0]['finish'], 110)
        self.assertEqual(r['waiting'], 0)
        self.assertAlmostEqual(r['utilization'], 9.090909090909092)

