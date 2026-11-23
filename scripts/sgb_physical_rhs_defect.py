"""Full physical RHS rounding decomposition and three-direction projections."""
import argparse
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_physical_qr as qr
import sgb_physical_sensitivity as sensitivity
import sgb_physical_horizon_sensitivity as response

ROOT = qr.ROOT
OUT = ROOT/'data/derived/sgb-physical-rhs-defect-v1'


def exact(value):
    numerator, denominator = value.as_integer_ratio()
    return mp.mpf(numerator)/denominator


def compute(digits, points, decimals, binary, scale, norms, rhs, left, gains):
    with mp.workdps(digits):
        terms = {name:[] for name in ('source_conversion','scale_rounding','rhs_arithmetic','total')}
        closure = mp.mpf(0)
        p = float(1+np.sqrt(1-.85**2))
        for i, point in enumerate(points):
            r, u = exact(float(p/point[0])), exact(float(point[1]))
            sine = mp.sqrt(1-u*u)
            factors = (1,r*sine,1,1,r/sine,sine/r,1,1/(r*sine))
            for j in range(8):
                S, b, sf, nf = mp.mpf(str(decimals[i,j])),exact(binary[i,j]),exact(scale[i,j]),exact(norms[j])
                sm = r**4*factors[j]
                stored = exact(rhs[8*i+j])
                values = dict(source_conversion=(b-S)*sf/nf,
                              scale_rounding=S*(sf-sm)/nf,
                              rhs_arithmetic=stored-b*sf/nf,
                              total=stored-S*sm/nf)
                closure = max(closure,abs(values['total']-sum(values[k] for k in terms if k!='total')))
                for key, value in values.items():
                    terms[key].append(value)
        assert closure < mp.mpf('1e-80')
        assert max(abs(v) for v in terms['source_conversion']) > 0
        summary = {}
        for key, values in terms.items():
            projections = [mp.fsum(exact(left[i,k])*value for i,value in enumerate(values)) for k in range(3)]
            contributions = {name:[projections[k]*mp.mpf(gains[str(k)]['pairs']['120']['unit_weighted_rhs'][name]) for k in range(3)]
                             for name in ('c','kappa1','Omega1')}
            summary[key] = dict(max_abs=mp.nstr(max(abs(v) for v in values),40),
                                l2=mp.nstr(mp.sqrt(mp.fsum(v*v for v in values)),40),
                                left_projections=[mp.nstr(v,40) for v in projections],
                                signed_output_bias={name:[mp.nstr(v,40) for v in row] for name,row in contributions.items()},
                                selected_sum={name:mp.nstr(mp.fsum(row),40) for name,row in contributions.items()})
        return {key:np.array([mp.nstr(v,40) for v in row]) for key,row in terms.items()}, summary, mp.nstr(closure,30)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    assert __debug__
    manifest = qr.inputs()
    source_path = qr.cache.OUT/'sources.npz'
    design_path = qr.engine.DESIGNS['baseline']
    vector_path = sensitivity.OUT/'vectors.npz'
    svd_path = sensitivity.OUT/'report.json'
    gain_path = response.OUT/'report.json'
    svd, gains = json.loads(svd_path.read_text()),json.loads(gain_path.read_text())
    assert svd['passed'] and svd['selected_pairs_resolved'] and gains['passed']
    assert svd['input_manifest'] == manifest
    assert qr.digest(vector_path) == svd['array_sha256']
    paths = {Path(__file__),Path(qr.__file__),source_path,design_path,vector_path,svd_path,gain_path,
             ROOT/'scripts/sgb_rotating_decay_weights.py'}
    for report in (svd,gains):
        for name,value in report['hashes'].items():
            assert qr.digest(ROOT/name) == value
            paths.add(ROOT/name)
    hashes = {str(path.relative_to(ROOT)):qr.digest(path) for path in sorted(paths)}
    with np.load(source_path) as saved:
        points, decimals, binary = saved['points'],saved['targets'],saved['binary64_targets']
    with np.load(design_path) as saved:
        norms = saved['norms']
        assert np.array_equal(points,saved['points'])
    with np.load(vector_path) as saved:
        left = saved['left']
    scale = qr.engine.physics.frame_scale(points,4,float(1+np.sqrt(1-.85**2)))
    pairs = {}
    closures = {}
    for digits in (100,120):
        arrays, summary, closure = compute(digits,points,decimals,binary,scale,norms,qr.engine.RHS,left,gains['outputs'])
        pairs[str(digits)] = summary
        closures[str(digits)] = closure
        if digits == 100:
            first = arrays
        else:
            assert all(np.array_equal(first[key],value) for key,value in arrays.items())
        print(f'{digits}-digit full RHS defect complete',flush=True)
    assert pairs['100'] == pairs['120']
    assert qr.inputs() == manifest
    assert hashes == {name:qr.digest(ROOT/name) for name in hashes}
    result = dict(passed=True,entries=18504,summary=pairs['120'],closure=closures,hashes=hashes,
                  precision_digits=[100,120],saved_digits=40,
                  sign='defect = stored_rhs - reference_rhs; signed output bias is stored-minus-reference within the three selected singular directions',
                  reference='Cached60digit physical source times MP geometric frame factors evaluated at exact binary64 training r,u, divided by exact stored component normalizations',
                  scope='Full-vector rounding decomposition, not source-model/scalar-truncation error. Norms fixed, not recalculated. Three-direction frozen-matrix bias estimate, not total output error or certified bound. No fit changes.')
    archive, path = OUT/'defects.npz',OUT/'report.json'
    if args.verify:
        with np.load(archive) as saved:
            assert all(np.array_equal(saved[key],value) for key,value in arrays.items())
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        with archive.open('xb') as stream:
            np.savez_compressed(stream,**arrays)
    result['array_sha256'] = qr.digest(archive)
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result['summary'],indent=2),flush=True)


if __name__ == '__main__':
    main()
