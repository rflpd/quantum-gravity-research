"""Selection algebra and real-file diagnostic; no cosmological likelihood fit."""
import argparse
import hashlib
import json
from pathlib import Path
import unittest

import h5py
import numpy as np
from scipy.special import logsumexp

from gw_selection_fetch import ROOT, RAW, OUT


def detection(snr, fars, snr_threshold=10., far_threshold=.25):
    snr=np.asarray(snr,dtype=float)
    fars=np.asarray(fars,dtype=float)
    if fars.ndim!=2 or fars.shape[1]!=len(snr) or fars.shape[0]==0:
        raise ValueError('Invalid search array')
    if np.any(~np.isfinite(snr)) or np.any(snr<0) or np.any(np.isnan(fars)) or np.any(fars<0):
        raise ValueError('Invalid significance values')
    return (snr>snr_threshold)|np.any(fars<far_threshold,axis=0)


def log_sums(log_target,log_draw,weights,selected):
    arrays=[np.asarray(x) for x in (log_target,log_draw,weights,selected)]
    if any(a.shape!=arrays[0].shape for a in arrays) or arrays[0].ndim!=1:
        raise ValueError('Shape mismatch')
    target,draw,w,sel=arrays
    if sel.dtype!=bool or np.any(~np.isfinite(w)) or np.any(w<0):
        raise ValueError('Invalid mixture weights/mask')
    if np.any(~np.isfinite(draw)) or np.any(np.isnan(target)) or np.any(np.isposinf(target)):
        raise ValueError('Invalid log densities')
    keep=sel&(w>0)&np.isfinite(target)
    lw=np.log(w[keep])+target[keep]-draw[keep]
    return float(logsumexp(lw)),float(logsumexp(2*lw))


def source_to_detector_logjac(redshift, distance_derivative):
    z, derivative=np.broadcast_arrays(redshift,distance_derivative)
    if np.any(~np.isfinite(z)) or np.any(z<0) or np.any(~np.isfinite(derivative)) or np.any(derivative<=0):
        raise ValueError('Requires physical redshift and monotonic distance law')
    return 2*np.log1p(z)+np.log(derivative)


def polar_spin_logjac(magnitude,polar_angle):
    a,theta=np.broadcast_arrays(magnitude,polar_angle)
    if np.any(~np.isfinite(a)) or np.any(~np.isfinite(theta)) or np.any(a<=0) or np.any(a>1) or np.any(theta<=0) or np.any(theta>=np.pi):
        raise ValueError('Singular or invalid spin coordinates')
    return 2*np.log(a)+np.log(np.sin(theta))


class Tests(unittest.TestCase):
    def test_thresholds(self):
        np.testing.assert_array_equal(detection([10,11,0,0],[[np.inf,np.inf,.25,.249]]),
                                      [False,True,False,True])

    def test_mixture_and_generated_denominator(self):
        a,b=log_sums(np.zeros(3),np.zeros(3),[2.,.5,1.],np.array([True,True,False]))
        self.assertAlmostEqual(np.exp(a)/10,.25)
        self.assertAlmostEqual(np.exp(b),4.25)
        self.assertNotAlmostEqual(np.exp(a)/3,.25)

    def test_coordinate_invariance(self):
        p=np.log([.3,.5]);q=np.log([.2,.4]);j=np.log([2.,8.]);sel=np.ones(2,dtype=bool)
        np.testing.assert_allclose(log_sums(p,q,[.4,2.],sel),log_sums(p-j,q-j,[.4,2.],sel))

    def test_log_density_composition(self):
        lp=np.log(.2);lv=np.log(.3)
        self.assertAlmostEqual(np.exp(lp+lv),.06)
        self.assertNotAlmostEqual(np.exp(lp*lv),.06)

    def test_mass_distance_jacobian(self):
        from gw_prior_audit import dl,ddl
        for z in (.01,.3,1.):
            x=np.array([30.,20.,z]); eps=1e-5
            transform=lambda v:np.array([v[0]*(1+v[2]),v[1]*(1+v[2]),dl(v[2])])
            matrix=np.column_stack([(transform(x+eps*np.eye(3)[i])-transform(x-eps*np.eye(3)[i]))/(2*eps) for i in range(3)])
            self.assertAlmostEqual(np.linalg.det(matrix)/np.exp(source_to_detector_logjac(z,ddl(z))),1.,places=7)
        with self.assertRaises(ValueError): source_to_detector_logjac(.2,-1.)

    def test_spin_jacobian(self):
        x=np.array([.4,1.,2.]);eps=1e-6
        transform=lambda v:np.array([v[0]*np.sin(v[1])*np.cos(v[2]),v[0]*np.sin(v[1])*np.sin(v[2]),v[0]*np.cos(v[1])])
        matrix=np.column_stack([(transform(x+eps*np.eye(3)[i])-transform(x-eps*np.eye(3)[i]))/(2*eps) for i in range(3)])
        self.assertAlmostEqual(abs(np.linalg.det(matrix))/np.exp(polar_spin_logjac(x[0],x[1])),1.,places=8)
        with self.assertRaises(ValueError): polar_spin_logjac(0.,1.)

    def test_empty_zero_and_bad_inputs(self):
        self.assertEqual(log_sums([0],[0],[0],np.array([True])),(-np.inf,-np.inf))
        with self.assertRaises(ValueError): detection([0],[[np.nan]])
        with self.assertRaises(ValueError): log_sums([0],[0],[-1],np.array([True]))
        with self.assertRaises(ValueError): log_sums([0],[np.inf],[1],np.array([True]))


