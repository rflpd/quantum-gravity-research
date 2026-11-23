#!/usr/bin/env python3
"""Off-center mode transformation and unfitted nonlinear finite-size prediction."""

import argparse
from functools import lru_cache
import json
from pathlib import Path
import platform

import mpmath as mp
import numpy as np
import sympy as sp

import holographic_moving_sources as source
import holographic_relative_entropy as relative

ROOT = source.ROOT
PROTOCOL = ROOT/'docs/holographic_moving_protocol_20260930.md'
OUT = source.DERIVED/'report.json'
SETTINGS = ((.5, .7), (1.5, .7), (.5, -.7))


def parameters(time, center, radius, alpha=1.):
    relative.quench.validate(1.5, time, center, radius, alpha)
    cp, cm = alpha+1j*(center+time), alpha-1j*(center-time)
    hp, hm = np.arctanh(1j*radius/cp), np.arctanh(-1j*radius/cm)
    qp, qm = np.sqrt(cp*cp+radius*radius), np.sqrt(cm*cm+radius*radius)
    plus = np.arctan(2*alpha*radius/((center+time)**2+alpha*alpha-radius*radius))
    minus = np.arctan(2*alpha*radius/((center-time)**2+alpha*alpha-radius*radius))
    return dict(cp=cp, cm=cm, hp=hp, hm=hm, qp=qp, qm=qm,
                plus=plus, minus=minus, average=(plus+minus)/2, tilt=(minus-plus)/2)


@lru_cache(maxsize=8)
def base_grid(grid):
    nf, nk, wf, kf = grid
    u, wu = np.polynomial.legendre.leggauss(nf)
    v, wv = np.polynomial.legendre.leggauss(nk)
    w, ww, k, kw = wf*(u+1)/2, wf*wu/2, kf*v, kf*wv
    density = relative.spectral_density(1.5, w[:, None], k[None, :])
    return w, ww, k, kw, density


def bulk(time, center, radius, alpha=1., grid=relative.GRIDS[1], omit_tilt=False):
    p = parameters(time, center, radius, alpha)
    w, ww, k, kw, density = base_grid(grid)
    m0 = density @ kw
    mv = density @ (kw*np.cosh(2*p['tilt']*k)) if not omit_tilt else m0
    base, weighted = m0[:, None]*m0[None, :], mv[:, None]*mv[None, :]
    plus, minus = w[:, None]+w[None, :], w[:, None]-w[None, :]
    kernel = .5*(relative.thermal_kernel(minus)*(base+weighted*np.cosh(2*p['average']*plus))
                 +relative.thermal_kernel(plus)*(base+weighted*np.cosh(2*p['average']*minus)))
    prefactor = (np.sin(p['plus'])*np.sin(p['minus']))**3*2**6/(32*np.pi**4)
    return float(prefactor*np.sum(ww[:, None]*ww[None, :]*kernel))


def prediction(time, center, radius, alpha=1.):
    parameters(time, center, radius, alpha)
    dp, dm = (center+time)**2+alpha**2, (center-time)**2+alpha**2
    leading = (16/35)*(2*alpha*radius/np.sqrt(dp*dm))**6
    d2 = 3*(1/dp+1/dm-10*alpha**2/9*(1/dp**2+1/dm**2))
    return dict(leading=leading, d2=d2, corrected=leading*(1+d2*radius**2))


def coefficient_algebra():
    a, dp, dm = sp.symbols('a dp dm', positive=True)
    n = relative.static.N
    s3, s4 = relative.static.replica_polynomial(3), relative.static.replica_polynomial(4)
    c = sp.diff(s3, n).subs(n, 1)
    coefficient = sp.Rational(3, 4)*sp.diff(s4, n).subs(n, 1)/c
    amplitude = 3*(1/dp+1/dm-2*a*a*(1/dp**2+1/dm**2))
    derived = amplitude+coefficient*4*a*a*(1/dp**2+1/dm**2)
    predicted = 3*(1/dp+1/dm-sp.Rational(10, 9)*a*a*(1/dp**2+1/dm**2))
    return dict(replica_coefficient=str(coefficient), residual=str(sp.simplify(derived-predicted)),
                centered=str(sp.simplify(predicted.subs({dp:a*a, dm:a*a}))))


