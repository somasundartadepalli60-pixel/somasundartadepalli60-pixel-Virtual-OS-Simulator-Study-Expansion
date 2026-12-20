import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_rr_4_10(self):
        r = schedule([{'arrival': 0, 'burst': 30}, {'arrival': 0, 'burst': 30}, {'arrival': 0, 'burst': 30}, {'arrival': 0, 'burst': 30}], 'rr', 10)
        self.assertEqual([t['id'] for t in r['timeline']], ['P1', 'P2', 'P3', 'P4', 'P1', 'P2', 'P3', 'P4', 'P1', 'P2', 'P3', 'P4'])
        self.assertTrue(all(t['end'] - t['start'] == 10 for t in r['timeline']))
        self.assertEqual(r['timeline'][-1]['end'], 120)
        self.assertEqual(r['utilization'], 100.0)

