import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_sjf_18(self):
        r = schedule([{'arrival': 0, 'burst': 18}, {'arrival': 0, 'burst': 17}, {'arrival': 0, 'burst': 16}, {'arrival': 0, 'burst': 15}, {'arrival': 0, 'burst': 14}, {'arrival': 0, 'burst': 13}, {'arrival': 0, 'burst': 12}, {'arrival': 0, 'burst': 11}, {'arrival': 0, 'burst': 10}, {'arrival': 0, 'burst': 9}, {'arrival': 0, 'burst': 8}, {'arrival': 0, 'burst': 7}, {'arrival': 0, 'burst': 6}, {'arrival': 0, 'burst': 5}, {'arrival': 0, 'burst': 4}, {'arrival': 0, 'burst': 3}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 1}], 'sjf')
        self.assertEqual([t['id'] for t in r['timeline']], ['P18', 'P17', 'P16', 'P15', 'P14', 'P13', 'P12', 'P11', 'P10', 'P9', 'P8', 'P7', 'P6', 'P5', 'P4', 'P3', 'P2', 'P1'])
        self.assertEqual(r['timeline'][-1]['end'], 171)
        self.assertEqual(r['utilization'], 100.0)
        self.assertTrue(all(p['left'] == 0 for p in r['processes']))

