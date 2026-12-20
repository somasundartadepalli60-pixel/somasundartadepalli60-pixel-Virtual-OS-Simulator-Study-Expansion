import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_idle_fcfs_200(self):
        r = schedule([{'arrival': 200, 'burst': 10}], 'fcfs')
        self.assertEqual(r['timeline'][0]['id'], 'Idle')
        self.assertEqual(r['timeline'][0]['end'], 200)
        self.assertEqual(r['processes'][0]['finish'], 210)
        self.assertEqual(r['waiting'], 0)
        self.assertAlmostEqual(r['utilization'], 4.761904761904762)

