#!/usr/bin/env python3
"""Axial source/action map; not a completed semiclassical metric response."""

from datetime import datetime, timezone
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
import sympy as sp

from massive_horizon_channel_gate import ROOT, sha
from scalar_compact_smearing_control import bump


SOURCE = ROOT/'data/raw/physics-bridge-references/nled-scattering-v1/martel_poisson_grqc0502028v1.pdf'
SOURCE_HASH = '6b9ef2af0fb9ebddcd4e46e8a71466e2ea821cd4f43e25f03c7757c1a05056be'
INPUT = ROOT/'data/derived/scalar-smeared-response-v1/report.json'
INPUT_HASH = '3ee49a06cbffc1bff057fbae0b42e359612af75cab09b8bedfc37767361fcc49'


@lru_cache(maxsize=1)
def symbolic_checks():
    t, r, theta, phi = sp.symbols('t r theta phi', real=True)
    f = 1-2/r
    coords = (t, r, theta, phi)
    g = sp.diag(-f, 1/f, r*r, r*r*sp.sin(theta)**2)
    gi = g.inv()
    c = sp.sqrt(15/(8*sp.pi))
    vector = c*sp.cos(theta)*sp.sin(theta)**2
    tensor = -c*sp.sin(theta)**3/2
    lam = sp.Function('Lambda')(t, r)
    xi = [0, 0, 0, lam*c*sp.cos(theta)/r**2]
    lie = sp.zeros(4)
    for a in range(4):
        for b in range(4):
            lie[a, b] = sp.simplify(sum(
                xi[d]*sp.diff(g[a, b], coords[d])
                + g[d, b]*sp.diff(xi[d], coords[a])
                + g[a, d]*sp.diff(xi[d], coords[b]) for d in range(4)))
    expected = sp.zeros(4)
    expected[0, 3] = expected[3, 0] = sp.diff(lam, t)*vector
    expected[1, 3] = expected[3, 1] = (sp.diff(lam, r)-2*lam/r)*vector
    expected[2, 3] = expected[3, 2] = 2*lam*tensor
    residuals = {'lie_%s%s' % (a, b): sp.simplify(lie[a, b]-expected[a, b])
                 for a in range(4) for b in range(4)}

    h0, h1, h2, qt, qr, q2 = sp.symbols('h0 h1 h2 Qt Qr Q2')
    h, stress = sp.zeros(4), sp.zeros(4)
    for a, harm, hi, qi in ((0, vector, h0, qt), (1, vector, h1, qr),
                           (2, tensor, h2, q2)):
        h[a, 3] = h[3, a] = hi*harm
        stress[a, 3] = stress[3, a] = qi*harm
    raised = gi*stress*gi
    density = r*r*sum(raised[a, b]*h[a, b] for a in range(4) for b in range(4))/2
    reduced = sp.simplify(2*sp.pi*sp.integrate(sp.expand_trig(density*sp.sin(theta)),
                                             (theta, 0, sp.pi)))
    action = -h0*qt/f+f*h1*qr+h2*q2/r**2
    residuals['angular_action'] = sp.simplify(reduced-action)
    residuals['tortoise_measure'] = sp.simplify(f*reduced-(-h0*qt+f*f*h1*qr+f*h2*q2/r**2))

    qt, qr, q2 = [sp.Function(s)(t, r) for s in ('Qt', 'Qr', 'Q2')]
    ward = -sp.diff(qt, t)/f+sp.diff(r*r*f*qr, r)/r**2-2*q2/r**2
    gauge_density = -sp.diff(lam, t)*qt/f+f*(sp.diff(lam, r)-2*lam/r)*qr+2*lam*q2/r**2
    boundary = sp.diff(-lam*qt/f, t)+sp.diff(lam*f*qr, r)
    residuals['gauge_is_boundary_minus_ward'] = sp.simplify(gauge_density-boundary+lam*ward)
    residuals['invariant_k0'] = sp.diff(lam, t)-sp.diff(2*lam, t)/2
    residuals['invariant_k1'] = sp.diff(lam, r)-2*lam/r-sp.diff(2*lam, r)/2+2*lam/r

    # Exact Legendre transform includes the time-derivative interaction.
    a, lapse, area = sp.symbols('a f A', positive=True)
    shift, velocity, pphi, momentum, potential = sp.symbols('h v p_phi pi V', real=True)
    root = sp.sqrt(lapse*a+shift**2)
    lagrangian = area*(a*velocity**2-2*shift*velocity*pphi-lapse*pphi**2)/(2*root)-area*root*potential/2
    vsol = (momentum*root/area+shift*pphi)/a
    residuals['legendre_momentum'] = sp.simplify(sp.diff(lagrangian, velocity).subs(velocity, vsol)-momentum)
    hamiltonian = (momentum*velocity-lagrangian).subs(velocity, vsol)
    dh = sp.simplify(sp.diff(hamiltonian, shift).subs(shift, 0))
    residuals['hamiltonian_sign'] = sp.simplify(dh-momentum*pphi/a)
    residuals['hamiltonian_vs_lagrangian'] = sp.simplify(
        dh+sp.diff(lagrangian, shift).subs({shift: 0, velocity: vsol.subs(shift, 0)}))
    return {key: str(sp.simplify(value)) for key, value in residuals.items()}


