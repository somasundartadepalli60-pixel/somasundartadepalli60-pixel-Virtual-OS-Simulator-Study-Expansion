import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_sjf_5(self):
        r = schedule([{'arrival': 0, 'burst': 5}, {'arrival': 0, 'burst': 4}, {'arrival': 0, 'burst': 3}, {'arrival': 0, 'burst': 2}, {'arrival': 0, 'burst': 1}], 'sjf')
        self.assertEqual([t['id'] for t in r['timeline']], ['P5', 'P4', 'P3', 'P2', 'P1'])
        self.assertEqual(r['timeline'][-1]['end'], 15)
        self.assertEqual(r['utilization'], 100.0)
        self.assertTrue(all(p['left'] == 0 for p in r['processes']))

