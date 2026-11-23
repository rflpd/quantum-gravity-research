#!/usr/bin/env python3
"""Known TFD/BTZ information controls; not a new quantum-gravity theory."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

import numpy as np
from scipy.integrate import quad


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/'data/raw/holographic-btz-information-v1'
OUT = ROOT/'data/derived/holographic-btz-information-v1/report.json'
PROTOCOL = ROOT/'docs/holographic_information_goal_20260930.md'
URL = 'https://arxiv.org/pdf/hep-th/0106112v6'
ETA = np.array([-1., -1., 1., 1.])


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source(fetch=False):
    pdf = RAW/'maldacena_0106112v6.pdf'
    receipt = RAW/'receipt.json'
    if fetch and not pdf.exists():
        with urllib.request.urlopen(URL, timeout=60) as response:
            content = response.read(5*1024*1024+1)
            resolved = response.url
        if not content.startswith(b'%PDF') or len(content)>5*1024*1024:
            raise ValueError('Expected a PDF under five MiB')
        RAW.mkdir(parents=True, exist_ok=True)
        pdf.write_bytes(content)
        receipt.write_text(json.dumps(dict(url=URL, resolved_url=resolved,
            retrieved_utc=datetime.now(timezone.utc).isoformat(), bytes=len(content),
            sha256=sha(pdf)), indent=2)+'\n')
    metadata = json.loads(receipt.read_text())
    if sha(pdf)!=metadata['sha256'] or pdf.stat().st_size!=metadata['bytes']:
        raise ValueError('Source hash or length changed')
    return metadata


def finite_state(beta, time_sum):
    energy = np.array([0., 1., np.sqrt(2), np.sqrt(5)])
    prob = np.exp(-beta*energy)
    prob /= prob.sum()
    amplitude = np.diag(np.sqrt(prob)*np.exp(-1j*energy*time_sum))
    vector = amplitude.reshape(-1)
    rho = np.outer(vector, vector.conj())
    tensor = rho.reshape(4, 4, 4, 4)
    left = np.einsum('abcb->ac', tensor)
    right = np.einsum('abad->bd', tensor)
    target = np.diag(prob)
    x = np.zeros((4, 4), complex)
    x[0, 1] = x[1, 0] = 1
    y = np.zeros_like(x)
    y[0, 1], y[1, 0] = -1j, 1j
    xl, yr = np.kron(x, np.eye(4)), np.kron(np.eye(4), y)
    xx, xy = np.kron(x, x), np.kron(x, y)
    mixture = np.diag(np.diag(rho))
    actual = [float(np.trace(rho@observable).real) for observable in (xx, xy)]
    analytic = [2*np.sqrt(prob[0]*prob[1])*np.cos(time_sum),
                -2*np.sqrt(prob[0]*prob[1])*np.sin(time_sum)]
    eigenvalues = np.linalg.eigvalsh(left)
    entropy = float(-np.sum(eigenvalues*np.log(eigenvalues)))
    baseline_entropy = float(-np.sum(prob*np.log(prob)))
    return dict(beta=beta, time_sum=time_sum, entropy=entropy,
        marginal_error=float(max(np.max(abs(left-target)), np.max(abs(right-target)))),
        entropy_error=abs(entropy-baseline_entropy),
        joint=actual, analytic_joint=analytic, joint_error=float(np.max(abs(np.array(actual)-analytic))),
        mixture_joint=[float(np.trace(mixture@observable).real) for observable in (xx, xy)],
        cross_commutator_norm=float(np.linalg.norm(xl@yr-yr@xl)),
        pure_purity=float(np.trace(rho@rho).real), mixture_purity=float(np.trace(mixture@mixture).real))


def embedding(ratio, beta, time, angle, side):
    if ratio<=1 or beta<=0 or side not in (-1, 1):
        raise ValueError('Need exterior radius, positive beta, and side +/-1')
    kappa = 2*np.pi/beta
    a = np.sqrt(ratio*ratio-1)
    return np.array([a*np.sinh(kappa*time), ratio*np.cosh(kappa*angle),
                     side*a*np.cosh(kappa*time), ratio*np.sinh(kappa*angle)])


def inner(a, b):
    return np.sum(ETA*a*b, axis=-1)


def length(ratio, beta, tl, tr, angle):
    left = embedding(ratio, beta, tl, angle, -1)
    right = embedding(ratio, beta, tr, 0., 1)
    z = -inner(left, right)
    if z<1:
        raise ValueError('Not the selected real spacelike branch')
    return float(np.arccosh(z))


def boundary_length_change(beta, time_sum, angle):
    kappa = 2*np.pi/beta
    return float(np.log((np.cosh(kappa*time_sum)+np.cosh(kappa*angle))
                       /(1+np.cosh(kappa*angle))))


def correlation(beta, dimension, time_sum, angle, images):
    if beta<=0 or dimension<=0 or images<0:
        raise ValueError('Positive beta/dimension and nonnegative image count required')
    n = np.arange(-images, images+1)
    logden = np.logaddexp(np.log(np.cosh(2*np.pi*time_sum/beta)),
                         np.log(np.cosh(2*np.pi*(angle+2*np.pi*n)/beta)))
    return float(np.exp(-dimension*logden).sum())


def normalized_correlation(beta, dimension, time_sum, angle, images):
    return correlation(beta, dimension, time_sum, angle, images)/correlation(beta, dimension, 0., angle, images)


def path_fixture(beta, ratio, time_sum, angle):
    p = embedding(ratio, beta, time_sum/2, angle, -1)
    q = embedding(ratio, beta, time_sum/2, 0., 1)
    distance = np.arccosh(-inner(p, q))

    def point(s):
        return (np.sinh((1-s)*distance)*p+np.sinh(s*distance)*q)/np.sinh(distance)

    def velocity(s):
        return distance*(-np.cosh((1-s)*distance)*p+np.cosh(s*distance)*q)/np.sinh(distance)

    integrated, error = quad(lambda s: np.sqrt(inner(velocity(s), velocity(s))),
                             0., 1., epsabs=1e-10, epsrel=1e-10)
    samples = np.linspace(0., 1., 21)
    hyperboloid = max(abs(inner(point(s), point(s))+1) for s in samples)
    return dict(beta=beta, ratio=ratio, time_sum=time_sum, angle=angle,
                distance=float(distance), quadrature=float(integrated),
                quadrature_error=float(error), disagreement=float(abs(integrated-distance)),
                hyperboloid_error=float(hyperboloid))


def induced_metric_fixture(beta, ratio, time, angle):
    k = 2*np.pi/beta
    a = np.sqrt(ratio*ratio-1)
    dt = np.array([a*k*np.cosh(k*time), 0, a*k*np.sinh(k*time), 0])
    dr = np.array([ratio*np.sinh(k*time)/a, np.cosh(k*angle),
                   ratio*np.cosh(k*time)/a, np.sinh(k*angle)])/k
    dp = np.array([0, ratio*k*np.sinh(k*angle), 0, ratio*k*np.cosh(k*angle)])
    tangents = np.array([dt, dr, dp])
    computed = (tangents*ETA)@tangents.T
    expected = np.diag([-k*k*(ratio*ratio-1), 1/(k*k*(ratio*ratio-1)), k*k*ratio*ratio])
    return float(np.max(abs(computed-expected))/max(1., np.max(abs(expected))))


def calculate():
    metadata = source()
    states = [finite_state(beta, time) for beta in (.7, 2.) for time in (0., .4, 1.3, 2.7)]
    paths = [path_fixture(beta, ratio, beta/2, .3) for beta in (1., 3.) for ratio in (8., 16.)]
    metric_errors = [induced_metric_fixture(beta, ratio, beta/3, .3)
                     for beta in (1., 3.) for ratio in (8., 16.)]
    rows = []
    for beta in (1., 3.):
        for dimension in (2., 5.):
            for time_ratio in (0., .25, 1., 2.):
                for angle in (0., .7):
                    time = beta*time_ratio
                    expected = boundary_length_change(beta, time, angle)
                    cutoffs = []
                    for ratio in (32., 64., 128., 256.):
                        delta = length(ratio, beta, time/2, time/2, angle)-length(ratio, beta, 0., 0., angle)
                        cutoffs.append(dict(ratio=ratio, delta=delta, error=abs(delta-expected)))
                    single = normalized_correlation(beta, dimension, time, angle, 0)
                    image8 = normalized_correlation(beta, dimension, time, angle, 8)
                    image12 = normalized_correlation(beta, dimension, time, angle, 12)
                    rows.append(dict(beta=beta, dimension=dimension, time_ratio=time_ratio, angle=angle,
                        boundary_delta=expected, cutoffs=cutoffs, single_image_correlation=single,
                        single_image_log_error=abs(np.log(single)+dimension*expected),
                        image8_correlation=image8, image12_correlation=image12,
                        image_relative_change=abs(image8-image12)/image12,
                        image_effective_length=-float(np.log(image12))/dimension,
                        single_image_relative_bias=abs(single-image12)/image12,
                        boost_invariance_error=abs(length(32., beta, time, 0., angle)
                                                  -length(32., beta, time/2, time/2, angle))))
    witness = [row for row in rows if row['beta']==3 and row['time_ratio']==2 and row['angle']==0]
    dimension_spread = abs(witness[0]['image_effective_length']-witness[1]['image_effective_length'])
    thresholds = dict(state=1e-12, path=1e-8, hyperboloid=1e-8, metric=1e-12,
                      finest_cutoff=1e-4, image_relative=1e-12, single_log=1e-12,
                      boost=1e-10, dimension_negative_control=1e-3)
    checks = dict(
        quantum=all(max(s['marginal_error'], s['entropy_error'], s['joint_error'], s['cross_commutator_norm'],
                        abs(s['pure_purity']-1), max(abs(x) for x in s['mixture_joint']))<thresholds['state'] for s in states),
        direct_path=all(p['disagreement']<thresholds['path'] and p['hyperboloid_error']<thresholds['hyperboloid'] for p in paths),
        induced_metric=max(metric_errors)<thresholds['metric'],
        finite_cutoff=max(row['cutoffs'][-1]['error'] for row in rows)<thresholds['finest_cutoff'],
        images=max(row['image_relative_change'] for row in rows)<thresholds['image_relative'],
        single_image=max(row['single_image_log_error'] for row in rows)<thresholds['single_log'],
        time_convention=max(row['boost_invariance_error'] for row in rows)<thresholds['boost'],
        single_length_counterexample=dimension_spread>thresholds['dimension_negative_control'])
    checks = {key: bool(value) for key, value in checks.items()}
    return dict(status='KNOWN_HOLOGRAPHIC_BENCHMARK_AND_RESTRICTED_COUNTEREXAMPLES',
                source=metadata, source_equations=['2.3', '2.4', '2.6'],
                script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                numpy_version=np.__version__, states=states, paths=paths,
                induced_metric_errors=metric_errors, rows=rows,
                dimension_spread_witness=dimension_spread, thresholds=thresholds,
                checks=checks, all_checks_pass=all(checks.values()),
                limitations=['Assumed Einstein AdS3/BTZ saddle and holographic dictionary, not a derived compactification.',
                             'Finite-state algebra fixture is not a CFT or bulk solution.',
                             'Boundary-anchored geodesics, not a coordinate-free universal bridge length.',
                             'Image-summed free probe at a fixed semiclassical saddle, not full finite-c unitary dynamics.',
                             'The geodesic/correlator relation is a controlled saddle comparison, not evidence for many-worlds.',
                             'Known results and implementation checks; no distinct new physics contribution yet.'])


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-source', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    source(args.fetch_source)
    report = calculate()
    if args.verify:
        if report!=json.loads(OUT.read_text()):
            raise AssertionError('Replay differs from retained report')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        if OUT.exists():
            raise FileExistsError('Use --verify; preserve the existing report')
        OUT.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: v for k, v in report.items() if k not in ('rows', 'states', 'paths')}, indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Holographic control failed; report retained')
