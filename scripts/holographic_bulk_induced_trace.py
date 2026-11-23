"""Off-shell nonzero-induced-curvature DN response from a finite metric BVP."""
import argparse
import json

import numpy as np
from scipy.integrate import solve_bvp, quad

from holographic_bulk_normal_jet import scaled_e1
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-induced-trace-v1/report.json'


def coefficient(r,t,beta=2.,wall=.08,endpoint=True):
    q = r+t+beta
    return 2*r*t/q+(beta*scaled_e1(q*wall) if beta else 0.)-(r+t if endpoint else 0.)


def operators(n,qy):
    k = np.fft.fftfreq(n,1/n)
    transform = np.fft.fft(np.eye(n),axis=0)
    d2 = np.fft.ifft(-k[:,None]**2*transform,axis=0).real
    dn = np.fft.ifft(np.sqrt(k[:,None]**2+qy*qy)*transform,axis=0).real
    return k,d2,dn


def solve(n,epsilon,length=18.,beta=2.,wall=.08,qy=.7):
    x = 2*np.pi*np.arange(n)/n
    omega = np.cos(x)
    f = .2+np.cos(x)+.3*np.cos(2*x)
    k,d2,dn = operators(n,qy)
    grid = np.unique(np.r_[np.linspace(0,2,150),np.linspace(0,length,200)])

    def ode(s,u):
        sigma = epsilon*omega[:,None]*np.exp(-beta*s)
        sz = -beta*sigma
        return np.vstack((u[n:],-2*sz*u[n:]-np.exp(-2*sigma)*(d2@u[:n]-qy*qy*u[:n])
                          -sz*u[:n]/(wall+s)))

    data = np.exp(-epsilon*omega)*f

    def bc(left,right):
        return np.r_[left[:n]-data,right[n:]+dn@right[:n]]

    modes = np.fft.fft(data)[:,None]*np.exp(-np.sqrt(k*k+qy*qy)[:,None]*grid)
    guess = np.vstack((np.fft.ifft(modes,axis=0).real,
                       np.fft.ifft(-np.sqrt(k*k+qy*qy)[:,None]*modes,axis=0).real))
    sol = solve_bvp(ode,bc,grid,guess,tol=1e-9,max_nodes=12000)
    if not sol.success:
        raise RuntimeError(sol.message)
    result = -np.exp(epsilon*omega)*sol.y[n:,0]
    return np.fft.fft(result)/n,int(sol.x.size)


def predicted(n,endpoint=True,qy=.7):
    x = 2*np.pi*np.arange(n)/n
    f = .2+np.cos(x)+.3*np.cos(2*x)
    modes = np.fft.fft(f)/n
    k = np.fft.fftfreq(n,1/n)
    result = np.zeros(n,dtype=complex)
    for i,ki in enumerate(k):
        for j,kj in enumerate(k):
            if abs(ki-kj)==1:
                result[i] += .5*coefficient(np.hypot(ki,qy),np.hypot(kj,qy),endpoint=endpoint)*modes[j]
    return result


def projected(values):
    k = np.fft.fftfreq(len(values),1/len(values))
    return np.array([values[np.where(k==j)[0][0]] for j in range(-3,4)])


def derivative(n,step,length=18.):
    low,nl = solve(n,-step,length)
    high,nh = solve(n,step,length)
    return projected((high-low)/(2*step)),[nl,nh]


def make_report():
    rows = []
    expected = projected(predicted(13))
    scale = max(1.,float(np.linalg.norm(expected)))
    vectors = {}
    for n in (9,13):
        for step in (.001,.0005):
            value,nodes = derivative(n,step)
            vectors[n,step] = value
            rows.append(dict(n=n,step=step,real=value.real.tolist(),imag=value.imag.tolist(),
                             nodes=nodes,error=float(np.linalg.norm(value-expected)/scale),solver_success=True))
    longer,nodes = derivative(9,.0005,length=24.)
    grid_error = float(np.linalg.norm(vectors[9,.0005]-vectors[13,.0005])/scale)
    length_error = float(np.linalg.norm(longer-vectors[9,.0005])/scale)
    omission = float(np.linalg.norm(projected(predicted(13,endpoint=False))-expected)/scale)
    integrals = []
    for r,t in ((.7,1.2),(1.3,2.1),(3.,4.)):
        direct = quad(lambda s:np.exp(-(r+t+2)*s)*(2*r*t+2/(.08+s)),0,np.inf,
                      epsabs=1e-12,epsrel=1e-12)[0]-r-t
        integrals.append(dict(r=r,t=t,direct=float(direct),closed=float(coefficient(r,t)),
                              error=float(abs(direct-coefficient(r,t)))))
    uniform_errors = [abs(coefficient(r,t,beta=0)+(r*r+t*t)/(r+t))
                      for r,t in ((.7,1.2),(1.3,2.1),(3.,4.))]
    gates = dict(bvp_derivative=max(r['error'] for r in rows)<5e-6,
                 grid_refinement=grid_error<5e-6,length_refinement=length_error<5e-6,
                 endpoint_omission=omission>.1,radial_integral=max(r['error'] for r in integrals)<1e-10,
                 product_limit=max(uniform_errors)<1e-12)
    paths = ['scripts/holographic_bulk_induced_trace.py','tests/test_holographic_bulk_induced_trace.py',
             'docs/holographic_bulk_induced_trace_protocol_20261013.md','scripts/holographic_bulk_normal_jet.py']
    return dict(rows=rows,expected_real=expected.real.tolist(),integrals=integrals,
                grid_error=grid_error,length_error=length_error,longer_nodes=nodes,omission=omission,
                gates={k:bool(v) for k,v in gates.items()},all_gates_pass=bool(all(gates.values())),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Nonzero induced-curvature DN direction only; full weak functional incomplete.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full induced trace replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')


if __name__ == '__main__':
    main()
