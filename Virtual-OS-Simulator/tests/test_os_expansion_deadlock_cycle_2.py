import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_deadlock_cycle_2(self):
        r = deadlock([['P0', 'P1'], ['P1', 'P0']])
        self.assertTrue(r['detected'])
        self.assertEqual(r['deadlocked'], ['P0', 'P1'])

