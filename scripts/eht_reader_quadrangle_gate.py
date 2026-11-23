"""Cross-check EHT reader and inventory raw simultaneous polarization cycles."""
from contextlib import redirect_stdout
import hashlib
import importlib.metadata
import io
import itertools
import json
from pathlib import Path
import warnings

import numpy as np
from astropy.io import fits
import ehtim
import ehtim.io.load


def records(times, a, b, vis, sigma):
    result = {}
    for t, first, second, v, s in zip(times, a, b, vis, sigma):
        if not (np.isfinite(v).all() and np.isfinite(s).all() and (s > 0).all()):
            continue
        if first > second:
            first, second = second, first
            v, s = v[[0, 1, 3, 2]].conj(), s[[0, 1, 3, 2]]
        key = (int(round(t * 100)), first, second)
        if key in result:
            raise ValueError('Duplicate baseline/time after 0.01-second rounding')
        result[key] = (v, s)
    return result


def cycles(times, a, b, widths=(0.01, 0.1, 1.0)):
    results = []
    for width in widths:
        groups = {}
        for t, first, second in zip(times, a, b):
            groups.setdefault(int(round(t/width)), []).append((t, first, second))
        count, active, max_spread = 0, 0, 0.0
        for group in groups.values():
            edges = {tuple(sorted((a, b))) for _, a, b in group}
            vertices = sorted({a for e in edges for a in e})
            n = 0
            for va, vb, vc, vd in itertools.combinations(vertices, 4):
                for order in [(va,vb,vc,vd), (va,vb,vd,vc), (va,vc,vb,vd)]:
                    if all(tuple(sorted(e)) in edges for e in
                           zip(order, order[1:]+order[:1])):
                        n += 1
            if n:
                active += 1
                count += n
                max_spread = max(max_spread, np.ptp([g[0] for g in group]))
        results.append(dict(rounding_seconds=width, four_edge_cycles=count,
                            time_groups_with_cycles=active,
                            max_group_time_spread_seconds=float(max_spread)))
    return results


def main():
    out = Path('data/derived/eht-reader-quadrangle-v2')
    out.mkdir(exist_ok=False)
    root = Path('data/raw/eht-visibilities-v1')
    sources = json.loads((root/'receipts.json').read_text())['sources']
    reports = []
    for source in sources:
        path = root/source['name']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == source['sha256']
        log = io.StringIO()
        with warnings.catch_warnings(record=True) as caught, redirect_stdout(log):
            warnings.simplefilter('always')
            obs = ehtim.obsdata.load_uvfits(str(path), polrep='circ')
        (out/(source['name']+'.log')).write_text(log.getvalue()+'\n'+
            '\n'.join(str(w.message) for w in caught))
        with fits.open(path) as hdus:
            d = hdus[0].data
            h = hdus[0].header
            assert h['CRVAL3'] == -1 and h['CDELT3'] == -1 and h['CRPIX3'] == 1
            x = d.data.reshape(len(d), 4, 3)
            vis = x[:, :, 0] + 1j*x[:, :, 1]
            good = np.isfinite(x).all(axis=(1, 2)) & (x[:, :, 2] > 0).all(axis=1)
            times = (d.par('DATE') - 2400000.5 - obs.mjd)*86400
            table = hdus['AIPS AN'].data
            names = dict(zip(table['NOSTA'], table['ANNAME']))
            bl = d.par('BASELINE').astype(int)
            a = np.array([names[v//256] for v in bl])
            b = np.array([names[v%256] for v in bl])
            raw = records(times[good], a[good], b[good], vis[good], 1/np.sqrt(x[good,:,2]))
            used = sorted(set(a) | set(b))
            snr = np.abs(vis[good,2:])*np.sqrt(x[good,2:,2])
            row = dict(name=source['name'], raw_rows=len(d), reader_rows=len(obs.data),
                       all_four_valid_raw_rows=int(good.sum()), stations_used=used,
                       unused_station_entries=sorted(set(names.values())-set(used)),
                       raw_reference_hz=float(h['CRVAL4']), reader_reference_hz=float(obs.rf),
                       fq_table=str(hdus['AIPS FQ'].data),
                       cross_hand_amplitude_over_sigma_quantiles=np.quantile(snr, [.1,.5,.9]).tolist(),
                       cross_hand_both_over_3=int((snr>3).all(axis=1).sum()),
                       cycles=cycles(times[good], a[good], b[good]))
        od = obs.data
        loaded = records(od['time']*3600, od['t1'], od['t2'],
            np.column_stack([od[p+'vis'] for p in ('rr','ll','rl','lr')]),
            np.column_stack([od[p+'sigma'] for p in ('rr','ll','rl','lr')]))
        row['key_sets_equal'] = set(raw) == set(loaded)
        common = set(raw) & set(loaded)
        row['matched_rows'] = len(common)
        row['max_visibility_absolute_difference_jy'] = float(max(
            np.max(np.abs(raw[k][0]-loaded[k][0])) for k in common))
        row['max_sigma_absolute_difference_jy'] = float(max(
            np.max(np.abs(raw[k][1]-loaded[k][1])) for k in common))
        reports.append(row)
        print(json.dumps(row), flush=True)
    (out/'report.json').write_text(json.dumps(dict(files=reports,
        versions={p: importlib.metadata.version(p) for p in ('ehtim','numpy','astropy','scipy')},
        reader_source_sha256=hashlib.sha256(Path(ehtim.io.load.__file__).read_bytes()).hexdigest(),
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        caveats=['Both readers use Astropy, so this is not an independent FITS parser.',
                 'Cycles share baselines and are not independent observations.',
                 'Rounded time coincidences do not prove overlapping integrations.',
                 'Amplitude/sigma is noise-biased at low SNR; no detection claimed.',
                 'Calibration variants must not be pooled.']), indent=2)+'\n')


if __name__ == '__main__':
    main()
