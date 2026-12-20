import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_idle_priority_5(self):
        r = schedule([{'arrival': 5, 'burst': 10}], 'priority')
        self.assertEqual(r['timeline'][0]['id'], 'Idle')
        self.assertEqual(r['timeline'][0]['end'], 5)
        self.assertEqual(r['processes'][0]['finish'], 15)
        self.assertEqual(r['waiting'], 0)
        self.assertAlmostEqual(r['utilization'], 66.66666666666667)

