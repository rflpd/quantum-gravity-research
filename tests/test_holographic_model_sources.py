from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_model_sources as model


class ModelSourceTests(unittest.TestCase):
    def test_selected_sources_and_restoration(self):
        old = model.archive.RAW, model.archive.DERIVED, model.archive.SOURCES

        def sources(fetch):
            self.assertTrue(fetch)
            self.assertEqual(model.archive.RAW.name, 'holographic-model-audit-v1')
            self.assertEqual(model.archive.DERIVED.name, 'holographic-model-audit-v1')
            self.assertEqual(set(model.archive.SOURCES),
                             {'2512.11754v2', '2606.30723v1', '2609.20924v1'})
            for identifier, url in model.archive.SOURCES.items():
                self.assertEqual(url, 'https://arxiv.org/pdf/' + identifier)
            return ['receipt']

        with patch.object(model.archive, 'sources', side_effect=sources):
            self.assertEqual(model.sources(True), ['receipt'])
        self.assertEqual((model.archive.RAW, model.archive.DERIVED,
                          model.archive.SOURCES), old)

    def test_failure_restores_configuration(self):
        old = model.archive.RAW, model.archive.DERIVED, model.archive.SOURCES
        with patch.object(model.archive, 'sources', side_effect=ValueError('failure')):
            with self.assertRaises(ValueError):
                model.sources()
        self.assertEqual((model.archive.RAW, model.archive.DERIVED,
                          model.archive.SOURCES), old)


if __name__ == '__main__':
    unittest.main()
