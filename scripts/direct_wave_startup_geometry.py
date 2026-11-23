"""Startup comparison in Mino time, avoiding inversion of r at its turning point."""
import hashlib
import json
from pathlib import Path
import sys
import warnings

import mpmath as mp
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre

from direct_wave_generic_plunge import geometry
from direct_wave_quadrature_track import QuadratureTrack


def main():
    raw = Path('data/raw/direct-wave-kerrgeopy-runtime-v1')
    receipt_path = raw/'receipts.json'
    receipt = json.loads(receipt_path.read_text())
    assert receipt['commit']=='58dac1d06edaeb6774d8e0775ead2b34bae573e1'
    for row in receipt['receipts']:
        assert hashlib.sha256((raw/row['path']).read_bytes()).hexdigest()==row['sha256']
    sys.path.insert(0,str((raw/'package').resolve()))
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    out = Path('data/derived/direct-wave-startup-geometry-v1')
    out.mkdir(exist_ok=False)
    yend = np.sqrt(np.log(c['distance']/(3.5-c['rp'])))
    track = QuadratureTrack(c,yend+.01,.005,32)
    mp.mp.dps = 70

    def mino_of_y(y, order):
        nodes,weights = roots_legendre(order)
        points = y*(nodes+1)/2
        radii = geometry(points,c)[0]
        return float(y/2*np.sum(weights*track.rates(points)[2]/radii**2))

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        import kerrgeopy
        from kerrgeopy.plunge import plunging_trajectory
        from kerrgeopy.frequencies import plunging_mino_frequencies
        assert Path(kerrgeopy.__file__).resolve().is_relative_to((raw/'package').resolve())
        ur,_ = plunging_mino_frequencies(c['spin'],c['energy'],c['angular'],0.)
        t,r,theta,phi = plunging_trajectory(c['spin'],c['energy'],c['angular'],0.,
                                           initial_phases=(0,np.pi,0,0))
        independent_end = brentq(lambda z:r(z)-3.5,0,np.pi/ur,xtol=5e-15,rtol=1e-14)
        local_end = mino_of_y(yend,64)
        # Use the local r=3.5 endpoint. Its independent radius is checked, not fitted.
        nodes,weights,orders = [],[],[]
        for order in (32,64):
            xx,ww = roots_legendre(order)
            nodes.extend(local_end*(xx+1)/2)
            weights.extend(local_end*ww/2)
            orders.extend([order]*order)
        nodes = np.array(nodes)
        ys = np.array([brentq(lambda y:mino_of_y(y,64)-z,0,yend,
                             xtol=5e-15,rtol=1e-14) for z in nodes])
        rl = geometry(ys,c)[0]
        tl,pl,_ = track.sol(ys)
        ri,ti,pi = np.asarray(r(nodes)),np.asarray(t(nodes)),np.asarray(phi(nodes))
        initial = dict(local_radius=c['rt'],independent_radius=float(r(0)),
                       independent_time=float(t(0)),independent_phi=float(phi(0)))
        errors = dict(radius=float(max(abs(rl-ri))),time=float(max(abs(tl-ti))),
                      phi=float(max(abs(pl-pi))),theta=float(max(abs(np.asarray(theta(nodes))-np.pi/2))),
                      mino_quadrature=abs(mino_of_y(yend,32)-local_end),
                      endpoint_mino=abs(independent_end-local_end),
                      endpoint_radius=abs(float(r(local_end))-3.5))
        a,e,l = [mp.mpf(c[k]) for k in ('spin','energy','angular')]
        def potential(radius):
            rr = mp.mpf(float(radius))
            return (e*(rr*rr+a*a)-a*l)**2-(rr*rr-2*rr+a*a)*(rr*rr+(l-a*e)**2)
        potentials = {name:[float(potential(radius)) for radius in radii]
                      for name,radii in (('local',rl),('independent',ri))}
        # Report the ill-conditioned fixed-radius comparison separately.
        same_radius_y = np.sqrt(np.log(c['distance']/(ri-c['rp'])))
        same_radius = track.sol(same_radius_y)
        fixed_radius_errors = dict(time=float(max(abs(same_radius[0]-ti))),
                                   phi=float(max(abs(same_radius[1]-pi))))
    np.savez(out/'nodes.npz',mino=nodes,weights=weights,orders=orders,
             y=ys,local_radii=rl,radii=ri,local_times=tl,times=ti,local_phases=pl,phases=pi)
    np.savetxt(out/'radii.txt',ri,fmt='%.17g')
    thresholds = dict(radius=1e-10,time=1e-7,phi=1e-8,theta=1e-12,
                      mino_quadrature=1e-12,endpoint_mino=1e-10,endpoint_radius=1e-10)
    passed = all(np.isfinite(v) and v<thresholds[k] for k,v in errors.items())
    passed = passed and all(min(v)>0 for v in potentials.values())
    paths = [Path(__file__),cpath,receipt_path,out/'nodes.npz',out/'radii.txt',
             Path('scripts/direct_wave_quadrature_track.py'),Path('scripts/direct_wave_generic_plunge.py')]
    report = dict(initial=initial,errors=errors,thresholds=thresholds,gate_pass=bool(passed),
                  mino_end=local_end,independent_mino_end=independent_end,
                  endpoint_time=float(t(local_end)),node_count=len(nodes),orders=[32,64],
                  minimum_potential={key:min(v) for key,v in potentials.items()},
                  fixed_radius_diagnostic=fixed_radius_errors,
                  warnings=[str(w.message) for w in caught],
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Startup trajectory and domain gate in regular Mino time. Endpoint root mismatch recorded; no radial sampling or source integral yet.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__ == '__main__':
    main()
