import unittest
from engine import schedule, paging, banker, deadlock


class VirtualOSRegression(unittest.TestCase):
    def test_srtf_13(self):
        r = schedule([{'arrival': 0, 'burst': 13}, {'arrival': 1, 'burst': 1}], 'srtf')
        self.assertEqual([t['id'] for t in r['timeline']], ['P1', 'P2', 'P1'])
        self.assertEqual(r['processes'][1]['finish'], 2)
        self.assertEqual(r['processes'][1]['waiting'], 0)
        self.assertEqual(r['processes'][0]['waiting'], 1)
        self.assertEqual(r['processes'][0]['finish'], 14)

