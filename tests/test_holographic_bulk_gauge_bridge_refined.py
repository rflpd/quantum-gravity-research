import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_gauge_bridge_refined as refined


class RefinedBridgeTests(unittest.TestCase):
    def test_configuration_axes_are_separate(self):
        rows = refined.CONFIGURATIONS
        for a, b, changed in ((3, 5, 0), (4, 5, 1), (2, 5, 2), (5, 6, 3)):
            self.assertEqual([i for i in range(4) if rows[a][i] != rows[b][i]], [changed])

    def test_configuration_restored_on_success(self):
        original = refined.bridge.CONFIGURATIONS
        def builder(workers):
            self.assertEqual(refined.bridge.CONFIGURATIONS, refined.CONFIGURATIONS)
            return dict(provenance={})
        with patch.object(refined.bridge, 'make_report', side_effect=builder):
            report = refined.make_report(1)
        self.assertIs(refined.bridge.CONFIGURATIONS, original)
        self.assertEqual(report['schema'], 'holographic-bulk-gauge-bridge-v2')
        self.assertGreater(report['retained_failure']['boundary_source_refinement'], .02)

    def test_configuration_restored_on_failure(self):
        original = refined.bridge.CONFIGURATIONS
        with patch.object(refined.bridge, 'make_report', side_effect=RuntimeError('control')):
            with self.assertRaisesRegex(RuntimeError, 'control'):
                refined.make_report(1)
        self.assertIs(refined.bridge.CONFIGURATIONS, original)


if __name__ == '__main__':
    unittest.main()
