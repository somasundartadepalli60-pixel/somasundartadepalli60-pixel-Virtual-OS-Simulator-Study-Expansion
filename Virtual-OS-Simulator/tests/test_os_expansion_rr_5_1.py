import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_rr_5_1(self):
        r = schedule([{'arrival': 0, 'burst': 3}, {'arrival': 0, 'burst': 3}, {'arrival': 0, 'burst': 3}, {'arrival': 0, 'burst': 3}, {'arrival': 0, 'burst': 3}], 'rr', 1)
        self.assertEqual([t['id'] for t in r['timeline']], ['P1', 'P2', 'P3', 'P4', 'P5', 'P1', 'P2', 'P3', 'P4', 'P5', 'P1', 'P2', 'P3', 'P4', 'P5'])
        self.assertTrue(all(t['end'] - t['start'] == 1 for t in r['timeline']))
        self.assertEqual(r['timeline'][-1]['end'], 15)
        self.assertEqual(r['utilization'], 100.0)

