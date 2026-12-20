import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_idle_priority_10(self):
        r = schedule([{'arrival': 10, 'burst': 10}], 'priority')
        self.assertEqual(r['timeline'][0]['id'], 'Idle')
        self.assertEqual(r['timeline'][0]['end'], 10)
        self.assertEqual(r['processes'][0]['finish'], 20)
        self.assertEqual(r['waiting'], 0)
        self.assertAlmostEqual(r['utilization'], 50.0)

