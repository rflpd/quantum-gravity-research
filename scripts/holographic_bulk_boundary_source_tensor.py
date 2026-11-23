"""General explicit heat-source metric tensor at fixed scalar insertion."""
import argparse
import json
import numpy as np
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-boundary-source-tensor-v1/report.json'


def spectral(order):
    frequencies = np.fft.fftfreq(order, d=1/order)
    derivative = np.fft.ifft(1j*frequencies[:, None]*np.fft.fft(np.eye(order), axis=0), axis=0).real
    return np.kron(derivative, np.eye(order)), np.kron(np.eye(order), derivative)


def audit(order):
    x, y = np.meshgrid(np.arange(order)*2*np.pi/order,
                       np.arange(order)*2*np.pi/order, indexing='ij')
    x, y = x.ravel(), y.ravel()
    derivatives = spectral(order)
    laplace = sum(D@D for D in derivatives)
    eigenvalues, eigenvectors = np.linalg.eigh(laplace)
    time = .16**2/2
    def heat(t, vector):
        return eigenvectors@(np.exp(t*eigenvalues)*(eigenvectors.T@vector))
    J = .8+.2*np.cos(x-y)
    chi = 1+.1*np.cos(y)
    O = np.cos(x)+.4*np.sin(2*y)+.2
    f = chi*O
    h = np.zeros((len(x), 2, 2))
    h[:, 0, 0] = .3+.2*np.cos(x)
    h[:, 1, 1] = .1+.2*np.cos(y)
    h[:, 0, 1] = h[:, 1, 0] = .15*np.sin(x+y)
    trace = np.trace(h, axis1=1, axis2=2)
    b = J*heat(time, f)
    endpoint = np.zeros_like(h)
    for i in range(2):
        endpoint[:, i, i] = f*heat(time, b)/2
    tensor = endpoint.copy()
    nodes, weights = leggauss(20)
    for node, weight in zip(nodes, weights):
        t, w = time*(node+1)/2, time*weight/2
        p, q = heat(time-t, b), heat(t, f)
        dp = np.stack([D@p for D in derivatives], axis=1)
        dq = np.stack([D@q for D in derivatives], axis=1)
        term = (dp[:, :, None]*dq[:, None, :]+dq[:, :, None]*dp[:, None, :])/2
        product_laplacian = laplace@(p*q)
        for i in range(2):
            term[:, i, i] -= product_laplacian/4
        tensor += 2*w*term
    measure = (2*np.pi/order)**2
    predicted = measure*np.sum(tensor*h)
    endpoint_pairing = measure*np.sum(endpoint*h)

    def exact(epsilon):
        metric = np.eye(2)[None, :, :]+epsilon*h
        determinant = np.linalg.det(metric)
        inverse = np.linalg.inv(metric)
        invU = determinant**-.25
        operator = np.zeros_like(laplace)
        for i in range(2):
            for j in range(2):
                coefficient = np.sqrt(determinant)*inverse[:, i, j]
                operator += (derivatives[i]*coefficient[None, :])@derivatives[j]
        operator = invU[:, None]*operator*invU[None, :]
        evolved = expm(time*operator)@(determinant**.25*f)
        return float(measure*np.dot(evolved, J*evolved))

    step = 1e-5
    measured = (exact(step)-exact(-step))/(2*step)
    # The weak-form half-density variation is exact for these finite matrices.
    dL = -.25*(trace[:, None]*laplace+laplace*trace[None, :])
    for i in range(2):
        for j in range(2):
            coefficient = .5*trace*(i == j)-h[:, i, j]
            dL += (derivatives[i]*coefficient[None, :])@derivatives[j]
    strong = -sum((derivatives[i]*h[:, i, j][None, :])@derivatives[j]
                  for i in range(2) for j in range(2))
    strong -= np.diag(laplace@trace)/4
    # Product rules need only hold on the resolved smooth test functions.
    weak_strong = float(np.linalg.norm((dL-strong)@f))
    return dict(order=order, predicted=float(predicted), measured=measured,
                relative_error=float(abs(predicted-measured)/abs(measured)),
                endpoint=float(endpoint_pairing),
                heat=float(predicted-endpoint_pairing),
                omitted_endpoint_relative=float(abs(endpoint_pairing)/abs(measured)),
                weak_strong_on_profile=weak_strong)


def make_report():
    runs = [audit(n) for n in (13, 17)]
    gates = dict(variation=max(r['relative_error'] for r in runs)<1e-6,
                 resolution=abs(runs[0]['predicted']/runs[1]['predicted']-1)<1e-8,
                 endpoint_negative=min(r['omitted_endpoint_relative'] for r in runs)>.01,
                 resolved_product_rule=max(r['weak_strong_on_profile'] for r in runs)<1e-10)
    paths = ['scripts/holographic_bulk_boundary_source_tensor.py',
             'tests/test_holographic_bulk_boundary_source_tensor.py',
             'docs/holographic_bulk_boundary_source_tensor_protocol_20261014.md']
    return dict(runs=runs, gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Explicit source metric tensor at fixed scalar O; no normal/reference/covariance response.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
    else:
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report, indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Boundary source tensor gates failed; report retained')
