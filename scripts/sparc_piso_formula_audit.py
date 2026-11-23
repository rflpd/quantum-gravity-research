"""Check reviewed ancillary pure functions against independently integrated density."""
import ast
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/raw/sparc-covariance-followup-v1/fit_nfw_iso.py'
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    assert digest=='561c801378c6cf08edde6137b395a0e614c735634fd15dbab35bd189c22cbc92'
    tree = ast.parse(source.read_text())
    names = {'jax_fc_nfw','jax_fc_iso','jax_vhalo'}
    selected = [n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
    assert {n.name for n in selected}==names
    # Reviewed pure functions only. Set R200=V200=1 to test dimensionless profiles.
    scope = dict(jnp=np,jax_rvir=lambda mass:1.,jax_vvir=lambda mass:1.,__builtins__={})
    exec(compile(ast.Module(body=selected,type_ignores=[]),str(source),'exec'),scope)
    records = []
    for concentration in (3.,10.,30.):
        def mass(radius,model):
            if model=='iso':
                integrand = lambda r:r*r/(1+(concentration*r)**2)
            else:
                integrand = lambda r:r/(concentration*(1+concentration*r)**2)
            return quad(integrand,0,radius,epsabs=1e-13,epsrel=1e-11)[0]
        for model in ('nfw','iso'):
            normalizer = mass(1.,model)
            for radius in (.001,.01,.1,.5,1.):
                actual = float(scope['jax_vhalo'](dict(log_mh=0.,log_c=np.log10(concentration)),radius,halomodel=model)**2)
                expected = mass(radius,model)/normalizer/radius
                records.append(dict(concentration=concentration,model=model,radius_over_r200=radius,
                    code_v2_over_v2002=actual,density_integral_v2_over_v2002=expected,
                    ratio=actual/expected))
    nfw = [r for r in records if r['model']=='nfw']
    iso = [r for r in records if r['model']=='iso']
    nfw_error = max(abs(r['ratio']-1) for r in nfw)
    iso_factor_error = max(abs(r['ratio']*r['radius_over_r200']-1) for r in iso)
    assert nfw_error<1e-7 and iso_factor_error<1e-7
    logmass = np.array([8.,11.4,12.,14.])
    literal = .905-.101*(.7*logmass-12)
    converted = .905-.101*(logmass+np.log10(.7)-12)
    out = root/'data/derived/sparc-piso-formula-audit-v1'
    out.mkdir(exist_ok=False)
    result = dict(source_sha256=digest,executed_functions=sorted(names),
        execution_limits='No module imports, I/O, sampling or top-level author code; NumPy substitutes jnp; R200=V200=1',
        density_definitions=dict(iso='rho proportional to 1/(1+(r/rc)^2)',nfw='rho proportional to 1/((r/rs)*(1+r/rs)^2)'),
        records=records,nfw_max_relative_error=nfw_error,iso_extra_radius_factor_error=iso_factor_error,
        concentration_prior=dict(log10_mass_solar=logmass.tolist(),h=.7,
            notebook_literal_mean=literal.tolist(),reference_unit_converted_mean=converted.tolist(),
            difference_dex=(literal-converted).tolist()),
        scope='Local mathematical/code inconsistency verified; published posterior impact and independent external review not established')
    (out/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='records'},indent=2))


if __name__=='__main__':
    main()
