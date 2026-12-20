import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_priority_3(self):
        r = schedule([{'arrival': 0, 'burst': 2, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 2}, {'arrival': 0, 'burst': 2, 'priority': 1}], 'priority')
        self.assertEqual([t['id'] for t in r['timeline']], ['P3', 'P2', 'P1'])
        self.assertEqual(r['waiting'], 2)
        self.assertEqual(r['timeline'][-1]['end'], 6)

