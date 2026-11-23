"""Archive checks, not physics tests or proof of literature completeness."""

import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_citation_audit as audit


def page(ids, total):
    return {'hits': {'total': total, 'hits': [
        {'id': str(i), 'metadata': {'titles': [{'title': str(i)}]}} for i in ids]}}


class CitationArchiveTests(unittest.TestCase):
    def test_query_encoding(self):
        query = parse_qs(urlparse(audit.query_url('refersto:recid:42', 2)).query)
        self.assertEqual(query['q'], ['refersto:recid:42'])
        self.assertEqual(query['page'], ['2'])
        self.assertEqual(query['size'], ['100'])

    def test_exact_total_variants(self):
        self.assertEqual(audit.total_hits(page([], 0)), 0)
        self.assertEqual(audit.total_hits(page([], {'value': 2, 'relation': 'eq'})), 2)
        for invalid in (True, -1, 2.0, '2', {'value': 3, 'relation': 'gte'}):
            with self.assertRaises(ValueError):
                audit.total_hits(page([], invalid))

    def test_complete_and_missing_page(self):
        result = audit.summarize([page([1, 2], 3), page([3], 3)])
        self.assertTrue(result['complete_snapshot'])
        self.assertFalse(audit.summarize([page([1, 2], 3)])['complete_snapshot'])

    def test_duplicate_and_changing_totals(self):
        duplicate = audit.summarize([page([1], 2), page([1, 2], 2)])
        self.assertFalse(duplicate['complete_snapshot'])
        self.assertEqual(duplicate['duplicate_ids'], ['1'])
        self.assertFalse(audit.summarize([page([1], 1), page([2], 2)])['complete_snapshot'])

    def test_empty_response_is_not_absent_response(self):
        self.assertFalse(audit.summarize([])['complete_snapshot'])
        self.assertTrue(audit.summarize([page([], 0)])['complete_snapshot'])

    def test_numeric_identifier_order(self):
        rows = audit.summarize([page([20, 3, 10], 3)])['records']
        self.assertEqual([row['id'] for row in rows], ['3', '10', '20'])

    def test_receipt_integrity(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(audit, 'RAW', Path(directory)):
            payload = Path(directory)/'sample.json'
            payload.write_text(json.dumps(page([], 0)))
            original = dict(url='https://example.invalid/a', status='ok',
                            sha256=audit.sha(payload), bytes=payload.stat().st_size)
            receipt = Path(directory)/'sample.receipt.json'
            receipt.write_text(json.dumps(original))
            self.assertEqual(audit.response('sample', original['url'])[1], page([], 0))
            for key, value in [('url', 'different'), ('sha256', 'bad'), ('bytes', -1)]:
                changed = copy.deepcopy(original)
                changed[key] = value
                receipt.write_text(json.dumps(changed))
                with self.assertRaises(AssertionError):
                    audit.response('sample', original['url'])

    def test_archived_replay_and_scope(self):
        result = audit.collect()
        expected = json.loads((audit.DERIVED/'citation-index.json').read_text())
        self.assertEqual(result, expected)
        self.assertFalse(result['novelty_established'])
        self.assertFalse(result['current_open_question_qualified'])

    def test_failed_request_is_not_complete(self):
        def failed(key, url, fetch=False):
            return {'status': 'failed'}, {}
        with patch.object(audit, 'response', failed):
            self.assertTrue(all(not row['complete_snapshot'] for row in audit.collect()['seeds']))

    def test_ambiguous_seed_is_not_complete(self):
        with patch.object(audit, 'response', return_value=({'status': 'ok'}, page([1, 2], 2))):
            rows = audit.collect()['seeds']
        self.assertTrue(all(row['status'] == 'seed_not_uniquely_indexed' for row in rows))


if __name__ == '__main__':
    unittest.main()
