import copy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_abstract_screening as screening


class ScreeningTests(unittest.TestCase):
    def setUp(self):
        base = screening.BASE / 'holographic-citation-followup-v1'
        self.index = json.loads((base / 'citation-index.json').read_text())
        self.digest = screening.sha(base / 'citation-index.json')
        self.part = json.loads((base / 'abstract-screening.json').read_text())

    def validate(self, part=None):
        return screening.validate_parts(self.index, self.digest,
                                        [self.part if part is None else part])

    def test_complete_followup(self):
        self.assertEqual(len(self.validate()), 24)

    def test_wrong_snapshot_rejected(self):
        self.part['input_sha256'] = 'wrong'
        with self.assertRaises(AssertionError):
            self.validate()

    def test_missing_duplicate_and_reordered_rejected(self):
        for mode in ('missing', 'duplicate', 'reordered'):
            with self.subTest(mode=mode):
                part = copy.deepcopy(self.part)
                rows = part['decisions']
                if mode == 'missing':
                    rows.pop()
                elif mode == 'duplicate':
                    rows[-1] = rows[0]
                else:
                    rows.reverse()
                with self.assertRaises(AssertionError):
                    self.validate(part)

    def test_title_reason_and_abstract_rejected(self):
        for key, value in (('title', 'different'), ('reason', ''),
                           ('abstract_index', True), ('disposition', 'novel')):
            with self.subTest(key=key):
                part = copy.deepcopy(self.part)
                part['decisions'][0][key] = value
                with self.assertRaises(AssertionError):
                    self.validate(part)

    def test_overlapping_parts_rejected(self):
        with self.assertRaises(AssertionError):
            screening.validate_parts(self.index, self.digest, [self.part, self.part])

    def test_full_register_scope_and_replay(self):
        result = screening.build()
        self.assertEqual(result, json.loads(screening.OUT.read_text()))
        self.assertTrue(result['every_archived_abstract_screened'])
        self.assertEqual([a['records'] for a in result['archives']], [104, 24])
        for flag in ('novelty_established', 'original_open_question_qualified',
                     'later_work_excluded', 'full_finite_G_entropy_certified',
                     'external_review_performed', 'full_text_review_of_every_record'):
            self.assertFalse(result[flag], flag)


if __name__ == '__main__':
    unittest.main()
