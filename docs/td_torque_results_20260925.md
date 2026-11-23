# TD Torque Kernel Controls

Derived from the declared Gaussian least-decoherence generator:
`Q_tau = G hbar I_sigma`, with positive Fourier quadratic form and one-sided
white torque PSD `2 Q_tau`. See `td_torque_derivation_20260925.md` for
assumptions, equations, units and limits. This is model reproduction, not a
new law or independently externally reviewed finding.

Three fixed dimensionless fixtures passed independent position-space versus
Fourier-space calculations:

| Fixture | Fourier order40 | Position extrapolation |
| --- | --- | --- |
| Off-axis unit point | 0.09403159725795883 | 0.09403159725795891 |
| On-axis point | 0 | 0 |
| Asymmetric pair | 0.07509666370398824 | 0.07509666370398821 |

Order24/40 differences are below 1.2e-12. Off-axis analytic value is
1/(6 sqrt(pi))=0.09403159725795938. Four new unit tests pass, including mass
scaling and invalid mass rejection. These are small smooth numerical controls,
not convergence evidence for the experimental wedge apparatus.

Immutable output: `data/derived/td-torque-kernel-v1/checks.json`, with fixture
definitions, hashes, both finite-angle estimates and quadrature orders.
Runner: `scripts/td_torque_kernel.py`. Tests: `tests.test_td_torque_kernel`.
No experimental bound, source geometry optimization or parameter scan.

Next compare Lee's reported torque-noise convention and frequency dependence
with the derived PSD. A quoted thermal budget alone does not establish a
confidence-level limit. Preserve the closed force-replay decision; no missing
run positions were restored by this calculation. All processes completed.
