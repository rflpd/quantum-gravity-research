"""Validate downloaded ORCA tables, without fitting a physical model."""
import hashlib
import importlib.metadata
import json
from pathlib import Path
import sys

import numpy as np
import uproot


def main():
    raw = Path('data/raw/orca-release-v1')
    receipts = json.loads((raw / 'receipts.json').read_text())
    for row in receipts['sources']:
        payload = (raw / row['name']).read_bytes()
        assert hashlib.sha256(payload).hexdigest() == row['sha256']
    bins = json.loads((raw / 'bins_433kt-y_v0.5.json').read_text())
    report = dict(input_receipts_sha256=hashlib.sha256((raw / 'receipts.json').read_bytes()).hexdigest(),
                  runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  python=sys.version, packages={p: importlib.metadata.version(p) for p in
                  ['uproot', 'numpy', 'awkward', 'awkward-cpp', 'cramjam', 'fsspec', 'xxhash']},
                  axes={}, trees={}, scope='Integrity only; no likelihood reproduction')
    with uproot.open(raw / 'ORCA6_433kt-y_opendata_v0.5.root') as f:
        for root_name, json_name in [('E_true', 'E_true'), ('Ct_true', 'cosT_true'),
                                     ('E_reco', 'E_reco'), ('Ct_reco', 'cosT_reco')]:
            edges = f[root_name + '_axis'].edges()
            assert np.all(np.diff(edges) > 0)
            np.testing.assert_allclose(edges, bins[json_name + '_bins'], rtol=1e-5, atol=1e-14)
            report['axes'][root_name] = dict(edges=edges.tolist(),
                max_json_difference=float(np.max(np.abs(edges - bins[json_name + '_bins']))))
        for name, expected in [('binned_data', 900), ('binned_muon', 900), ('binned_nu_response', 592099)]:
            a = f[name].arrays(library='np')
            assert f[name].num_entries == expected
            assert all(np.all(np.isfinite(v)) for v in a.values())
            assert set(np.unique(a['AnaClass'])) == {1, 2, 3}
            keys = ['AnaClass', 'E_reco_bin', 'Ct_reco_bin']
            axes = ['E_reco', 'Ct_reco']
            if name == 'binned_nu_response':
                keys += ['Pdg', 'IsCC', 'E_true_bin', 'Ct_true_bin']
                axes += ['E_true', 'Ct_true']
                assert set(np.unique(a['Pdg'])) == {-16, -14, -12, 12, 14, 16}
            assert len(np.unique(np.column_stack([a[k] for k in keys]), axis=0)) == expected
            for axis in axes:
                edges = np.asarray(report['axes'][axis]['edges'])
                index = a[axis + '_bin']
                assert np.issubdtype(index.dtype, np.integer)
                assert np.all((index >= 1) & (index < len(edges)))
                lo, hi = edges[index - 1], edges[index]
                # ROOT table uses geometric energy centers, arithmetic angular centers.
                center = np.sqrt(lo * hi) if axis.startswith('E_') else (lo + hi) / 2
                np.testing.assert_allclose(a[axis + '_bin_center'], center, rtol=1e-12, atol=1e-14)
            assert np.all(a['W'] >= 0)
            if 'WE' in a:
                assert np.all(a['WE'] >= 0)
                assert np.all(a['WE'][a['W'] == 0] == 0)
            if name == 'binned_data':
                np.testing.assert_array_equal(a['W'], np.rint(a['W']))
            report['trees'][name] = dict(rows=expected, branches=list(a),
                weight_by_class={str(c): float(a['W'][a['AnaClass'] == c].sum()) for c in [1, 2, 3]},
                positive_weight_bins=int(np.count_nonzero(a['W'])),
                downward_weight=float(a['W'][a['Ct_reco_bin_center'] > 0].sum()),
                zero_weight_rows=int(np.count_nonzero(a['W'] == 0)))
    report['passed'] = True
    out = Path('data/derived/orca-integrity-v1')
    out.mkdir(exist_ok=False)
    (out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report['trees'], indent=2))


if __name__ == '__main__':
    main()
