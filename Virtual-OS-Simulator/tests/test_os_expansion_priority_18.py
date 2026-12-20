import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_priority_18(self):
        r = schedule([{'arrival': 0, 'burst': 2, 'priority': 18}, {'arrival': 0, 'burst': 2, 'priority': 17}, {'arrival': 0, 'burst': 2, 'priority': 16}, {'arrival': 0, 'burst': 2, 'priority': 15}, {'arrival': 0, 'burst': 2, 'priority': 14}, {'arrival': 0, 'burst': 2, 'priority': 13}, {'arrival': 0, 'burst': 2, 'priority': 12}, {'arrival': 0, 'burst': 2, 'priority': 11}, {'arrival': 0, 'burst': 2, 'priority': 10}, {'arrival': 0, 'burst': 2, 'priority': 9}, {'arrival': 0, 'burst': 2, 'priority': 8}, {'arrival': 0, 'burst': 2, 'priority': 7}, {'arrival': 0, 'burst': 2, 'priority': 6}, {'arrival': 0, 'burst': 2, 'priority': 5}, {'arrival': 0, 'burst': 2, 'priority': 4}, {'arrival': 0, 'burst': 2, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 2}, {'arrival': 0, 'burst': 2, 'priority': 1}], 'priority')
        self.assertEqual([t['id'] for t in r['timeline']], ['P18', 'P17', 'P16', 'P15', 'P14', 'P13', 'P12', 'P11', 'P10', 'P9', 'P8', 'P7', 'P6', 'P5', 'P4', 'P3', 'P2', 'P1'])
        self.assertEqual(r['waiting'], 17)
        self.assertEqual(r['timeline'][-1]['end'], 36)

