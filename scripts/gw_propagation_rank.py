"""Structural derivatives only; no observational covariance or likelihood."""
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT=Path(__file__).resolve().parents[1]
Z=np.array([.1,.5,1.])


def logdistance(params,z):
    logh,xi,n=params
    r=xi+(1-xi)*np.exp(-n*np.log1p(z))
    return -logh+np.log(r)  # Fixed background log F(z) has zero parameter derivative.


def jacobian(xi,n,z):
    l=np.log1p(z); e=np.exp(-n*l); r=xi+(1-xi)*e
    return np.column_stack((-np.ones(len(z)),(1-e)/r,(xi-1)*l*e/r))


def describe(matrix):
    s=np.linalg.svd(matrix,compute_uv=False)
    rank=int(np.sum(s>1e-10*s[0])) if s[0]>0 else 0
    return dict(shape=list(matrix.shape),rank=rank,singular_values=s.tolist(),
                parameter_nullity=int(matrix.shape[1]-rank),jacobian=matrix.tolist())


def main():
    cases={}
    for name,xi,n,expected in [('GR',1.,2.,2),('off_GR',1.2,2.,3),
                             ('zero_n',1.2,0.,2),('GR_zero_n',1.,0.,1)]:
        j=jacobian(xi,n,Z)
        x=np.array([np.log(70.),xi,n]);eps=1e-5
        fd=np.column_stack([(logdistance(x+eps*np.eye(3)[i],Z)-logdistance(x-eps*np.eye(3)[i],Z))/(2*eps) for i in range(3)])
        error=float(np.max(abs(fd-j)))
        assert error<1e-9
        result=describe(j)
        assert result['rank']==expected
        result['finite_difference_max_abs_error']=error
        contrast=j[1:]-j[0]
        np.testing.assert_array_equal(contrast[:,0],np.zeros(2))
        result['distance_contrasts']=describe(contrast)
        cal=np.column_stack((j,np.ones(len(Z))))
        np.testing.assert_array_equal(cal[:,0]+cal[:,-1],np.zeros(len(Z)))
        result['unknown_global_calibration']=describe(cal)
        cases[name]=result
    repeat=describe(jacobian(1.2,2.,np.full(3,.5)))
    assert repeat['rank']==1
    # First-order log-distance at low z: -log H0+n*(Xi0-1)*z.
    low=describe(np.column_stack((-np.ones(3),2*Z,.2*Z)))
    assert low['rank']==2
    # An H0 anchor adds information on scale, but cannot constrain n at exact GR.
    anchor=describe(np.vstack((jacobian(1,2,Z),[1,0,0])))
    assert anchor['rank']==2
    result=dict(status='STRUCTURAL_IDENTIFIABILITY_NOT_FORECAST',redshifts=Z.tolist(),
                parameter_order=['log_H0','Xi0','n'],relative_svd_tolerance=1e-10,
                cases=cases,single_redshift_repeated=repeat,low_z_first_order=low,
                GR_with_independent_H0_anchor=anchor,
                source_equation='https://arxiv.org/html/2605.27227v2#S2.E11',
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                scope_sha256=hashlib.sha256((ROOT/'docs/gw_propagation_rank_scope_20260924.md').read_bytes()).hexdigest(),
                observational_covariance_supplied=False,redshifts_independently_observed=False)
    out=ROOT/'data/derived/gw-propagation-rank-v1/result.json'
    if out.exists():
        assert json.loads(out.read_text())==result
        print('Exact rank replay and analytic/finite-difference checks passed.')
    else:
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({name:dict(rank=r['rank'],nullity=r['parameter_nullity'],error=r['finite_difference_max_abs_error']) for name,r in cases.items()},indent=2))


if __name__=='__main__':
    main()
