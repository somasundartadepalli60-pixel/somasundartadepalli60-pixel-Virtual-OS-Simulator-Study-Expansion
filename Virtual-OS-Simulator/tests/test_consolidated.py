"""Data-driven regression suite; original source identifiers are stored in the manifest."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio_shared.test_loader import register_cases
from engine import schedule, paging, banker, deadlock
import unittest


def case_0000(self, _case_values):
    jobs = _case_values[0]
    result = schedule(jobs, _case_values[1], _case_values[2])
    self.assertEqual(sum((p['burst'] for p in jobs)), sum((s['end'] - s['start'] for s in result['timeline'] if s['id'] != 'Idle')))
    self.assertTrue(all((p['waiting'] >= 0 for p in result['processes'])))
    self.assertTrue(all((p['finish'] >= p['arrival'] + p['burst'] for p in result['processes'])))
    refs = _case_values[3]
    result = paging(refs, _case_values[4], 'lru')
    self.assertEqual(result['hits'] + result['faults'], len(refs))
    self.assertTrue(all((len(s['frames']) <= _case_values[5] for s in result['steps'])))
    self.assertLessEqual(paging(refs, 3, 'optimal')['faults'], paging(refs, 3, 'fifo')['faults'])


class ConsolidatedRegression(unittest.TestCase):
    """Original test cases, one independently reported result per scenario."""
    pass

register_cases(ConsolidatedRegression, globals(), Path(__file__).with_name("consolidated_cases.json"))
