"""Residual localization and basis-specific tails for the frozen radial fits."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from sgb_factored_infinity import layout
from sgb_rotating_fit_diagnostics import COMPONENTS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-resolution-structure-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    rows,paths = [],[Path(__file__),ROOT/'scripts/sgb_factored_infinity.py',ROOT/'scripts/sgb_rotating_fit_diagnostics.py']
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    for n in (22,26,30):
        fit = ROOT/(f'data/derived/sgb-split-radial-fit-v1/degree-{n}' if n!=26 else 'data/derived/sgb-split-design-fit-v2')
        design = ROOT/(f'data/derived/sgb-split-radial-design-v1/degree-{n}' if n!=26 else 'data/derived/sgb-split-design-v1')
        metadata = json.loads((fit/'report.json').read_text())
        for name,value in metadata['hashes'].items():
            assert digest(ROOT/name)==value
        assert json.loads((fit/'replay.json').read_text())['passed']
        data = np.load(design/'design.npz')
        solution = np.load(fit/'solve.npz')['solution'].astype(np.longdouble)
        residual = (data['design'].astype(np.longdouble)@solution-data['rhs'].astype(np.longdouble)).reshape(-1,8)
        physical = residual*data['norms'].astype(np.longdouble)[None,:]
        components = []
        for k,pair in enumerate(COMPONENTS):
            index = int(np.argmax(abs(physical[:,k])))
            components.append(dict(component=list(pair),normalized_max=float(np.max(abs(residual[:,k]))),
                                   scaled_max=float(np.max(abs(physical[:,k]))),index=index,
                                   point=data['points'][index].tolist()))
        regions = []
        for name,start,stop in (('original',0,1728),('radial_added',1728,1836),('axis_added',1836,1989)):
            regions.append(dict(name=name,count=stop-start,scaled_max=float(np.max(abs(physical[start:stop]))),
                                normalized_l2=float(np.sqrt(np.sum(residual[start:stop]**2,dtype=np.longdouble)))))
        blocks = []
        with mp.workdps(90):
            parameters = list(map(mp.mpf,metadata['rows'][0]['parameters']))
            offset = 1
            for name,(nr,na) in zip(('A','B','C','E'),layout(n,30)):
                values = [parameters[offset+i*na:offset+(i+1)*na] for i in range(nr)]
                radial = [mp.fsum(abs(v) for v in row) for row in values]
                angular = [mp.fsum(abs(values[i][j]) for i in range(nr)) for j in range(na)]
                total = mp.fsum(radial)
                blocks.append(dict(block=name,shape=[nr,na],
                                   radial_l1=[mp.nstr(v,30) for v in radial],angular_l1=[mp.nstr(v,30) for v in angular],
                                   radial_last3_fraction=mp.nstr(mp.fsum(radial[-3:])/total,30) if total else '0',
                                   angular_last3_fraction=mp.nstr(mp.fsum(angular[-3:])/total,30) if total else '0'))
                offset += nr*na
            assert offset==len(parameters)
        rows.append(dict(n=n,components=components,regions=regions,blocks=blocks))
        paths += [fit/'report.json',fit/'solve.npz',fit/'replay.json',design/'report.json',design/'design.npz']
    report = dict(rows=rows,hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='Frozen fitted binary64 normalized equations evaluated in extended precision. Scaled residuals restore component norms, not fresh physical operators. L1 coefficient tails of A/B/C/E are representation dependent, not invariant error bounds or proof of angular underresolution.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Resolution structure replay passed',flush=True)
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        path.write_text(json.dumps(report,indent=2)+'\n')
    for row in rows:
        print(json.dumps(dict(n=row['n'],regions=row['regions'],worst=max(row['components'],key=lambda r:r['scaled_max']),
                              tails=[{k:b[k] for k in ('block','radial_last3_fraction','angular_last3_fraction')} for b in row['blocks']]),indent=2),flush=True)


if __name__=='__main__':
    main()
