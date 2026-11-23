from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_model_citations as model


class ModelCitationTests(unittest.TestCase):
    def test_selected_archive_and_restoration(self):
        old = model.archive.RAW, model.archive.DERIVED, model.archive.SEEDS
        def collect(fetch):
            self.assertTrue(fetch)
            self.assertEqual(model.archive.SEEDS, ('2107.07516', '1811.05710', '1912.07998'))
            self.assertEqual(model.archive.RAW, model.RAW)
            self.assertEqual(model.archive.DERIVED, model.DERIVED)
            return {'novelty_established': False}
        with patch.object(model.archive, 'collect', side_effect=collect):
            self.assertEqual(model.collect(True), {'novelty_established': False})
        self.assertEqual((model.archive.RAW, model.archive.DERIVED, model.archive.SEEDS), old)

    def test_failure_restores_configuration(self):
        old = model.archive.RAW, model.archive.DERIVED, model.archive.SEEDS
        with patch.object(model.archive, 'collect', side_effect=ValueError('retained failure')):
            with self.assertRaises(ValueError):
                model.collect()
        self.assertEqual((model.archive.RAW, model.archive.DERIVED, model.archive.SEEDS), old)


if __name__ == '__main__':
    unittest.main()
