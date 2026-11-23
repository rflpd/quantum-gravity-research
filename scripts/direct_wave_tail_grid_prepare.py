"""Resolved tail grid with a separately integrated log-gap geodesic."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre

from direct_wave_isem_grid_compare_v2 import verify
from direct_wave_quadrature_track import QuadratureTrack


def main():
    support_path = Path('data/derived/direct-wave-tail-support-pilot-v1/report.json')
    support = verify(support_path)
    pilot_path = Path('data/derived/direct-wave-tail-loggap-track-v1/report.json')
    pilot = verify(pilot_path)
    assert pilot['gate_pass']
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    lower,upper = np.log(support['production_convention_cutoff_gap']),np.log(1e-5)
    edges = np.linspace(lower,upper,21)
    us,weights,orders = [],[],[]
    for order in (16,32):
        x,w = roots_legendre(order)
        for left,right in zip(edges[:-1],edges[1:]):
            us.extend((left+right)/2+(right-left)*x/2)
            weights.extend((right-left)*w/2)
            orders.extend([order]*order)
    us,weights,orders = np.array(us),np.array(weights),np.array(orders)
    gaps = np.exp(us)
    a,e,l = [c[k] for k in ('spin','energy','angular')]
    root = np.sqrt(1-a*a)
    b = l-a*e
    def rates(u,state):
        gap = np.exp(u)
        r = 1+root+gap
        delta = gap*(2*root+gap)
        p = e*(r*r+a*a)-a*l
        potential = p*p-delta*(r*r+b*b)
        assert potential>0
        return -np.array([gap*a*b+(r*r+a*a)*p/(2*root+gap),
                          gap*b+a*p/(2*root+gap)])/np.sqrt(potential)
    tracks = [solve_ivp(rates,(upper,lower),pilot['anchor_time_phi'],method='DOP853',
                        rtol=tol,atol=tol,max_step=step,dense_output=True)
              for step,tol in ((.1,1e-11),(.05,1e-12))]
    assert all(t.success for t in tracks)
    independent = tracks[-1].sol(us)
    change = np.max(abs(independent-tracks[0].sol(us)),axis=1)
    pilot_us = np.log(np.array([r['gap'] for r in pilot['rows']]))
    expected = np.array(pilot['high_precision_increments'],float).T+np.array(pilot['anchor_time_phi'])[:,None]
    pilot_error = np.max(abs(tracks[-1].sol(pilot_us)-expected),axis=1)
    y = np.sqrt(np.log(c['distance']/gaps))
    local = QuadratureTrack(c,float(max(y))+.01,.0025,48).sol(y)[:2]
    difference = np.max(abs(independent-local),axis=1)
    jacobian = -np.array([rates(u,None)[0] for u in us])
    star = c['rp']+gaps+c['rp']/root*np.log(gaps/2)-(2-c['rp'])/root*np.log((2*root+gaps)/2)
    gate = all(v[0]<1e-7 and v[1]<1e-8 for v in (change,pilot_error,difference))
    out = Path('data/derived/direct-wave-tail-grid-input-v1')
    out.mkdir(exist_ok=False)
    np.savez(out/'nodes.npz',gaps=gaps,weights=weights,orders=orders,independent=independent,
             local=local,jacobian=jacobian,rstar=star,y=y)
    np.savetxt(out/'gaps.txt',gaps,fmt='%.17g')
    paths = [Path(__file__),support_path,pilot_path,cpath,out/'nodes.npz',out/'gaps.txt',
             Path('scripts/direct_wave_quadrature_track.py'),Path('scripts/direct_wave_isem_grid_compare_v2.py')]
    report = dict(nodes=len(gaps),panels=20,orders=[16,32],log_edges=edges.tolist(),
                  track_refinement_change=change.tolist(),high_precision_pilot_errors=pilot_error.tolist(),
                  local_coordinate_errors=difference.tolist(),gate_pass=bool(gate),
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Independent unfactored log-gap geodesic DOP853 at two resolutions, checked against 60/90digit pilot, common independent anchor; no tail source integration yet.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__ == '__main__':
    main()