def wave_controls():
    rows = []
    for t, c in SETTINGS:
        r, a, d = .08, 1., 1.5
        p = parameters(t, c, r, a)
        for T, Y in ((.2, .3), (-.4, .5)):
            den = np.cosh(Y)+np.cosh(T)
            x, tp = c+r*np.sinh(Y)/den, t+r*np.sinh(T)/den
            original = (2*a*r/den/(x*x+(a+1j*tp)**2))**d/np.sqrt(2*np.pi)
            bp = p['cp']*np.cosh((Y+T)/2)+1j*r*np.sinh((Y+T)/2)
            bm = p['cm']*np.cosh((Y-T)/2)-1j*r*np.sinh((Y-T)/2)
            factorized = (a*r)**d*bp**(-d)*bm**(-d)/np.sqrt(2*np.pi)
            shifted = (a*r)**d*(p['qp']*np.cosh((Y+T)/2+p['hp']))**(-d)
            shifted *= (p['qm']*np.cosh((Y-T)/2+p['hm']))**(-d)/np.sqrt(2*np.pi)
            rows.append(dict(t=t, center=c, T=T, Y=Y,
                factorization_error=float(abs(original/factorized-1)),
                shift_error=float(abs(shifted/factorized-1)),
                angle_error=float(max(abs(p['plus']-2*p['hp'].imag), abs(p['minus']+2*p['hm'].imag))),
                amplitude_error=float(abs(np.sqrt(np.sin(p['plus'])*np.sin(p['minus']))
                                          /(2*a*r/abs(p['qp']*p['qm']))-1))))
    return rows


def fourier_controls():
    rows = []
    with mp.workdps(35):
        d, r = mp.mpf('1.5'), mp.mpf('.08')
        for time, center in SETTINGS[:2]:
            t, c = mp.mpf(str(time)), mp.mpf(str(center))
            hp, hm = mp.atanh(1j*r/(1+1j*(c+t))), mp.atanh(-1j*r/(1-1j*(c-t)))
            for omega, momentum in (('.7', '.3'), ('1.1', '-.4')):
                w, k = mp.mpf(omega), mp.mpf(momentum)
                for chirality, h, l in (('plus', hp, (k-w)/2), ('minus', hm, (k+w)/2)):
                    numerical = mp.quad(lambda v: mp.exp(1j*l*v)*mp.cosh(v/2+h)**(-d),
                                        [-mp.inf, -10, 0, 10, mp.inf])
                    analytic = mp.exp(-2j*l*h)*2**d*abs(mp.gamma(d/2+1j*l))**2/mp.gamma(d)
                    rows.append(dict(t=time, center=center, omega=omega, momentum=momentum,
                                     chirality=chirality, relative_error=float(abs(numerical/analytic-1))))
    return rows


def normalization_controls():
    rows = []
    with mp.workdps(35):
        d = mp.mpf('1.5')
        for angle in ('.07', '.15', '.25'):
            s = mp.mpf(angle)
            def integrand(p):
                g = abs(mp.gamma(d/2+1j*p))**2
                return g*(mp.exp((2*s-mp.pi)*p)+mp.exp(-(2*s-mp.pi)*p))
            actual = mp.quad(integrand, [0, 1, 10, 100, 1000, mp.inf])
            expected = 2*mp.pi*mp.gamma(d)/(2*mp.sin(s))**d
            rows.append(dict(angle=angle, integral=mp.nstr(actual, 28), relative_error=float(abs(actual/expected-1))))
    d, s, q = sp.symbols('d s q', positive=True)
    aa = (sp.sin(s)*sp.sin(q))**d
    j = lambda v: 2*sp.pi*sp.gamma(d)/(2*sp.sin(v))**d
    # The positive-angle branch is part of the protocol.
    normalized = sp.powsimp(aa*2**(2*d-1)/(4*sp.pi**2)*2*j(s)*j(q)/sp.gamma(d)**2, force=True)
    return rows, str(sp.simplify(normalized))


