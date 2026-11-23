"""Node-parallel integration of the assembled covariant mixed current."""
import hashlib
import json
from multiprocessing import get_context
import shutil
import time

import mpmath as mp
from scripts import allfield_current_divergence as divergence
from scripts import allfield_mixed_current as mixed
from scripts.allfield_propertime import PANELS

ROOT = mixed.ROOT
DIRECTORY = ROOT/'data/derived/allfield-integrated-current-v1'
OUTPUT = DIRECTORY/'checks.json'
CHECKPOINT = DIRECTORY/'nodes.jsonl'
SETTINGS = ((8, 12, '.001', '5e-5'), (12, 12, '.001', '5e-5'),
            (12, 20, '.001', '5e-5'), (12, 20, '.0005', '2.5e-5'))


def tasks():
    result = []
    with mp.workdps(50):
        for case, (order, _, _, _) in enumerate(SETTINGS):
            intervals = list(zip(PANELS[:-1], PANELS[1:]))
            if case == 3:
                intervals.append(('60', '90'))
            for lo, hi in intervals:
                a, b = mp.mpf(lo), mp.mpf(hi)
                for node, weight in mixed.metric.jets.magnetic.gauss(order, 50):
                    result.append({'id': len(result), 'case': case, 'lo': lo, 'hi': hi,
                                   't': mp.nstr((a+b+(b-a)*node)/2, 50),
                                   'weight': mp.nstr((b-a)*weight/2, 50)})
    return result


def task(spec):
    start = time.monotonic()
    with mp.workdps(50):
        _, order, outer, inner = SETTINGS[spec['case']]
        time_value, outer, inner = mp.mpf(spec['t']), mp.mpf(outer), mp.mpf(inner)
        x = mp.mpf('.4')
        primitive = mixed.metric.background.primitive(mixed.metric.values(x, mp.mpf(1)))
        h, a = mixed.metric.background.tangent(x, True), mixed.metric.background.tangent(x, False)
        metric_values, em_values = {}, {}
        for sign in (-1, 1):
            point = mixed.metric.geometry.shift(primitive, a, sign*outer)
            metric_values[sign] = mixed.metric.metric_potential(point, h, time_value, inner, order)[1]
            point = mixed.metric.geometry.shift(primitive, h, sign*outer)
            em_values[sign] = mixed.em.em_potential(point, a, time_value, inner, order)
        dm = (metric_values[1]-metric_values[-1])/(2*outer)
        values = [(dm-(em_values[1][i]-em_values[-1][i])/(2*outer))*mp.exp(-time_value)/time_value**3
                  for i in (0, 1)]
        encoded = [[mp.nstr(v.real, 48), mp.nstr(v.imag, 48)] for v in values]
    return {'spec': spec, 'values': encoded, 'seconds': time.monotonic()-start}


def summarize(rows):
    with mp.workdps(50):
        integral = [[mp.mpc(0), mp.mpc(0)] for _ in SETTINGS]
        tail = [mp.mpc(0), mp.mpc(0)]
        for row in rows:
            spec = row['spec']
            target = tail if spec['lo'] == '60' else integral[spec['case']]
            for i in (0, 1):
                target[i] += mp.mpf(spec['weight'])*mp.mpc(*row['values'][i])
        fine = integral[-1][0]
        denom = max(1, abs(fine))
        errors = {'t_error': abs(integral[1][0]-integral[0][0])/denom,
                  'u_error': abs(integral[2][0]-integral[1][0])/denom,
                  'combined_step_error': abs(integral[3][0]-integral[2][0])/denom,
                  'tail_error': abs(tail[0])/denom, 'imaginary_error': abs(fine.imag)/denom,
                  'ordered_H_omission_error': abs(integral[3][1]-fine)/denom}
        passed = all(errors[k] < mp.mpf('1e-5') for k in ('t_error', 'u_error', 'combined_step_error'))
        passed = passed and errors['tail_error'] < mp.mpf('1e-16') and errors['imaginary_error'] < mp.mpf('1e-30')
        passed = passed and errors['ordered_H_omission_error'] > mp.mpf('1e-7')
        return {'integral': mp.nstr(fine, 40), 'estimates': [mp.nstr(v[0], 40) for v in integral],
                **{k: str(v) for k, v in errors.items()}, 'pass': bool(passed)}


def main():
    if OUTPUT.exists() or CHECKPOINT.exists():
        raise FileExistsError('Preserve existing output/checkpoint; no implicit restart')
    if shutil.disk_usage(ROOT).free < 100*1024**3:
        raise RuntimeError('100GiB reserve violated')
    prior = json.loads(divergence.OUTPUT.read_text())
    for name, expected in prior['hashes'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Prior source/input changed: {name}')
    if not prior['checks']['pass']:
        raise ValueError('Prior bulk check failed')
    paths = list(prior['hashes'])+['scripts/allfield_integrated_current.py',
            'docs/allfield_integrated_current_contract_20260924.md', str(divergence.OUTPUT.relative_to(ROOT))]
    hashes = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in paths}
    todo, rows = tasks(), []
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    with CHECKPOINT.open('x') as checkpoint, get_context('spawn').Pool(32) as pool:
        for row in pool.imap_unordered(task, todo):
            checkpoint.write(json.dumps(row)+'\n')
            checkpoint.flush()
            rows.append(row)
            if len(rows) % 16 == 0 or len(rows) == len(todo):
                print(f'Completed {len(rows)}/{len(todo)} nodes in {time.monotonic()-start:.1f}s', flush=True)
    rows.sort(key=lambda row: row['spec']['id'])
    payload = {'scope': 'Restricted Euclidean covariant integrated mixed current; not physical flux',
               'hashes': hashes, 'rows': rows, 'checks': summarize(rows), 'workers': 32,
               'seconds': time.monotonic()-start}
    with OUTPUT.open('x') as stream:
        json.dump(payload, stream, indent=2)
        stream.write('\n')
    print(json.dumps({k: payload[k] for k in ('checks', 'workers', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
