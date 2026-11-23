"""Synthetic compact startup differences through the saved rational response."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import betainc, roots_legendre


def drive(t, duration):
    return (betainc(4,4,np.clip(t/duration,0,1))-
            betainc(4,4,np.clip(t/60,0,1)))*np.exp(-.3j*t)


def endpoint_state(poles, residues, duration, order):
    nodes,weights = roots_legendre(order)
    state = np.zeros(len(poles),complex)
    for left,right in zip((0,30,60),(30,60,90)):
        t = (left+right)/2+(right-left)*nodes/2
        kernel = -1j*residues[:,None]*np.exp(-1j*poles[:,None]*(90-t))
        state += np.sum(kernel*drive(t,duration)*weights*(right-left)/2,axis=1)
    return state


def main():
    out = Path('data/derived/direct-wave-response-memory-v1')
    out.mkdir(exist_ok=False)
    source = Path('data/derived/direct-wave-response-table-v1/report.json')
    table = json.loads(source.read_text())
    poles = np.array([complex(*r['values'][:2]) for r in table['rows']])
    residues = np.array([complex(*r) for r in table['reconstructed_residues']])
    assert np.all(poles.imag<0)
    time = np.linspace(90,390,3001)
    rows = []
    for duration in (30,90):
        a,b = [endpoint_state(poles,residues,duration,n) for n in (64,128)]
        solution = solve_ivp(lambda t,z:-1j*poles*z-1j*residues*drive(t,duration),
                            (0,90),np.zeros(len(poles),complex),method='DOP853',
                            rtol=1e-11,atol=1e-14,max_step=.1)
        assert solution.success
        relative = np.linalg.norm(solution.y[:,-1]-b)/np.linalg.norm(b)
        refinement = np.linalg.norm(a-b)/np.linalg.norm(b)
        assert relative<1e-8 and refinement<1e-10
        states = b[:,None]*np.exp(-1j*poles[:,None]*(time-90))
        response = np.sum(states,axis=0)
        bound = np.sum(abs(states),axis=0)
        assert np.all(abs(response)<=bound*(1+1e-14))
        threshold = 1e-6*bound[0]
        crossing = np.flatnonzero(bound<=threshold)
        path = out/f'case_{duration}.npz'
        np.savez(path,time=time,response=response,envelope=bound,endpoint_modes=b,poles=poles,residues=residues)
        rows.append(dict(duration=duration,carrier=.3,reference_duration=60,
            endpoint_response=[float(sum(b).real),float(sum(b).imag)],
            ode_relative=relative,quadrature_relative=refinement,
            envelope_at90=float(bound[0]),response_at90=float(abs(response[0])),
            envelope_fraction_at120=float(bound[300]/bound[0]),
            envelope_fraction_at180=float(bound[900]/bound[0]),
            first_time_envelope_below_millionth=float(time[crossing[0]]) if len(crossing) else None,
            arrays=str(path),arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    report = dict(rows=rows,scope='Synthetic compact drive; rounded rational response; not physical plunge or observed signal',
        convention='G=sum g/(omega-p); inverse exp(-i omega u)/(2pi), causal kernel -i sum g exp(-i p u)',
        slowest_damping=float(min(-poles.imag)),
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),source]})
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2),flush=True)


if __name__=='__main__':
    main()