def direct_action_fixture(n=32):
    """Direct scalar action finite differences against its projected stress."""
    z, weights = leggauss(n)
    azimuth = 2*np.pi*np.arange(12)/12
    c = np.sqrt(15/(8*np.pi))
    r, f, mass = 3.4, 1-2/3.4, .4
    metric = np.zeros((n, 12, 4, 4))
    metric[..., 0, 0], metric[..., 1, 1] = -f, 1/f
    metric[..., 2, 2] = r*r
    metric[..., 3, 3] = r*r*(1-z[:, None]**2)
    theta = np.arccos(z)[:, None]
    # Actual jets of phi=(1+t*r)*(sin(theta)*cos(phi)+.3*cos(theta)), at t=.2.
    angular = np.sin(theta)*np.cos(azimuth)+.3*np.cos(theta)
    field = (1+.2*r)*angular
    jets = np.stack(np.broadcast_arrays(r*angular, .2*angular,
        (1+.2*r)*(np.cos(theta)*np.cos(azimuth)-.3*np.sin(theta)),
        -(1+.2*r)*np.sin(theta)*np.sin(azimuth)), axis=-1)
    # Independent angular phases and jets make all three projected components nonzero.
    field += .2*np.sin(theta)**2*np.sin(2*azimuth)+.25*np.sin(theta)*np.cos(theta)*np.sin(azimuth)
    jets[..., 0] += np.sin(theta)*np.cos(theta)*np.sin(azimuth)
    jets[..., 1] += .6*np.sin(theta)*np.cos(theta)*np.sin(azimuth)
    jets[..., 2] += .4*np.sin(theta)*np.cos(theta)*np.sin(2*azimuth)+.25*np.cos(2*theta)*np.sin(azimuth)
    jets[..., 3] += .4*np.sin(theta)**2*np.cos(2*azimuth)+.25*np.sin(theta)*np.cos(theta)*np.cos(azimuth)
    vector = c*z*(1-z*z)
    tensor = -c*(1-z*z)**1.5/2
    hvals = (.7, -.2, .3)
    h = np.zeros_like(metric)
    for a, harm, hi in ((0, vector, hvals[0]), (1, vector, hvals[1]), (2, tensor, hvals[2])):
        h[..., a, 3] = h[..., 3, a] = hi*harm[:, None]
    measure = weights[:, None]*2*np.pi/12
    inverse = np.linalg.inv(metric)
    scalar = np.einsum('...a,...ab,...b->...', jets, inverse, jets)+mass*mass*field**2
    stress = jets[..., :, None]*jets[..., None, :]-metric*scalar[..., None, None]/2
    qt = np.sum(measure*(c*z)[:, None]*stress[..., 0, 3])
    qr = np.sum(measure*(c*z)[:, None]*stress[..., 1, 3])
    q2 = np.sum(measure*(-c*np.sqrt(1-z*z)/2)[:, None]*stress[..., 2, 3])
    components = [-hvals[0]*qt/f, f*hvals[1]*qr, hvals[2]*q2/r**2]
    projected = sum(components)

    def action(epsilon):
        perturbed = metric+epsilon*h
        inv = np.linalg.inv(perturbed)
        density = -.5*np.sqrt(-np.linalg.det(perturbed))*(
            np.einsum('...a,...ab,...b->...', jets, inv, jets)+mass*mass*field**2)
        return np.sum(measure*density/np.sqrt(1-z*z)[:, None])

    rows = []
    for step in (1e-3, 5e-4, 2.5e-4):
        derivative = (action(step)-action(-step))/(2*step)
        rows.append(dict(step=step, derivative=float(derivative), error=float(abs(derivative-projected))))
    return dict(projected=float(projected), components=[float(v) for v in components], rows=rows)


