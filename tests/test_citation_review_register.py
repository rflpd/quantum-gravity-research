from pathlib import Path
import json
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_citation_review as review


class ReviewRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = review.build()

    def test_exact_replay(self):
        self.assertEqual(self.result, json.loads(review.OUT.read_text()))

    def test_coverage_is_not_novelty(self):
        for key in ('every_abstract_screened', 'full_text_review_of_every_record',
                    'novelty_established', 'original_open_question_qualified',
                    'later_work_excluded', 'full_finite_G_entropy_certified',
                    'external_review_performed'):
            self.assertFalse(self.result[key], key)

    def test_register_backlinks(self):
        self.assertEqual(len(self.result['records']), self.result['unique_database_records'])
        self.assertEqual(sum(len(row['source_seeds']) for row in self.result['records']),
                         self.result['citation_edges'])
        for row in self.result['records']:
            self.assertEqual(row['review_status'] == 'selected_primary_sections_checked',
                             bool(row['checked_sections']))

    def test_source_receipts_and_proof_dependencies(self):
        self.assertEqual(len(self.result['sources']), 5)
        for name in review.PROOFS:
            self.assertIn('docs/'+name, self.result['hashes'])
        self.assertTrue(all(row['sha256'] and row['text_sha256'] for row in self.result['sources']))


if __name__ == '__main__':
    unittest.main()
