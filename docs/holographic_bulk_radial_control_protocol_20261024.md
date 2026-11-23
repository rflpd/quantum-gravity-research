# Radial response control protocol

2026-10-24. Previous turn classification: progress. It integrated the
completed Gaussian-ledger review, verified 47 frozen hashes, and updated
the authoritative closeout and handoffs. Full reconstruction remains open.
This bounded test addresses the active goal's common response and boundary
requirements; it does not start a large matter or entropy calculation.

The candidate is fixed in
[the prospective memo](holographic_bulk_radial_hilbert_next_20261024.md).
The separate model reviews will challenge its Hilbert-space assumptions
and boundary identity. This protocol tests its independent conformal
Fourier controls without using a fitted target. Fourier amplitudes below
are densities, not globally L2 plane sources by themselves.

Set G=1, kappa=8pi. Use psi_a=z^2 exp(-az) exp(ipx) and
T_a=E[2psi_a g]/kappa, with a,b in {0.7,1.3,2.1}, p in {0.2,1,2.4}.
All 27 ordered parameter triples are retained. Define R, Q, sigma, epsilon
and boundary correction exactly as in the candidate memo. Test both
chi_m(s)=exp(-s) sum_{j=0}^m s^j/j!, m=2,3.

Build the full linearized Einstein operator independently from the
background connection and its metric variation, including inverse-metric
variation in the Ricci scalar. It must annihilate each explicit full gauge
correction symbolically and recover all six prescribed source components
for both the conformal and radial metrics. Omitting the normal cutoff
components and merely subtracting Q are retained wrong-limit controls.

For each triple integrate the Hermitian Fourier density
integral_0^infinity dz sum_ab conjugate(T_a,ab) H_b,ab / z,
where H=z^2 h. The sum includes both symmetric mixed components.
Compare the conformal metric, bare radial metric plus boundary correction,
and each full cutoff metric against the fixed closed expression

```
B_ab= -12/kappa * (a^2+4ab+b^2+2p^2)/(a+b)^4.
boundary_ab= -12/(kappa b^2)-18p^2/(kappa b^4).
```

No real cosine factor1/2 is inserted in this complex mode convention.
Use scipy adaptive quadrature with epsabs=epsrel=2e-11, limit250.
Report its returned estimate as an algorithm diagnostic, not a rigorous
global error bound. Use error |x-y|/(1+|x|+|y|). Requirements fixed before
execution:

1. All symbolic conformal/radial/gauge Einstein residuals are exactly zero.
2. Both wrong-metric controls have a nonzero symbolic residual.
3. Direct conformal, radial-plus-boundary, both cutoff and gauge-only
   pairings match their respective formulas with error below2e-9.
4. Completed pairings are reciprocal under a<->b below2e-9.
5. Both cutoff profiles agree below2e-9.
6. At least one bare radial pairing fails the target by more than1e-3;
   record all bare discrepancies without replacing them by corrected ones.
7. Inputs retain their frozen hashes throughout execution.

Write exclusively to data/derived/holographic-bulk-radial-control-v1.
The script writes the symbolic record and complete per-case values with
hashes, timing and scope exclusions. No regulator removal, actual-source
response, physical contour, modular surface or entropy follows from passing
these mode controls. No previously failed artifact is overwritten.
