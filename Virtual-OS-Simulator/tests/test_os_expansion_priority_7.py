import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_priority_7(self):
        r = schedule([{'arrival': 0, 'burst': 2, 'priority': 7}, {'arrival': 0, 'burst': 2, 'priority': 6}, {'arrival': 0, 'burst': 2, 'priority': 5}, {'arrival': 0, 'burst': 2, 'priority': 4}, {'arrival': 0, 'burst': 2, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 2}, {'arrival': 0, 'burst': 2, 'priority': 1}], 'priority')
        self.assertEqual([t['id'] for t in r['timeline']], ['P7', 'P6', 'P5', 'P4', 'P3', 'P2', 'P1'])
        self.assertEqual(r['waiting'], 6)
        self.assertEqual(r['timeline'][-1]['end'], 14)

