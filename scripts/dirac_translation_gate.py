"""Pointwise kernel audit of Dirac DFEG Eq.4.20, not a spatial discretization."""
import hashlib
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
BETA = np.array([1., 1., -1., -1.])


def dissipator_kernel(rho, z, zp, length=1., rate=1., beta=BETA):
    left = np.exp(-1j*beta*z/length)
    right = np.exp(1j*beta*zp/length)
    return rate*(left[:, None]*rho*right[None, :]-rho)


def predicted_difference(rho, z, zp, shift, length=1., rate=1.):
    phase = BETA[:, None]*z-BETA[None, :]*zp
    delta = (BETA[:, None]-BETA[None, :])*shift
    return rate*np.exp(-1j*phase/length)*np.expm1(-1j*delta/length)*rho


def positive_spinor(p=1., mass=1.):
    energy = np.hypot(p, mass)
    return np.array([np.sqrt((energy+mass)/(2*energy)), 0.,
                     p/np.sqrt(2*energy*(energy+mass)), 0.])


def main():
    source = ROOT/'data/raw/entropic-prior-sources-v1/dirac.pdf'
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != '72176d543ddbb18bf55ada680709baa923499a7532d36b9c39a82308e56d979a':
        raise ValueError('Source checksum mismatch')
    u = positive_spinor()
    rho = np.outer(u, u.conj())
    shift = 0.37
    difference = dissipator_kernel(rho, shift, shift)-dissipator_kernel(rho, 0, 0)
    predicted = predicted_difference(rho, 0, 0, shift)
    diagonal = np.diag(np.diag(rho))
    control = dissipator_kernel(diagonal, shift, shift)-dissipator_kernel(diagonal, 0, 0)
    out = ROOT/'data/derived/dirac-translation-gate-v1'
    out.mkdir(exist_ok=False)
    result = dict(source_sha256=digest, length=1, rate=1, shift=shift,
                  norm_spinor=float(np.linalg.norm(u)),
                  kernel_residual_frobenius=float(np.linalg.norm(difference)),
                  analytic_agreement_max=float(np.max(abs(difference-predicted))),
                  beta_diagonal_control=float(np.linalg.norm(control)),
                  interpretation='Ordinary spatial translation fails for unrestricted beta-coherent kernel; no experimental or universal gravity claim')
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
