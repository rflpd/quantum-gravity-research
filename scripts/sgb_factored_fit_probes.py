"""Fresh high-precision raw equation probes for old and factored degree26 fits."""
import argparse
import hashlib
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from sgb_factored_infinity import jets
from sgb_spectral_precision_audit import spectral_jets
from sgb_rotating_pilot import local_maps,INPUT as SCALAR
from sgb_kerr_source import metric_function
from sgb_source_precision_audit import source_at
from sgb_operator_precision_audit import mp_ricci
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
FIT = ROOT/'data/derived/sgb-factored-fit-v1/report.json'
OLD = ROOT/'data/derived/sgb-covered-radial-sequence-v1/degree-26.json'


def compute(digits):
    parameters = json.loads(FIT.read_text())['rows'][0]['parameters']
    old = np.array(json.loads(OLD.read_text())['rows'][0]['coefficients']).reshape(4,27,16)
    scalar = next(r for r in json.loads(SCALAR.read_text())['results'] if r['a']==.85)
    ells = sorted(map(int,scalar['coefficients128']))
    sc = np.array([scalar['coefficients128'][str(ell)] for ell in ells]).T
    fn = metric_function()
    mapping,_ = local_maps()
    rows = []
    with mp.workdps(digits):
        a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
        for xs in ('.03','.003','.0003','.239','.769','.9993'):
            for us in ('.9346353082573287','.997'):
                x,u = mp.mpf(xs),mp.mpf(us)
                r = p/x
                bg = list(map(mp.mpf,fn(a,r,u)))
                matrix = np.asarray(mapping(a,r,u),dtype=object)
                source,_,_ = source_at(fn,a,r,u,spectral_jets(sc,ells,x,u,p))
                scale = frame_scale(np.array([[float(x),float(u)]]),4,float(p))[0]
                row = dict(x=float(x),u=float(u))
                inputs = dict(old=[v for f in old for v in spectral_jets(f,range(0,31,2),x,u,p)],factored=jets(parameters,26,30,x,u,p))
                for name,values in inputs.items():
                    h = [mp.fsum(mp.mpf(matrix[k,t])*values[t] for t in range(24)) for k in range(112)]
                    step = mp.power(10,-digits//2)
                    ricci = mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                    residual = [(mp.im(ricci[b,c])/step-source[b,c])*mp.mpf(float(w)) for (b,c),w in zip(COMPONENTS,scale)]
                    row[name+'_vector'] = [mp.nstr(v,40) for v in residual]
                    row[name+'_max'] = float(max(abs(v) for v in residual))
                rows.append(row)
                print(f'{digits} digits x={xs} u={us} done',flush=True)
    paths = [Path(__file__),FIT,OLD,SCALAR]+[ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_infinity','sgb_spectral_precision_audit','sgb_rotating_pilot',
              'sgb_kerr_source','sgb_source_precision_audit','sgb_operator_precision_audit','sgb_rotating_decay_weights','sgb_rotating_fit_diagnostics','sgb_rotating_clustered')]
    return dict(digits=digits,rows=rows,hashes={str(v.relative_to(ROOT)):hashlib.sha256(v.read_bytes()).hexdigest() for v in paths},
                scope='Twelve prescribed fresh probes; raw fits without horizon corrections in both arms. frame_r4 not invariant or true-horizon tetrad. Not convergence.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--digits',type=int,choices=(90,110),default=90)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = compute(args.digits)
    out = FIT.parent/f'probes-{args.digits}.json'
    if args.verify:
        compare(json.loads(out.read_text()),report)
        print('Fresh probe replay passed')
    else:
        with out.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
