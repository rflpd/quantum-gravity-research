"""Static comparator audit and release-phase preflight; no external solver execution."""
import ast
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.special import ellipj, ellipk


def main():
    source = Path('data/raw/direct-wave-comparator-audit-v1')
    receipt = json.loads((source/'receipts.json').read_text())
    for row in receipt['receipts']:
        if 'sha256' in row:
            assert hashlib.sha256((source/row['name']).read_bytes()).hexdigest()==row['sha256']
    path = source/'kerrgeopy__plunge.py'
    tree = ast.parse(path.read_text())
    functions = {node.name:dict(line=node.lineno,end=node.end_lineno)
                 for node in ast.walk(tree) if isinstance(node,ast.FunctionDef)}
    assert 'plunging_radial_solutions_complex' in functions
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    a,E,L = c['spin'],c['energy'],c['angular']
    roots = np.roots([E*E-1,2,a*a*(E*E-1)-L*L,2*(L-a*E)**2,0])
    real = sorted(float(r.real) for r in roots if abs(r.imag)<1e-12)
    complex_roots = [r for r in roots if abs(r.imag)>=1e-12]
    assert len(real)==2 and len(complex_roots)==2
    r1,r2 = real
    rho_r,rho_i = complex_roots[0].real,abs(complex_roots[0].imag)
    A,B = np.hypot(r2-rho_r,rho_i),np.hypot(r1-rho_r,rho_i)
    modulus2 = ((r2-r1)**2-(A-B)**2)/(4*A*B)
    def radius(q):
        sn,cn,_,_ = ellipj(2*ellipk(modulus2)*q/np.pi,modulus2)
        return ((A-B)*(A*r1-B*r2)*sn**2+2*A*B*(r1+r2)-2*A*B*(r2-r1)*cn)/(4*A*B+(A-B)**2*sn**2)
    phase_check = dict(radial_roots=[[float(r.real),float(r.imag)] for r in roots],
        radius_at_default_phase=float(radius(0)),radius_at_pi=float(radius(np.pi)),
        stored_release_radius=c['rt'],release_difference=float(radius(np.pi)-c['rt']),
        radius_just_after_pi=float(radius(np.pi+.001)),
        inward_after_pi=bool(radius(np.pi+.001)<radius(np.pi)))
    assert abs(phase_check['release_difference'])<1e-9 and phase_check['inward_after_pi']
    out = Path('data/derived/direct-wave-comparator-contract-v1')
    out.mkdir(exist_ok=False)
    commit = json.loads((source/'kerrgeopy_commit.json').read_text())['sha']
    report = dict(kerrgeopy_commit=commit,functions=functions,phase_preflight=phase_check,
        solver_executed=False,full_matched_waveform_comparator_established=False,
        candidates=[
            dict(name='GeneralizedSasakiNakamura.jl',scope='radial and bound-orbit source',
                 match='not a drop-in continuous-frequency plunge source; earlier pinned audit retained'),
            dict(name='BHPToolkit Teukolsky / GremlinEq',scope='bound-orbit / circular-equatorial source',
                 match='not matched to one-way plunge in current public documentation'),
            dict(name='Teukode 2603.19413v1',scope='radiation-reaction-driven time-domain inspiral-plunge',
                 match='different trajectory and spherical strain representation; no matched payload acquired'),
            dict(name='JunquanSu Schwarzschild data',scope='nonrotating Green-function plotting data',
                 match='not spin .7 Kerr plunge'),
            dict(name='KerrGeoPy',scope='analytic Kerr plunge trajectory',
                 match='component candidate only; requires radial phase pi and explicit Q=0 runtime test')],
        next='Bounded isolated KerrGeoPy trajectory test at same E,L,Q=0, phase pi; '
             'compare t(r),phi(r) on the exterior branch. Do not claim waveform validation.',
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest()
                for p in (Path(__file__),source/'receipts.json',path,cpath)},
        scope='Static source and local algebra preflight only; no independent trajectory runtime or new physics.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(commit=commit,phase_preflight=phase_check,solver_executed=False)),flush=True)


if __name__=='__main__':
    main()
