"""Check the non-equivalence of coherent and split beta-sector jumps."""
import json
from pathlib import Path
import numpy as np
from scripts.dirac_translation_gate import BETA, positive_spinor, dissipator_kernel

ROOT = Path(__file__).resolve().parents[1]


def split_kernel(rho, z, zp, length=1., rate=1.):
    result = -rate*rho.copy()
    for sign in (1., -1.):
        mask = (BETA == sign).astype(float)
        result += rate*np.exp(-1j*sign*(z-zp)/length)*mask[:, None]*rho*mask[None, :]
    return result


def main():
    u = positive_spinor()
    rho = np.outer(u, u.conj()).astype(complex)
    rows = []
    for ell in (1., 10., 100.):
        # Fixed hbar=m=g=1 implies rate=ell.
        split = split_kernel(rho, 0, 0, ell, ell)
        coherent = dissipator_kernel(rho, 0, 0, ell, ell)
        shifted = split_kernel(rho, .57, -.03, ell, ell)
        base = split_kernel(rho, .2, -.4, ell, ell)
        rows.append(dict(ell=ell, split_off_diagonal_real=float(split[0, 2].real),
                         expected_off_diagonal_real=float(-ell*rho[0, 2].real),
                         coherent_origin_norm=float(np.linalg.norm(coherent)),
                         split_origin_norm=float(np.linalg.norm(split)),
                         split_covariance_residual=float(np.linalg.norm(shifted-base))))
    out = ROOT/'data/derived/dirac-split-gate-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(dict(rows=rows, scope='Kernel algebra, not experimental prediction'), indent=2)+'\n')
    print(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
