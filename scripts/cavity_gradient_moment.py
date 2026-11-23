"""Known Gaussian-wave moment control; no observations or coupling limits."""
import hashlib
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss


def check():
    # Dimensionless velocity: unit component dispersion and fixed illustrative wind.
    nodes, weights = hermgauss(12)
    grids = np.meshgrid(nodes, nodes, nodes, indexing='ij')
    velocities = np.column_stack([g.ravel() for g in grids])*np.sqrt(2)
    wind = np.array([0., 0., np.sqrt(2)])
    velocities += wind
    w = np.einsum('i,j,k->ijk', weights, weights, weights).ravel()/np.pi**1.5
    moment = (velocities.T*w)@velocities
    expected = np.eye(3)+np.outer(wind, wind)
    np.testing.assert_allclose(moment, expected, rtol=0, atol=2e-14)
    rows = []
    for axis in np.eye(3):
        projection = velocities@axis
        variance = float(axis@expected@axis)
        errors = []
        for h in [1e-2, 1e-3]:
            # Exact two-point difference variance divided by squared separation.
            exact = float(w@(4*np.sin(h*projection/2)**2)/h**2)
            analytic = 2*(1-np.exp(-h*h/2)*np.cos(h*(axis@wind)))/h**2
            np.testing.assert_allclose(exact, analytic, rtol=0, atol=5e-10)
            errors.append(abs(exact-variance))
        assert errors[1] < errors[0]/90
        rows.append({'axis': axis.tolist(), 'gradient_variance': variance,
                     'mean_wind_only_variance': float((axis@wind)**2),
                     'finite_separation_errors': errors})
    return {'scope': 'Illustrative untruncated Gaussian random-phase field; known moment identity, not data or a paper refutation',
            'moment': moment.tolist(), 'eigenvalues': np.linalg.eigvalsh(moment).tolist(),
            'wind': wind.tolist(), 'component_dispersion': 1., 'rows': rows}


def main():
    result = check()
    result['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/cavity-gradient-moment-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