def oscillator_control(time, center, occupancy, phases=True):
    p = parameters(time, center, .08)
    w, k, f, amplitude = np.array([.7, 1.1]), np.array([.3, -.4]), np.array([.3, .2]), .2
    q = np.exp(-2*np.pi*w)
    L = p['average']*w+p['tilt']*k
    chi = -((k-w)*p['hp'].real+(k+w)*p['hm'].real) if phases else np.zeros(2)
    phi = 1.5*np.angle(p['qp']*p['qm']) if phases else 0.
    alpha = amplitude*f*np.exp(L+1j*(chi+phi))
    beta = -amplitude*f*np.exp(-L+1j*(chi-phi))
    u, v = (1-q)*alpha.conj(), (1-1/q)*beta
    lowering = np.diag(np.sqrt(np.arange(1, occupancy)), 1)
    operators = [np.kron(lowering, np.eye(occupancy)), np.kron(np.eye(occupancy), lowering)]
    energy = (w[0]*np.arange(occupancy)[:, None]+w[1]*np.arange(occupancy)[None, :]).ravel()
    probability = np.exp(-2*np.pi*energy)
    probability /= probability.sum()
    x = sum(u[i]*op.T+v[i]*op for i, op in enumerate(operators))
    rho = (x*probability[None, :]) @ x.conj().T
    perturbation = rho-np.diag(probability*rho.trace())
    log_ratio = np.log(probability)[None, :]-np.log(probability)[:, None]
    direct = .5*np.sum(abs(perturbation)**2/probability[None, :]*relative.divided_factor(log_ratio))
    wi, wj, qi, qj = w[:, None], w[None, :], q[:, None], q[None, :]
    measure = f[:, None]**2*f[None, :]**2*(1-qi)*(1-qj)
    expected = 2*amplitude**4*np.sum(measure*(
        np.cosh(L[:, None]+L[None, :])**2/qj*relative.divided_factor(2*np.pi*(wi-wj))
        +np.cosh(L[:, None]-L[None, :])**2*relative.divided_factor(2*np.pi*(wi+wj))))
    return dict(time=time, center=center, occupancy=occupancy, phases=phases,
                direct=float(direct), prediction=float(expected), relative_error=float(abs(direct/expected-1)))


def replica_controls():
    rows, ratios = [], []
    with mp.workdps(50):
        d = mp.mpf('1.5')
        for n in (2, 3, 4):
            sn3 = mp.mpf(str(relative.static.replica_polynomial(3).subs(relative.static.N, n)))
            sn4 = mp.mpf(str(relative.static.replica_polynomial(4).subs(relative.static.N, n)))
            for ap, am in ((1, 2), (2, 3)):
                series = []
                for scale in ('.06', '.03', '.015'):
                    sp_, sm_ = ap*mp.mpf(scale), am*mp.mpf(scale)
                    xp, xm = mp.sin(sp_/n)**2, mp.sin(sm_/n)**2
                    terms = []
                    for j in range(1, n):
                        z = mp.sin(mp.pi*j/n)**2
                        terms.append((xp*xm)**d/z**3+(xp/(z-xp)*xm/(z-xm))**d)
                    actual = mp.mpf(n)/2*mp.fsum(terms)
                    lead = (sp_*sm_)**3*sn3/mp.mpf(n)**5
                    c2 = (sp_**2+sm_**2)/mp.mpf(n)**2*(-mp.mpf('.5')+mp.mpf('.75')*sn4/sn3)
                    error0, error1 = actual/lead-1, actual/lead-1-c2
                    row = dict(n=n, plus_multiplier=ap, minus_multiplier=am, scale=scale,
                               relative_remainder=float(error1), improvement=float(abs(error0/error1)),
                               resolved=bool(abs(error1)>mp.mpf('1e-20')))
                    series.append(row)
                    rows.append(row)
                ratios.extend(abs(a['relative_remainder']/b['relative_remainder']) for a,b in zip(series,series[1:]))
    return rows, ratios


