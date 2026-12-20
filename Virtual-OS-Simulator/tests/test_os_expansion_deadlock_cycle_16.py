import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_deadlock_cycle_16(self):
        r = deadlock([['P0', 'P1'], ['P1', 'P2'], ['P2', 'P3'], ['P3', 'P4'], ['P4', 'P5'], ['P5', 'P6'], ['P6', 'P7'], ['P7', 'P8'], ['P8', 'P9'], ['P9', 'P10'], ['P10', 'P11'], ['P11', 'P12'], ['P12', 'P13'], ['P13', 'P14'], ['P14', 'P15'], ['P15', 'P0']])
        self.assertTrue(r['detected'])
        self.assertEqual(r['deadlocked'], ['P0', 'P1', 'P10', 'P11', 'P12', 'P13', 'P14', 'P15', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P9'])

