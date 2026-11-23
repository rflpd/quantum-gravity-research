# Consolidated Dirac Covariance Claim

## Narrow Conclusion

The literal ordinary-spatial-translation claim made for the full-spinor
dissipator in Eq.4.20 of arXiv:2307.00170 is contradicted by an explicit kernel
calculation and a normalized positive-free-energy wavepacket. The cited
construction inspected here does not justify replacing its numerical
momentum-transfer vector with an arbitrary Hermitian matrix in one exponential.
This is a locally checked technical observation, not an independently reviewed
correction, a new gravitational theory, or evidence against GR.

Previous turn was progress: the conservative comparison narrowed interpretation.
This turn supplies the missing reference-level distinction. No new experiment,
fit or enlarged witness scan was run.

## Reference Audit

The Dirac paper cites Zhdanov, Bondar and Seideman, PRL119 170402 (2017), as
reference 67. In [arXiv:1706.00341v2](https://arxiv.org/html/1706.00341v2),
Lemma 1, Eq.3b and the following definitions use real numerical vectors kappa
in exp(-i*kappa*x). This passage does not assert the matrix-C generalization.
We did not inspect all six older cited sources or reconstruct Holevo's proof.

The same authors' [internal-state extension, arXiv:1810.00614v1](https://arxiv.org/pdf/1810.00614v1),
Sec. II Eqs.3c-3d, is especially relevant: it states covariance as
[p,D(rho)]=D([p,rho]) and permits matrix-valued f_k(p), while kappa_k remains
a real vector. Thus internal indices belong in the amplitude of each channel,
not automatically in that channel's momentum-transfer character. This is a
statement about the inspected representation, not a uniqueness claim for every
possible Lindblad representation or relativistic symmetry group.

Both sources are retained by `scripts/dirac_covariance_sources.py` under
`data/raw/dirac-covariance-sources-v1/`, with receipts. Total 757,460 bytes.
The 2018 PDF was accessible locally after the browser failed. SHA256:
58605da2e2c678d531a6265d5551e7b378bd7c657677aef5b367696877ed3a8e.

## Reproducible Claim

Let ordinary translations act on the spatial Hilbert space and trivially on
the Dirac index, at fixed g, sigma and time coordinate. Set ell=x0*sigma,
lambda=mg*ell/hbar. For beta eigenvalues s,s', the shifted-minus-original
dissipator kernel equals

    lambda*exp[-i*(s*z-s'*z')/ell]
      * {exp[-i*(s-s')*a/ell]-1} * rho_(s,s')(z,z').

It does not vanish in general when s differs from s'. A scalar phase would
cancel in a dissipator; the beta-dependent rotation does not. The free kinetic
and mass Hamiltonian is translation invariant and cannot cancel this.

The normalized packet in `dirac_packet_gate_20260925.md` establishes the issue
without requiring a negative-free-energy admixture or spatial-grid artifacts.
Its exact residual norm is lambda*sqrt(8*Pplus*Pminus)*abs(sin(a/ell)).
Beta-diagonal and scalar-beta controls vanish. Ten tests across the kernel,
packet and conservative comparison pass. These are internal analytic/numerical
cross-checks; external scientific review remains missing.

## Why Splitting The Jump Is Not An Automatic Repair

With beta projectors P+ and P-, the original jump is
U=exp(-iz/ell)P+ + exp(+iz/ell)P-. Although each summand has a scalar
translation phase, D[sum L_s] is generally not sum D[L_s]. The former contains
cross-channel coherence terms. Splitting it changes the dynamics and must be
checked against the intended conservative limit rather than presented as an
equivalent representation. No repaired physical model has been established.

## Baseline And Domain Limits

The paper's conservative target H_c=H_free+beta*mg*z also changes under ordinary
translations by beta*mg*a, which is not scalar on the full spinor space.
Our source-frame audit explains why this cannot be promoted to an equivalence-
principle violation: reanchoring a Rindler observer also changes clock and g.
The model discards a redshift term; no laboratory truncation-error bound has
been computed. Low-energy projected dynamics are not interchangeable with
the full-spinor equations being checked. No observational consequence follows.

## Next Decisive Question

Before attempting a repair, check whether fixed ordinary translation covariance
and convergence to this conservative target can coexist on the same full-state
domain. Covariance is preserved under a sufficiently strong, statewise generator
limit: if every L_sigma commutes with translation and L_sigma(rho) converges
for rho and its translate, the limit must commute too. The target above does
not for general beta-coherent rho. Formalize the common-domain assumptions and
verify the split-channel limit. This can determine which requirement must
change, without inventing an arbitrary new coupling or another data search.
No broader impossibility theorem, novelty or completed discovery goal is claimed.
