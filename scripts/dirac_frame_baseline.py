"""Compare ordinary-origin residual with the source's conservative baseline."""
import json
from pathlib import Path
import numpy as np
from scripts.dirac_translation_gate import BETA, positive_spinor, dissipator_kernel

ROOT = Path(__file__).resolve().parents[1]


def compare(momentum, length, shift=.37):
    u = positive_spinor(momentum)
    rho = np.outer(u, u.conj())
    # Hold force lambda*hbar/ell fixed with hbar=m=g=1.
    rate = length
    delta = dissipator_kernel(rho, shift, shift, length, rate)
    baseline = -1j*shift*(BETA[:, None]-BETA[None, :])*rho
    purity_rate_change = float(2*np.trace(rho@delta).real)
    return dict(momentum=momentum, ell=length,
                dissipative_origin_residual=float(np.linalg.norm(delta)),
                conservative_origin_residual=float(np.linalg.norm(baseline)),
                residual_after_baseline_subtraction=float(np.linalg.norm(delta-baseline)),
                local_purity_rate_change=purity_rate_change)


def main():
    result = dict(scope='Internal kernel witness at z=zprime=0; not full wavepacket purity or frame transformation',
                  rows=[compare(p, ell) for p in (1., .001) for ell in (1., 10., 100., 1000.)])
    out = ROOT/'data/derived/dirac-frame-baseline-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