def native(value):
    if isinstance(value,bytes): return value.decode()
    if isinstance(value,np.ndarray): return [native(x) for x in value.tolist()]
    if isinstance(value,np.generic): return value.item()
    return value


def main(verify=False):
    target=OUT/'diagnostic.json'
    if target.exists() and not verify: raise RuntimeError('Immutable diagnostic exists')
    receipt=json.loads((OUT/'receipt.json').read_text())
    if receipt['status']!='VERIFIED': raise RuntimeError('Unverified file')
    path=RAW/receipt['source']['key']
    md5,sha=hashlib.md5(),hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(4*1024**2),b''):
            md5.update(chunk);sha.update(chunk)
    assert sha.hexdigest()==receipt['sha256'] and md5.hexdigest()==receipt['md5']
    totals=dict(stored=0,selected=0,snr_branch=0,far_branch=0,both_branches=0)
    first=second=-np.inf
    direct_sum=np.longdouble(0)
    with h5py.File(path,'r') as h:
        attrs={k:native(v) for k,v in h.attrs.items()}
        dataset=h['events']
        names=dataset.dtype.names
        searches=[s.decode() if isinstance(s,bytes) else str(s) for s in h.attrs['searches']]
        far_names=[s+'_far' for s in searches]
        if not set(far_names)<=set(names): raise ValueError('Missing search FAR fields')
        snr_name='semianalytic_observed_phase_maximized_snr_net'
        fields=[snr_name,'weights']+far_names
        for start in range(0,len(dataset),32768):
            rows=dataset.fields(fields)[start:start+32768]
            snr=rows[snr_name]
            fars=np.array([rows[n] for n in far_names])
            selected=detection(snr,fars)
            sb=snr>10;fb=np.any(fars<.25,axis=0)
            totals['stored']+=len(rows);totals['selected']+=int(selected.sum())
            totals['snr_branch']+=int(sb.sum());totals['far_branch']+=int(fb.sum())
            totals['both_branches']+=int((sb&fb).sum())
            a,b=log_sums(np.zeros(len(rows)),np.zeros(len(rows)),rows['weights'],selected)
            first=np.logaddexp(first,a);second=np.logaddexp(second,b)
            direct_sum+=np.sum(rows['weights'][selected],dtype=np.longdouble)
        generated=int(h.attrs['total_generated'])
        seconds=float(h.attrs['total_analysis_time'])
        assert generated>=len(dataset)>0 and seconds>0
    direct_relative_error=float(abs(np.exp(np.longdouble(first))/direct_sum-1))
    assert direct_relative_error<1e-12
    result=dict(status='REAL_INJECTION_SCHEMA_AND_SELF_DENSITY_DIAGNOSTIC_ONLY',
        attrs=attrs,fields=list(names),far_fields_used=far_names,counts=totals,
        diagnostic_thresholds=dict(semianalytic_snr_strictly_above=10.,far_strictly_below_per_year=.25),
        weighted_draw_self_selection=float(np.exp(first)/generated),
        unweighted_stored_selected_fraction=totals['selected']/totals['stored'],
        weight_concentration_ess_not_mixture_variance=float(np.exp(2*first-second)),
        independent_longdouble_sum_relative_error=direct_relative_error,
        exact_author_configuration_verified=False,normalized_astrophysical_population_tested=False,
        source_sha256=receipt['sha256'],script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        readme_sha256=hashlib.sha256((ROOT/'data/raw/gw-input-audit-v1/injections_readme.md').read_bytes()).hexdigest(),
        cumulative_source_bytes=receipt['cumulative_source_bytes'])
    if verify:
        assert json.loads(target.read_text())==result
        print('Exact full-file replay and independent sum passed.')
        return
    target.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('attrs','fields')},indent=2))
    print('ATTRS',json.dumps(attrs))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--test',action='store_true');p.add_argument('--verify',action='store_true');args=p.parse_args()
    if args.test: unittest.main(argv=['gw_selection_audit'])
    else: main(args.verify)
