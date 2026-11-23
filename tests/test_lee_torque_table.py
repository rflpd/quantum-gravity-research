import unittest

from scripts.lee_torque_table import SOURCE, extract, parse_row


class TorqueTableTests(unittest.TestCase):
    def test_signed_and_interpolated(self):
        row = parse_row('kun6685 57.4 \u00b1 0.7 1.6987 \u00b1 0.3914 1.1043 \u00b1 0.1183 -0.0457 \u00b1 0.7364')
        self.assertEqual(row['n54_fNm'], -0.0457)
        self.assertEqual(row['run'], 'kun6685')

    def test_reject_bad_rows(self):
        valid = 'run1 1.0 \u00b1 0.1 2.0 \u00b1 0.2 3.0 \u00b1 0.3 4.0 \u00b1 0.4'
        for bad in [valid + ' extra', valid.replace('0.1', '-0.1'), valid[:-4], valid.replace('1.0', 'nan')]:
            with self.assertRaises(ValueError):
                parse_row(bad)

    def test_complete_source_and_scope(self):
        text = (SOURCE / 'lee-thesis.txt').read_text()
        rows = extract(text)
        self.assertEqual(len(rows), 95)
        self.assertEqual(rows[0]['run'], 'run6276')
        self.assertEqual(rows[-1]['run'], 'run6991')
        by_run = {r['run']: r for r in rows}
        self.assertEqual(by_run['run6932']['n18_fNm'], -0.5496)
        self.assertEqual(by_run['run6787a']['n54_fNm'], -1.2174)
        self.assertNotIn('run6250', by_run)
        with self.assertRaises(ValueError):
            extract(text.replace('run6991', 'run6276'))


if __name__ == '__main__':
    unittest.main()