def gauge_fixture(n):
    z, weights = leggauss(n)
    t, r = (.3+.4*z)[:, None], (3.5+.5*z)[None, :]
    bt, dt, _ = bump(.4*z, .4)
    br, dr, _ = bump(.5*z, .5)
    lam = bt[:, None]*br[None, :]
    f = 1-2/r
    qt, qr = t*r, (1+t*t)*r
    q2 = r*r/2*(-r/f+(1+t*t)*(3-4/r))
    terms = [-dt[:, None]*br[None, :]*qt/f,
             f*bt[:, None]*(dr[None, :]-2*br[None, :]/r)*qr,
             2*lam*q2/r**2]
    measure = .4*.5*np.outer(weights, weights)
    contributions = [float(np.sum(measure*term)) for term in terms]
    return dict(n=n, contributions=contributions, full=float(sum(contributions)),
                omit_radial=float(contributions[0]+contributions[2]),
                omit_tensor=float(contributions[0]+contributions[1]))


def calculate():
    for path, expected in ((SOURCE, SOURCE_HASH), (INPUT, INPUT_HASH)):
        if sha(path.read_bytes()) != expected:
            raise ValueError('Pinned input changed: '+str(path))
    symbolic = symbolic_checks()
    direct = direct_action_fixture()
    gauge = [gauge_fixture(n) for n in (96, 128, 192)]
    checks = dict(symbolic=all(v == '0' for v in symbolic.values()),
                  scalar_action=min(abs(v) for v in direct['components'])>1e-3
                  and max(row['error'] for row in direct['rows'])<2e-6,
                  compact_gauge=max(abs(row['full']) for row in gauge)<1e-9,
                  negative_controls=min(abs(row[k]) for row in gauge for k in ('omit_radial', 'omit_tensor'))>.1)
    dependencies = {name: sha((ROOT/'scripts'/name).read_bytes()) for name in
                    ('scalar_compact_smearing_control.py', 'massive_horizon_channel_gate.py')}
    return dict(status='AXIAL_METRIC_SOURCE_MAP_NOT_SELF_CONSISTENT_GRAVITY',
                created_utc=datetime.now(timezone.utc).isoformat(),
                source_sha256=SOURCE_HASH, input_sha256=INPUT_HASH,
                source_url='https://arxiv.org/abs/gr-qc/0502028v1', source_equations=['5.1-5.7'],
                script_sha256=sha(Path(__file__).read_bytes()), dependencies=dependencies,
                conventions=dict(signature='-+++', M=1, L=2, azimuthal_m=0, vector_norm=1, tensor_norm=2,
                                 tensor='X_AB=D_(A X_B), h_AB=h2 X_AB', gauge='delta g=+Lie_xi g'),
                action_dr='-h0*Qt/f + f*h1*Qr + h2*Q2/r^2',
                action_dx='-h0*Qt + f^2*h1*Qr + f*h2*Q2/r^2',
                sources_for_H_minus_JQ=['-h0', 'f^2*h1', 'f*h2/r^2'],
                symbolic=symbolic, direct_action=direct, compact_gauge=gauge,
                checks=checks, all_checks_pass=all(checks.values()),
                limitations=['Separated source map, not a contact-completed retarded Ward identity.',
                             'Frozen background observable and initial state; gauge/state/readout transport not completed.',
                             'Only Qt-Qt susceptibility calculated previously; other stress matrix entries absent.',
                             'No self-consistent gravitational dynamics, renormalization or measurable frequency shift.'])


if __name__ == '__main__':
    report = calculate()
    output = ROOT/'data/derived/scalar-axial-metric-source-v1/report.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Metric source control failed; report retained')
