"""Analytic six-column noise tangent with independent sampled differentiation."""
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from pulsar_sep_stage import ROOT, digest
from pulsar_sep_noise_replay import read_capture, hexmp, CAPTURE

OUT = ROOT/'data/derived/pulsar-sep-noise-derivatives-v1'
PROTOCOL = ROOT/'docs/pulsar_sep_noise_derivative_protocol_20260925.md'
INDICES = (0,1,2,4,6,7)


def delay_mp(t,q):
    phases = [q[2],q[4],q[6],mp.mpf(0)]
    return q[1]*mp.fsum(mp.sin(k*q[0]*t+phases[k-1])/mp.power(k,q[7]) for k in range(1,5))/(86400*10**6)


def delay_jacobian(t,q):
    k = np.arange(1,5,dtype=np.longdouble)
    angles = t[:,None]*k*q[0]+np.array([q[2],q[4],q[6],0],dtype=np.longdouble)
    factors = k**(-q[7])
    sine, cosine = np.sin(angles), np.cos(angles)
    return np.column_stack((q[1]*np.sum(factors*cosine*k*t[:,None],axis=1),
                            np.sum(factors*sine,axis=1),
                            q[1]*cosine[:,0], q[1]*factors[1]*cosine[:,1],
                            q[1]*factors[2]*cosine[:,2],
                            -q[1]*np.sum(factors*np.log(k)*sine,axis=1)))/(86400*10**6)


def calculate():
    with mp.workdps(80):
        header,q,before,after = read_capture('zero')
        native = [r.split('\t') for r in (CAPTURE/'zero/native.tsv').read_text().splitlines()]
        names = ['quadrupole'+str(i+1) for i in INDICES]
        scales = [hexmp(next(r[4] for r in native if r[2]==name)) for name in names]
        convert = lambda xs: np.array([str(x) for x in xs],dtype=np.longdouble)
        times = convert([r[1] for r in before])
        toes = convert([r[0] for r in after])
        weights = convert([r[2] for r in after])
        errors = convert([r[3] for r in after])
        tref,f,f1,dop,phase0,period = convert(header)
        dt = -delay_jacobian(times,convert(q))*convert(scales)
        raw = period*((f/dop+f1*(toes-tref)/dop**2)[:,None]*dt-(f/dop+f1*(toes[0]-tref))*dt[0])
        centered = raw-np.sum(weights[:,None]*raw,axis=0)
        sample = np.linspace(0,len(toes)-1,17,dtype=int)
        checks=[]
        for row in sample:
            for column,index in enumerate(INDICES):
                def scalar(shift):
                    changed=q.copy()
                    changed[index]+=scales[column]*shift
                    t=after[row][0]+delay_mp(before[row][1],q)-delay_mp(before[row][1],changed)-header[0]
                    t0=after[0][0]+delay_mp(before[0][1],q)-delay_mp(before[0][1],changed)-header[0]
                    f,f1,dop,offset,period=header[1:]
                    return (f/dop*t+mp.mpf('.5')*f1*t*t/dop**2
                            -(f/dop*t0+mp.mpf('.5')*f1/dop*dop*t0*t0+offset))*period
                independent=mp.diff(scalar,mp.mpf(0))
                relative=abs(mp.mpf(str(raw[row,column]))-independent)/max(1,abs(independent))
                checks.append(dict(row=int(row),parameter=names[column],scaled_absolute_error=float(relative)))
        maximum=max(r['scaled_absolute_error'] for r in checks)
        return centered, dict(status='LOCAL_ANALYTIC_CHECK_PASSED' if maximum<=1e-12 else 'FAILED',
            parameters=names,checks=checks,max_scaled_absolute_error=maximum,
            centered_whitened_column_norms=[float(x) for x in np.linalg.norm(centered/errors[:,None],axis=0)],
            weight_sum=str(mp.fsum(r[2] for r in after)),full_nuisance_qualification=False,
            mpmath_version=mp.__version__,numpy_version=np.__version__)


if __name__=='__main__':
    if OUT.exists():
        raise FileExistsError('Preserve derivative check')
    receipt=json.loads((CAPTURE/'checks.json').read_text())
    if receipt['status']!='CAPTURED_IDENTICAL':
        raise ValueError('Invalid capture')
    for name,sha in receipt['outputs'].items():
        if digest(CAPTURE/name)!=sha:
            raise ValueError('Capture changed')
    vectors,result=calculate()
    OUT.mkdir()
    (OUT/'protocol.md').write_bytes(PROTOCOL.read_bytes())
    np.savez_compressed(OUT/'derivatives_us.npz',derivatives=np.asarray(vectors,dtype=np.float64))
    result['hashes']={str(p.relative_to(ROOT)):digest(p) for p in (Path(__file__),PROTOCOL,CAPTURE/'checks.json',ROOT/'scripts/pulsar_sep_noise_replay.py')}
    result['outputs']={p.name:digest(p) for p in OUT.iterdir()}
    (OUT/'checks.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(result['status'],result['max_scaled_absolute_error'],result['centered_whitened_column_norms'])
