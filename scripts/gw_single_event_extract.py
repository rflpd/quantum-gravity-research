"""Lossless selected-node export; inspect prior strings, never evaluate them."""
import argparse
import hashlib
import json
from pathlib import Path
import unittest

import h5py
import numpy as np

from gw_single_event import RAW, OUT, ROOT, hashes

KEEP = ['posterior_samples', 'priors/analytic', 'config_file', 'meta_data',
        'calibration_envelope', 'version', 'approximant', 'description']


def inputs():
    receipt = json.loads((OUT/'receipt.json').read_text())
    source = RAW/receipt['event']['file']
    if not receipt['full_checksum_verified'] or hashes(source) != {
            k:receipt[k] for k in ('md5','sha256')}:
        raise ValueError('Original checksum not verified')
    return receipt, source


def text_value(group, path):
    return [x.decode() if isinstance(x, bytes) else str(x) for x in group[path][()].reshape(-1)]


def extract():
    target = OUT/'selected.h5'
    if target.exists():
        raise RuntimeError('Immutable export exists; use --test')
    receipt, source = inputs()
    key = receipt['event']['samples_field']
    with h5py.File(source, 'r') as original, h5py.File(target, 'x') as compact:
        src = original[key]
        dst = compact.create_group(key)
        for k,v in src.attrs.items():
            dst.attrs[k] = v
        for name in KEEP:
            if name=='posterior_samples':
                node = dst.create_dataset(name, data=src[name][()], compression='gzip', shuffle=True)
                for k,v in src[name].attrs.items():
                    node.attrs[k] = v
            else:
                parent, _, leaf = name.rpartition('/')
                original.copy(src[name], dst.require_group(parent) if parent else dst, name=leaf)
        samples = src['posterior_samples'][()]
        report = dict(status='LOSSLESS_EXPORT_NOT_LIKELIHOOD', event=receipt['event']['event'],
            group=key, rows=len(samples), fields=list(samples.dtype.names), kept_nodes=KEEP,
            omitted_nodes=['injection_data','psds','skymap','priors/samples',
                           'priors/calibration','priors/calibration_raw', 'other waveform groups',
                           'root history and version'],
            prior_strings={k:text_value(src, 'priors/analytic/'+k) for k in
                           ('chirp_mass','mass_ratio','mass_1','mass_2','luminosity_distance')},
            config={k:text_value(src,'config_file/config/'+k) for k in
                    ('calibration-model','calibration-marginalization','detectors',
                     'distance-marginalization','cosmology')},
            calibration_posterior_fields=[k for k in samples.dtype.names if k.startswith('recalib_')],
            original_sha256=receipt['sha256'], source_bytes=receipt['bytes'],
            prior_density_implemented=False, normalization_verified=False,
            new_source_bytes=receipt['bytes'], cumulative_source_bytes=receipt['cumulative_source_bytes'])
    report['export_bytes'] = target.stat().st_size
    report['export_sha256'] = hashes(target)['sha256']
    report['code_sha256'] = {str(p.relative_to(ROOT)):hashes(p)['sha256'] for p in
                            (Path(__file__), ROOT/'scripts/gw_single_event.py')}
    (OUT/'extraction.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('fields','calibration_posterior_fields')}, indent=2))


class Tests(unittest.TestCase):
    def test_full_publisher_checksum(self):
        receipt, source = inputs()
        self.assertEqual(source.stat().st_size, receipt['event']['bytes'])
        self.assertEqual('md5:'+receipt['md5'], receipt['event']['checksum'])

    def test_export_exact(self):
        receipt, source = inputs()
        with h5py.File(source,'r') as original, h5py.File(OUT/'selected.h5','r') as compact:
            self.assertEqual(list(compact.keys()), [receipt['event']['samples_field']])
            visited = []
            def compare(name, node):
                other = original[name]
                self.assertEqual(set(node.attrs), set(other.attrs))
                for k in node.attrs:
                    np.testing.assert_equal(node.attrs[k], other.attrs[k])
                if isinstance(node,h5py.Dataset):
                    self.assertEqual(node.dtype, other.dtype)
                    self.assertEqual(node.shape, other.shape)
                    np.testing.assert_equal(node[()], other[()])
                    visited.append(name)
            compact.visititems(compare)
            self.assertGreater(len(visited), 100)

    def test_samples_and_prior_retained(self):
        receipt, _ = inputs()
        with h5py.File(OUT/'selected.h5','r') as compact:
            g = compact[receipt['event']['samples_field']]
            self.assertEqual(g['posterior_samples'].shape, (11908,))
            for field in ('mass_1','mass_2','luminosity_distance'):
                self.assertTrue(np.all(np.isfinite(g['posterior_samples'][field])))
            self.assertIn('UniformSourceFrame', text_value(g,'priors/analytic/luminosity_distance')[0])
            self.assertIn('recalib_H1_amplitude_0',g['posterior_samples'].dtype.names)

    def test_artifact_hashes(self):
        report = json.loads((OUT/'extraction.json').read_text())
        self.assertEqual(hashes(OUT/'selected.h5')['sha256'], report['export_sha256'])
        for name, digest in report['code_sha256'].items():
            self.assertEqual(hashes(ROOT/name)['sha256'], digest)
        self.assertFalse(report['normalization_verified'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true')
    args = parser.parse_args()
    if args.test:
        unittest.main(argv=['gw_single_event_extract'])
    else:
        extract()
