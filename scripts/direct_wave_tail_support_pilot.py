"""Audit window support and radius-based trajectory precision; no tail integral."""
import hashlib
import json
from pathlib import Path
import sys
import warnings

import mpmath as mp
import numpy as np
from scipy.optimize import brentq
from scipy.special import betainc

from direct_wave_quadrature_track import QuadratureTrack


def support(c, dps):
    with mp.workdps(dps):
        a = mp.mpf(c['spin'])
        root = mp.sqrt(1-a*a)
        rp,rm = 1+root,1-root
        def star(loggap):
            gap = mp.exp(loggap)
            return rp+gap+rp/root*mp.log(gap/2)-rm/root*mp.log((gap+2*root)/2)
        loggap = mp.findroot(lambda x:star(x)+75,(-40,-20))
        return dict(gap=mp.nstr(mp.exp(loggap),dps),log_gap=mp.nstr(loggap,dps),
                    rp=mp.nstr(rp,dps),residual=mp.nstr(abs(star(loggap)+75),dps))


def main():
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    raw = Path('data/raw/direct-wave-kerrgeopy-runtime-v1')
    receipt_path = raw/'receipts.json'
    receipt = json.loads(receipt_path.read_text())
    assert receipt['commit']=='58dac1d06edaeb6774d8e0775ead2b34bae573e1'
    for row in receipt['receipts']:
        assert hashlib.sha256((raw/row['path']).read_bytes()).hexdigest()==row['sha256']
    fine,coarse = support(c,120),support(c,80)
    with mp.workdps(120):
        support_change = float(abs(mp.mpf(fine['gap'])/mp.mpf(coarse['gap'])-1))
    assert support_change<1e-70
    root = np.sqrt(1-c['spin']**2)
    rp,rm = c['rp'],2-c['rp']
    def star(gap):
        return rp+gap+rp/root*np.log(gap/2)-rm/root*np.log((gap+2*root)/2)
    cutoff = np.exp(brentq(lambda x:star(np.exp(x))+75,-50,-10,xtol=1e-13))
    gaps = np.r_[10.**(-np.arange(5,14,dtype=float)),2*cutoff,cutoff]
    gaps = np.sort(gaps)[::-1]
    y = np.sqrt(np.log(c['distance']/gaps))
    local = QuadratureTrack(c,float(max(y))+.01,.005,32).sol(y)
    local_fine = QuadratureTrack(c,float(max(y))+.01,.0025,48).sol(y)
    local_change = np.max(abs(local-local_fine),axis=1)
    sys.path.insert(0,str((raw/'package').resolve()))
    import kerrgeopy
    from kerrgeopy.plunge import plunging_trajectory
    from kerrgeopy.frequencies import plunging_mino_frequencies
    assert Path(kerrgeopy.__file__).resolve().is_relative_to((raw/'package').resolve())
    ur,_ = plunging_mino_frequencies(c['spin'],c['energy'],c['angular'],0.)
    t,r,theta,phi = plunging_trajectory(c['spin'],c['energy'],c['angular'],0.,
                                     initial_phases=(0,np.pi,0,0))
    rows = []
    for i,gap in enumerate(gaps):
        radius = rp+gap
        reconstructed_gap = radius-rp
        rec = dict(gap=float(gap),radius=float(radius),
                   recovered_gap=float(reconstructed_gap),
                   relative_gap_roundoff=float(abs(reconstructed_gap/gap-1)),
                   explicit_gap_rstar=float(star(gap)),
                   radius_reconstructed_rstar_error=float(abs(star(reconstructed_gap)-star(gap))),
                   late_window=float(1-betainc(4,4,np.clip((-star(gap)-20)/55,0,1))))
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter('always')
            try:
                mino = brentq(lambda lam:r(lam)-radius,0,np.pi/ur,xtol=5e-15,rtol=1e-14)
                values = np.array([t(mino),phi(mino)],dtype=float)
                assert np.all(np.isfinite(values)), 'Nonfinite independent coordinates'
                errors = abs(values-local[:2,i])
                rec.update(time=float(values[0]),phi=float(values[1]),
                           time_error=float(errors[0]),phi_error=float(errors[1]),
                           radius_residual=float(abs(r(mino)-radius)),
                           theta_error=float(abs(theta(mino)-np.pi/2)),
                           coordinate_gate_pass=bool(errors[0]<1e-7 and errors[1]<1e-8 and
                               abs(r(mino)-radius)<1e-10 and abs(theta(mino)-np.pi/2)<1e-12))
            except (ValueError,AssertionError,FloatingPointError) as exc:
                rec.update(error=str(exc),coordinate_gate_pass=False)
        rec['warnings'] = [str(w.message) for w in caught]
        rows.append(rec)
    out = Path('data/derived/direct-wave-tail-support-pilot-v1')
    out.mkdir(exist_ok=False)
    paths = [Path(__file__),cpath,receipt_path,Path('scripts/direct_wave_quadrature_track.py'),
             Path('scripts/direct_wave_source_integral_gate.py')]
    report = dict(high_precision_support=fine,coarse_precision_support=coarse,
                  support_precision_relative_change=support_change,
                  production_convention_cutoff_gap=float(cutoff),
                  local_track_refinement_maximum_absolute_change=local_change.tolist(),
                  rows=rows,all_coordinate_gates_pass=all(r['coordinate_gate_pass'] for r in rows),
                  tail_integral_validated=False,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Support of the chosen finite late window, not a physical horizon cutoff. Radius-inversion pilot versus local explicit-gap track; no radial/source/tail validation. Rounded production horizon retained, exact high-precision horizon separately reported.')
    (out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps(report,allow_nan=False),flush=True)


if __name__ == '__main__':
    main()
