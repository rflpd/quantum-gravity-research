import unittest

from scripts.lee_response_inventory import SOURCE, inventory


class ResponseInventoryTests(unittest.TestCase):
    def test_coverage_and_coefficients(self):
        centers, coefficients, report = inventory((SOURCE / 'lee-thesis.txt').read_text())
        self.assertEqual(centers[0]['run'], 'run6250')
        self.assertEqual(centers[-1]['run'], 'run7139')
        self.assertEqual(coefficients[0]['n120'], 0.376)
        self.assertEqual(coefficients[-1]['n54'], -7.469)
        self.assertIn('run6276', report['overlapping_runs'])
        self.assertIn('run6932', report['missing_science_positions'])
        self.assertEqual(len(report['overlapping_runs']) + len(report['missing_science_positions']), 95)
        self.assertTrue(set(report['overlapping_runs']).isdisjoint(report['missing_science_positions']))

    def test_incomplete_coefficients_fail(self):
        text = (SOURCE / 'lee-thesis.txt').read_text()
        with self.assertRaises(ValueError):
            inventory(text.replace('c6        -4.299', 'c7        -4.299'))


if __name__ == '__main__':
    unittest.main()