def calculate():
    source_record = source.source()
    relative_record = relative.source.source()
    waves, fourier = wave_controls(), fourier_controls()
    norms, norm_algebra = normalization_controls()
    algebra = coefficient_algebra()
    oscillators, phase_errors, cutoff_errors = [], [], []
    for t, c in SETTINGS[:2]:
        series = []
        for occ in (8, 12):
            phased, unphased = oscillator_control(t,c,occ), oscillator_control(t,c,occ,False)
            oscillators.extend([phased, unphased])
            phase_errors.append(abs(phased['direct']/unphased['direct']-1))
            series.append(phased)
        cutoff_errors.append(abs(series[0]['direct']/series[1]['direct']-1))
    replicas, replica_ratios = replica_controls()
    rows, ratios = [], []
    for t, c in SETTINGS:
        series = []
        for radius in (.08, .04, .02):
            values = [bulk(t,c,radius,grid=g) for g in relative.GRIDS]
            pred = prediction(t,c,radius)
            error0 = values[1]/pred['leading']-1
            error1 = values[1]/pred['leading']-1-pred['d2']*radius**2
            obs = relative.quench.observables(1.5,t,c,radius,order=128)
            row = dict(time=t,center=c,radius=radius,values=values,**pred,
                refinement=max(abs(v/values[1]-1) for v in values),
                leading_relative_remainder=error0,corrected_relative_remainder=error1,
                improvement=abs(error0/error1),resolved=bool(abs(error1)>1e-12),
                omitted_tilt_relative_difference=abs(bulk(t,c,radius,omit_tilt=True)/values[1]-1),
                scale_error=abs(bulk(2*t,2*c,2*radius,alpha=2)/values[1]-1),
                time_reflection_error=abs(bulk(-t,c,radius)/values[1]-1),
                space_reflection_error=abs(bulk(t,-c,radius)/values[1]-1),
                area=obs['area'],bulk_modular=obs['bulk'],boundary_modular=obs['boundary'],
                truncated_bulk_entropy=obs['bulk']-values[1],truncated_boundary_entropy=obs['boundary']-values[1],
                inherited_modular_error=abs(obs['boundary']-obs['area']-obs['bulk'])/obs['boundary'])
            rows.append(row)
            series.append(row)
        ratios.extend(abs(a['corrected_relative_remainder']/b['corrected_relative_remainder']) for a,b in zip(series,series[1:]))
    centered = abs(bulk(0.,0.,.04)/relative.bulk_quadratic(1.5,2*np.arctan(.04),relative.GRIDS[1])['relative_entropy']-1)
    checks = {
        'wave_factorization_and_branches': all(max(r[k] for k in ('factorization_error','shift_error','angle_error','amplitude_error'))<1e-12 for r in waves),
        'independent_fourier_transforms': all(r['relative_error']<1e-22 for r in fourier),
        'full_spectral_normalization': norm_algebra=='1' and all(r['relative_error']<1e-22 for r in norms),
        'replica_coefficient_algebra': algebra['replica_coefficient']=='2/3' and algebra['residual']=='0' and algebra['centered']=='-2/(3*a**2)',
        'complex_oscillator_contractions': all(r['relative_error']<1e-8 for r in oscillators),
        'phase_cancellation': max(phase_errors)<1e-8,
        'oscillator_cutoff': max(cutoff_errors)<1e-8,
        'integer_replica_prediction': all(r['resolved'] and r['improvement']>5 for r in replicas),
        'integer_replica_remainder_order': all(12<v<20 for v in replica_ratios),
        'bulk_quadrature_refinement': all(r['refinement']<1e-8 for r in rows),
        'moving_unfitted_prediction': all(r['resolved'] and r['improvement']>5 for r in rows),
        'moving_remainder_order': all(12<v<20 for v in ratios),
        'centered_regression': centered<1e-10,
        'symmetry_and_scale': all(max(r[k] for k in ('scale_error','time_reflection_error','space_reflection_error'))<1e-10 for r in rows),
        'omitting_tilt_rejected': all(r['omitted_tilt_relative_difference']>1e-8 for r in rows),
        'positive_quadratic_entropy': all(min(r['values'])>0 for r in rows),
        'same_order_inherited_identity': all(r['inherited_modular_error']<1e-9 for r in rows),
    }
    paths = [Path(__file__),Path(source.__file__),Path(relative.__file__),Path(relative.source.__file__),
             Path(relative.quench.__file__),Path(relative.static.__file__),PROTOCOL,relative.OUT,relative.quench.OUT]
    return dict(status='MOVING_NONLINEAR_R8_PREDICTION_CHALLENGE',
        hashes={str(p.relative_to(ROOT)):source.sha(p) for p in paths},source=source_record,relative_source=relative_record,
        environment=dict(python=platform.python_version(),numpy=np.__version__,mpmath=mp.__version__,sympy=sp.__version__),
        wave_controls=waves,fourier_controls=fourier,normalization_controls=norms,normalization_algebra=norm_algebra,
        coefficient_algebra=algebra,oscillators=oscillators,phase_errors=phase_errors,oscillator_cutoff_errors=cutoff_errors,
        replicas=replicas,replica_ratios=replica_ratios,rows=rows,remainder_ratios=ratios,centered_error=centered,
        checks={k:bool(v) for k,v in checks.items()},all_checks_pass=bool(all(checks.values())),
        full_entropy_computed=False,novelty_established=False,new_physics=False,rigorous_all_error_bound=False,
        limitations=['D2 only; full entropy generally has R^9 terms before the tested R^10 quadratic remainder.',
                     'Same-order geometric combination inherits prior modular identity, not an independent full FLM test.',
                     'Published exact-mode and modular-flow frameworks; novelty and external-review decision pending.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen moving report already exists')
    report = calculate()
    serialized = json.dumps(report,indent=2,allow_nan=False)+'\n'
    if args.verify:
        if OUT.read_text()!=serialized:
            raise AssertionError('Exact moving report replay differs')
        print('Exact moving report replay passed')
    else:
        with OUT.open('x') as stream:
            stream.write(serialized)
    print(json.dumps(dict(checks=report['checks'],all_checks_pass=report['all_checks_pass']),indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Moving gate failed; report retained')
