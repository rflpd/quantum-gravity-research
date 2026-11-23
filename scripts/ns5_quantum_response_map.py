#!/usr/bin/env python3
"""Smeared classical response and explicitly conditional quantum algebra."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
from functools import lru_cache
from itertools import permutations
import json
import math
from pathlib import Path
import urllib.request

import numpy as np
import scipy
from scipy.integrate import quad, simpson
from scipy.linalg import expm
import sympy as sp

import ns5_cubic_response as cubic


ROOT = cubic.ROOT
OUT = ROOT / 'data/derived/ns5-quantum-map-v1/report.json'
RAW = ROOT / 'data/raw/ns5-quantum-map-v1'
PROTOCOL = ROOT / 'docs/ns5_quantum_map_protocol_20260930.md'
PARENT_SHA = 'b9379bfa48c9fde464f085b23b15b94db66ed8aefe097a8ceb5dc7fe036c0326'
SOURCE_IDS = ('0905.3384v3', '1904.04051v2')
PI = -np.kron(np.eye(2), [[0., 1.], [-1., 0.]])


def sources(fetch=False):
    if cubic.base.sha(cubic.OUT) != PARENT_SHA:
        raise ValueError('Cubic parent changed')
    parent = json.loads(cubic.OUT.read_text())
    if cubic.base.sha(Path(cubic.__file__)) != parent['script_sha256']:
        raise ValueError('Cubic script changed')
    cubic.sources()
    records = []
    for source_id in SOURCE_IDS:
        path, receipt = RAW/(source_id+'.pdf'), RAW/(source_id+'.json')
        if fetch and not path.exists():
            url = 'https://arxiv.org/pdf/'+source_id
            with urllib.request.urlopen(url, timeout=60) as response:
                data, resolved = response.read(12*1024**2+1), response.url
            if not data.startswith(b'%PDF') or len(data) > 12*1024**2:
                raise ValueError('Unexpected source payload')
            RAW.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as stream:
                stream.write(data)
            record = dict(url=url, resolved_url=resolved, bytes=len(data), sha256=cubic.base.sha(path),
                          retrieved_utc=datetime.now(timezone.utc).isoformat())
            with receipt.open('x') as stream:
                stream.write(json.dumps(record, indent=2)+'\n')
        record = json.loads(receipt.read_text())
        if record['sha256'] != cubic.base.sha(path) or record['bytes'] != path.stat().st_size:
            raise ValueError('Source receipt mismatch')
        records.append(record)
    return records


def receiver_bump(s):
    s = np.asarray(s)
    z = (s-.4)/.08
    mask = (z > 0) & (z < 1)
    safe = np.where(mask, z, .5)
    return np.where(mask, np.exp(4-1/(safe*(1-safe))), 0.)


@lru_cache(maxsize=1)
def receiver_integral():
    return quad(lambda s: float(receiver_bump(s)), .4, .48, epsabs=1e-14, epsrel=1e-13)[0]


def receiver(fields):
    n = fields.shape[0]-1
    w = receiver_bump(np.linspace(0, .5, n+1))/receiver_integral()
    extra = (1,)*(fields.ndim-2)
    weighted = fields*(w[:, None]*w[None, :]).reshape((n+1, n+1)+extra)
    return simpson(simpson(weighted, dx=.5/n, axis=0), dx=.5/n, axis=0)


def raw_complement(s):
    f, df = cubic.base.pulse(s)
    chi = (np.asarray(s)-.25)/.3
    return chi**2*f, 2*chi*f/.3+chi**2*df


def pairing(first, second):
    def integrand(s):
        f, df = first(s)
        g, dg = second(s)
        return cubic.base.vacuum(s, 0)[0]*(df*g-dg*f)
    return quad(integrand, .1, .4, epsabs=1e-13, epsrel=1e-13)[0]


def basis_function(index):
    return lambda s: (cubic.profiles(s, 0)[0][..., index], cubic.profiles(s, 0)[1][..., index])


@lru_cache(maxsize=1)
def complement_parameters():
    first, second = basis_function(0), basis_function(1)
    alpha, beta = pairing(first, raw_complement), pairing(second, raw_complement)
    def square(s):
        value = raw_complement(s)[0]+beta*first(s)[0]-alpha*second(s)[0]
        return cubic.base.vacuum(s, 0)[0]*value**2
    norm = np.sqrt(quad(square, .1, .4, epsabs=1e-14, epsrel=1e-13)[0])
    if norm < 1e-12:
        raise ValueError('Complement profile degenerate')
    return float(alpha), float(beta), float(norm)


def complement(s):
    alpha, beta, norm = complement_parameters()
    value, derivative = raw_complement(s)
    p, dp = cubic.profiles(s, 0)
    return ((value+beta*p[..., 0]-alpha*p[..., 1])/norm,
            (derivative+beta*dp[..., 0]-alpha*dp[..., 1])/norm)


def linear_fields(n):
    h, nodes = .5/n, np.linspace(0, .5, n+1)
    fields = np.zeros((n+1, n+1, 5))
    fields[:, 0, :2], fields[0, :, 2:4] = cubic.profiles(nodes, 0)[0], cubic.profiles(nodes, 1)[0]
    fields[:, 0, 4] = complement(nodes)[0]
    for i, j in cubic.base.diagonals(n):
        x, _, xu, xv = cubic.base.vacuum((i+.5)*h, (j+.5)*h)
        low, east, north = fields[i, j], fields[i+1, j], fields[i, j+1]
        numerator = east+north-low-h/(4*x[:, None])*(xu[:, None]*(north-low-east)+xv[:, None]*(east-low-north))
        fields[i+1, j+1] = numerator/(1+h*(xu+xv)/(4*x))[:, None]
    return fields


def smeared_hierarchy(n):
    h, nodes, centers = .5/n, np.linspace(0, .5, n+1), (np.arange(n)+.5)*.5/n
    modes = linear_fields(n)
    linear = receiver(modes)
    _, fu, fv = cubic.cell_values(modes[..., :4], h)
    ysource = np.stack([-(fu[..., i]*fv[..., j]+fu[..., j]*fv[..., i])/4 for i, j in cubic.PAIRS], axis=-1)
    boundaries_x, boundaries_y = [], []
    for leg in (0, 1):
        jets = cubic.boundary_jets(nodes, leg)[0]
        z = np.zeros((n+1, len(cubic.PAIRS)))
        for p, (i, j) in enumerate(cubic.PAIRS):
            if i//2 == j//2 == leg:
                z[:, p] = jets[:, i%2, j%2]
        x0 = cubic.base.vacuum(nodes, 0)[0] if leg == 0 else cubic.base.vacuum(0, nodes)[0]
        boundaries_x.append(x0[:, None]*z)
        boundaries_y.append(z/2)
    y2 = cubic.integrate_cells(ysource, h, *boundaries_y)
    x0, y0, xu, xv = cubic.base.vacuum(centers[:, None], centers[None, :])
    x2 = cubic.integrate_cells(-2*np.exp(2*y0)[..., None]*cubic.cell_values(y2, h)[0], h, *boundaries_x)
    xm, x2u, x2v = cubic.cell_values(x2, h)
    ru, rv = x2u-xu[..., None]*xm/x0[..., None], x2v-xv[..., None]*xm/x0[..., None]
    source = np.zeros((n, n, len(cubic.TRIPLES)))
    for index, (i, j, k) in enumerate(cubic.TRIPLES):
        for pair, remaining in (((i, j), k), ((i, k), j), ((j, k), i)):
            position = cubic.PAIRS.index(tuple(sorted(pair)))
            source[..., index] -= (ru[..., position]*fv[..., remaining]+rv[..., position]*fu[..., remaining])/(2*x0)
    raw = receiver(cubic.forced_modes(source, n))
    corrected = raw.copy()
    for index, (i, j, k) in enumerate(cubic.TRIPLES):
        if i//2 == j//2 == k//2:
            matrix = cubic.form_matrix(i//2)
            corrected[index] -= .5*(linear[i]*matrix[j%2, k%2]+linear[j]*matrix[i%2, k%2]+linear[k]*matrix[i%2, j%2])
    return dict(n=n, receiver_constant=float(receiver(np.ones((n+1, n+1)))),
                linear=linear[:4].tolist(), complement_linear=float(linear[4]),
                raw_cubic=raw.tolist(), canonical_cubic=corrected.tolist())


def full_case(case):
    n, pattern, amplitude = case
    directions = {'u': [1, 0, 0, 0], 'v': [0, 0, 1, 0], 'plus': [1, 0, 1, 0], 'minus': [1, 0, -1, 0]}
    data = cubic.canonical_input(amplitude*np.array(directions[pattern]))
    fields = cubic.nonlinear(n, data)
    return dict(n=n, pattern=pattern, amplitude=amplitude, value=float(receiver(fields[..., 2])), min_x=float(fields[..., 0].min()))


def symbolic():
    d = sp.symbols('d0:4', real=True)
    epsilon, lam = sp.symbols('epsilon lambda', positive=True)
    pi = -sp.diag(sp.Matrix([[0, 1], [-1, 0]]), sp.Matrix([[0, 1], [-1, 0]]))
    generators = pi*sp.Matrix(d)
    coefficients = sp.symbols('T0:20')
    linear = sp.symbols('F0:4')
    polynomial = sum(f*x for f, x in zip(linear, d))
    for coefficient, triple in zip(coefficients, cubic.TRIPLES):
        divisor = math.prod(math.factorial(triple.count(i)) for i in set(triple))
        polynomial += coefficient*sp.prod(d[i] for i in triple)/divisor
    def adjoint(index, expression):
        # With a linear generator, the first Moyal term is exact, not a truncation.
        poisson = sum(sp.diff(generators[index], d[i])*pi[i, j]*sp.diff(expression, d[j]) for i in range(4) for j in range(4))
        commutator = sp.I*epsilon*poisson
        return sp.expand(sp.I*commutator/epsilon)
    residuals = {f'shift_{i}{j}': sp.simplify(adjoint(i, d[j])-int(i == j)) for i in range(4) for j in range(4)}
    for coefficient, triple in zip(coefficients, cubic.TRIPLES):
        result = polynomial
        for index in triple:
            result = adjoint(index, result)
        residuals['triple_'+''.join(map(str, triple))] = sp.simplify(result-coefficient)
    fifth = lam*d[0]**2*d[2]**3
    result = adjoint(0, adjoint(0, adjoint(2, fifth)))
    residuals['fifth_control'] = sp.simplify(result-6*lam*d[2]**2)
    residuals['same_cubic_jet'] = sp.diff(fifth, d[0], 2, d[2]).subs(dict.fromkeys(d, 0))
    return dict(all_zero=all(value == 0 for value in residuals.values()),
                residuals={key: str(value) for key, value in residuals.items()},
                quintic_change=str(result), poisson_matrix=[list(pi.row(i)) for i in range(4)])


def matrix_controls(case):
    cutoff, epsilon, linear, tensor = case
    lowering = np.diag(np.sqrt(np.arange(1, cutoff)), 1)
    q = np.sqrt(epsilon/2)*(lowering+lowering.T)
    p = -1j*np.sqrt(epsilon/2)*(lowering-lowering.T)
    unit = np.eye(cutoff)
    fields = [np.kron(q, unit), -np.kron(p, unit), np.kron(unit, q), -np.kron(unit, p)]
    identity = np.eye(cutoff**2)
    observable = sum(value*field for value, field in zip(linear, fields)).astype(complex)
    for value, triple in zip(tensor, cubic.TRIPLES):
        orderings = sorted(set(permutations(triple)))
        symmetrized = sum(fields[a]@fields[b]@fields[c] for a, b, c in orderings)/len(orderings)
        divisor = math.prod(math.factorial(triple.count(i)) for i in set(triple))
        observable += value*symmetrized/divisor
    generators = [sum(PI[i, j]*fields[j] for j in range(4)) for i in range(4)]
    low = np.array([i*cutoff+j for i in range(3) for j in range(3)])
    block = np.ix_(low, low)
    def adjoint(index, operator):
        g = generators[index]
        return 1j/epsilon*(g@operator-operator@g)
    errors = []
    mixed = None
    for target, triple in zip(tensor, cubic.TRIPLES):
        result = observable
        for index in triple:
            result = adjoint(index, result)
        errors.append(float(np.max(abs((result-target*identity)[block]))))
        if triple == (0, 0, 2):
            mixed = result
    fifth = fields[0]@fields[0]@fields[2]@fields[2]@fields[2]
    correction = adjoint(0, adjoint(0, adjoint(2, fifth)))
    expected = 6*fields[2]@fields[2]
    states = []
    for occupation in (0, 1):
        index = occupation*cutoff+occupation
        states.append(dict(occupation=occupation, cubic_002=float(mixed[index, index].real),
                           quintic_change=float(correction[index, index].real),
                           expected_quintic=6*epsilon*(occupation+.5),
                           receiver_variance=float((observable@observable)[index, index].real-abs(observable[index, index])**2)))
    displacement = np.array([.01, -.005, .008, .004])
    generator = sum(value*g for value, g in zip(displacement, generators))
    unitary = expm(-1j*generator/epsilon)
    shifted_errors = [float(abs((unitary.conj().T@field@unitary)[0, 0]-displacement[i])) for i, field in enumerate(fields)]
    defect = fields[0]@fields[1]-fields[1]@fields[0]-1j*epsilon*PI[0, 1]*identity
    return dict(cutoff=cutoff, epsilon=epsilon, max_cubic_block_error=max(errors),
                quintic_block_error=float(np.max(abs((correction-expected)[block]))),
                ccr_low_block_error=float(np.max(abs(defect[block]))),
                ccr_full_matrix_defect=float(np.max(abs(defect))),
                displaced_vacuum_mean_error=max(shifted_errors), states=states)


def calculate(workers):
    metadata, algebra = sources(), symbolic()
    # Convert exact SymPy integers only at the serialization boundary.
    algebra['poisson_matrix'] = [[int(value) for value in row] for row in algebra['poisson_matrix']]
    cases = [(n, pattern, amplitude) for n in (256, 512) for pattern in ('u', 'v', 'plus', 'minus') for amplitude in (.01, .005)]
    if workers == 1:
        hierarchies = list(map(smeared_hierarchy, (256, 512)))
        rows = list(map(full_case, cases))
    else:
        with ProcessPoolExecutor(max_workers=workers) as executor:
            hierarchies = list(executor.map(smeared_hierarchy, (256, 512)))
            rows = list(executor.map(full_case, cases))
    lookup = {(r['n'], r['pattern'], r['amplitude']): r['value'] for r in rows}
    comparisons = []
    for ref in hierarchies:
        for triple in ((0, 0, 2), (0, 2, 2)):
            estimates = []
            for a in (.01, .005):
                plus, minus = lookup[ref['n'], 'plus', a], lookup[ref['n'], 'minus', a]
                estimates.append(((plus-minus-2*lookup[ref['n'], 'v', a]) if triple == (0, 0, 2)
                                  else (plus+minus-2*lookup[ref['n'], 'u', a]))/a**3)
            extrapolated = (4*estimates[1]-estimates[0])/3
            expected = ref['canonical_cubic'][cubic.TRIPLES.index(triple)]
            comparisons.append(dict(n=ref['n'], triple=list(triple), expected=expected,
                                    estimates=estimates, extrapolated=extrapolated, error=abs(extrapolated-expected)))
    fine = hierarchies[-1]
    matrix_cases = [(n, e, fine['linear'], fine['canonical_cubic']) for n in (12, 16) for e in (.01, .0025)]
    if workers == 1:
        quantum = list(map(matrix_controls, matrix_cases))
    else:
        with ProcessPoolExecutor(max_workers=min(workers, 4)) as executor:
            quantum = list(executor.map(matrix_controls, matrix_cases))
    pairings = [float(pairing(basis_function(i), complement)) for i in (0, 1)]
    cutoff_difference = max(abs(quantum[i]['states'][j][key]-quantum[i+2]['states'][j][key])
                            for i in (0, 1) for j in (0, 1) for key in ('cubic_002', 'quintic_change', 'receiver_variance'))
    checks = dict(symbolic=algebra['all_zero'],
                  receiver_normalized=all(abs(r['receiver_constant']-1) < 1e-5 for r in hierarchies),
                  cubic_refinement=all(abs(a-b) < cubic.tolerance(b) for a, b in zip(hierarchies[0]['canonical_cubic'], fine['canonical_cubic'])),
                  mixed_full_response=all(r['error'] < cubic.tolerance(r['expected']) for r in comparisons),
                  complement_orthogonal=max(map(abs, pairings)) < 1e-10,
                  matrix_cubic=max(r['max_cubic_block_error'] for r in quantum) < 1e-9,
                  matrix_quintic=max(r['quintic_block_error'] for r in quantum) < 1e-9,
                  matrix_cutoff=cutoff_difference < 1e-9,
                  generator_sign=max(r['displaced_vacuum_mean_error'] for r in quantum) < 1e-9,
                  cutoff_defect_retained=all(r['ccr_full_matrix_defect'] > .01 for r in quantum),
                  positive_x=min(r['min_x'] for r in rows) > 0)
    return dict(status='CONDITIONAL_DISPLACEMENT_RESPONSE_NOT_FULL_NS5_QUANTUM_MAP',
                sources=metadata, parent_sha256=PARENT_SHA, script_sha256=cubic.base.sha(Path(__file__)),
                protocol_sha256=cubic.base.sha(PROTOCOL), versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__),
                requested_workers=workers, symbolic=algebra, receiver_integral=receiver_integral(),
                hierarchies=hierarchies, nonlinear=rows, comparisons=comparisons,
                complement=dict(parameters=list(complement_parameters()), pairings=pairings,
                                normalization='weighted u-boundary L2 norm1, not canonical occupation'),
                quantum_controls=quantum, cutoff_difference=cutoff_difference,
                checks=checks, all_checks_pass=all(checks.values()),
                limitations=['Quantized cubic polynomial is an algebra control, not a derived full NS5 Heisenberg operator.',
                             'Quintic lambda1 is a counterexample control, not a computed NS5 interaction.',
                             'Symplectic complement is a real input direction, not a specified environment quantum state.',
                             'Receiver is smooth in the anchored chart; full gravitational quantum dressing remains open.',
                             'No state-dependent quantum correlation, entanglement prediction or new-physics claim.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-sources', action='store_true')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=16, choices=range(1, 33))
    args = parser.parse_args()
    sources(args.fetch_sources)
    result = calculate(args.workers)
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Quantum-map report replay differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'hierarchies', 'comparisons', 'complement', 'quantum_controls')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Quantum map gate failed; report retained')
