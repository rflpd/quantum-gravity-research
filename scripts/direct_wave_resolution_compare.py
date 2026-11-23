"""Compare the fixed early diagnostic at two simulation resolutions."""
import hashlib
import json
from pathlib import Path


def main():
    sources = {
        'high': Path('data/derived/direct-wave-pair-boundary-v1/report.json'),
        'low': Path('data/derived/direct-wave-resolution-filter-v1/report.json'),
        'high_decode': Path('data/derived/direct-wave-decoded-v1/report.json'),
        'low_decode': Path('data/derived/direct-wave-resolution-decoded-v1/report.json'),
    }
    records = {k: json.loads(p.read_text()) for k, p in sources.items()}
    rows = []
    for sim in ('0305', '0178'):
        row = dict(sim=sim)
        for level in ('high', 'low'):
            candidates = [r for r in records[level] if r['sim'] == sim
                          and (r['dt'], r['padding'], r['taper'], r['end'])
                          == (.05, 819.2, 40, 140)]
            assert len(candidates) == 1
            record = candidates[0]
            window = next(w for w in record['windows']
                          if (w['start'], w['stop']) == (-20, -10))
            decode = next(r for r in records[level+'_decode']['results'] if r['sim'] == sim)
            row[level] = dict(mass=record['mass'], spin=record['spin'],
                              peak=decode['full_norm_peak_time'],
                              frequency_ratio=window['frequency_ratio_quantiles'][1],
                              damping_ratio=window['damping_ratio_quantiles'][1])
        row['low_minus_high'] = {key: row['low'][key]-row['high'][key]
                                 for key in row['high']}
        rows.append(row)
    out = Path('data/derived/direct-wave-resolution-comparison-v1')
    out.mkdir(exist_ok=False)
    report = dict(results=rows,
                  inputs={k: dict(path=str(p), sha256=hashlib.sha256(p.read_bytes()).hexdigest())
                          for k, p in sources.items()},
                  scope='Two-level sensitivity, not convergence order or observational evidence')
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
