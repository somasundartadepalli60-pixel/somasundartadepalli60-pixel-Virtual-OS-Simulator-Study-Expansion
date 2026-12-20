import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_idle_priority_1(self):
        r = schedule([{'arrival': 1, 'burst': 10}], 'priority')
        self.assertEqual(r['timeline'][0]['id'], 'Idle')
        self.assertEqual(r['timeline'][0]['end'], 1)
        self.assertEqual(r['processes'][0]['finish'], 11)
        self.assertEqual(r['waiting'], 0)
        self.assertAlmostEqual(r['utilization'], 90.9090909090909)

