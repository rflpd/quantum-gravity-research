# Local Wick phases and action-convention audit

## What was checked

This is a local kinematic and classical-action check, not a completed
Lorentzian continuation of the loop calculation. It ran separately while
the frozen matrix runner continued unchanged.

Fix t_L=-i*tau. Pulling back a covariant tensor contributes -i per time
index, including each derivative index because the coordinate change is
linear. Consequently the original six-profile jet slots transform by

```
x_E[name,nt,nr] = (-i)^(nt+offset[name]) * x_L[name,nt,nr]
offset[h0] = offset[p0] = 1
offset[h1] = offset[p1] = offset[G] = offset[s] = 0
```

Call this diagonal map D. The extra factors for h0 and p0 are essential:
these profiles multiply metric or potential components with a covariant
time index. This is a coordinate pullback, not a new interaction or theory.
For the existing local U(1) quotient Q, QD=D_reduced*Q; its high-order
p1-p0 combination has the same phase on both terms. Real unit conversions
commute with D. Squaring D reproduces the time-reflection signs already
used in the structural zero mask.

The primitive jet ansatz is affine. Its local complex extension can therefore
be evaluated as P_E(Re x)+i*(P_E(Im x)-P_E(0)). This uses the unchanged real
primitive functions on small real fixtures; it does not send complex metrics
through the positive-definite Cholesky loop evaluator. The existing rejection
of complex input remains intact. This construction is not a general complex
metric evaluator or a proof that a proper-time contour can be rotated.

At the two existing small six-field fixtures, all components of g,g1,g2,
a1,a2,a3 match direct Lorentzian tensor pullback, with zero residual at
60-digit arithmetic. The local analytic Maxwell density satisfies

```
L_E(D*x) = -L_L(x)
```

at both fixtures. A pure electric p0,r second-variation test also satisfies
this identity to1e-40 relative; leaving out its covector phase instead
produces a relative discrepancy greater than1. Both the affine tensor
extension and the separate Lorentzian Maxwell routine are used in the check.

## Important source sign distinction

Our standard convention is exp(i*S_L)=exp(-S_E), hence S_E=-i*S_L|Wick.
With dt_L=-i*d_tau, this yields the minus sign between local densities
above. Tong's author-hosted gauge-theory notes use tau=it in section2.3.2,
printed pages56-57. The local Maxwell calculation independently fixes the
sign rather than relying on extracted PDF minus signs.
[Tong, Gauge Theory, chapter2](https://davidtong.org/pdfs/teaching/gauge-theory/gauge2.pdf).

The loop source uses a different name/sign for its Euclidean effective
action: Gamma=log Z, with a negative Euclidean Maxwell tree term. Its
section2 footnote2 explicitly flags this convention; section4 has the
negative spinor prefactor. Thus Gamma_source=-S_E in the standard convention.
[Bastianelli, Davila and Schubert, section2 footnote2 and section4](https://arxiv.org/html/0812.4849v1).

For bookkeeping only, let J denote the integrated raw kernel in a consistent
unit convention and let C>0 collect the magnitude of its physical prefactor,
including the required dimensional factors. Then the sign chain is

```
Gamma_source = -C*J
S_E          = +C*J
L_L(x)       = -C*J_density(D*x)
H_L          = -C*D^T*H_J*D
```

This last line is a CONDITIONAL local quadratic-action relation: it assumes
the complete normalized local action is matched and continued consistently.
It is a transpose, not a complex-conjugate transpose, because this is a
Taylor bilinear in field jets before a real-field Fourier pairing is imposed.
Equivalently, starting with the conventional Euclidean action Hessian gives
H_L=-D^T*H_SE*D, whereas starting with the source's Gamma Hessian gives
H_L=+D^T*H_Gamma*D. Confusing these two would introduce an extra sign.

No existing kernel value or physical prediction has been flipped: current
matrix results omit C and are not physical action Hessians yet. The actual
numeric dimensional prefactor, weak-Lorentzian matching and continuation
remain separate tasks. This audit prevents treating the word "Euclidean"
as sufficient to identify an action sign.

## Limits

The real magnetic proper-time interchange argument does not automatically
extend to arbitrary complex perturbations. Electric-field pole prescriptions
and nonperturbative imaginary contributions need separate treatment; the
source introduction explains this distinction. A finite jet phase check
cannot establish a retarded kernel or pair-production rate.
[Bastianelli et al., introduction](https://arxiv.org/html/0812.4849v1).

No Fourier prescription, horizon boundary condition, corrected background,
constraint/order reduction, conserved physical flux or observable is produced.
The quotient coordinates are still local jets, not independent global fields.
No new physics or discovery is claimed.

## Reproduction

Runner `scripts/allfield_wick_phases.py`; contract
`docs/allfield_wick_phase_contract_20260924.md`; receipt
`data/derived/allfield-wick-phases-v1/checks.json`.
Two serial fixtures completed in0.122s. All3 focused tests passed in0.365s:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_wick_phases
```

Tests check quotient/phase compatibility, phase-square reflection, lift
compatibility, the electric sign negative control, unchanged real validator,
source hashes and fresh replay of both tensor/Maxwell fixture audits.
They do not test the conditional loop-action relation as a physical operator.
All inherited frozen sources were verified and left untouched. The1MiB cap
and100GiB reserve passed. Web sources were browsed, not retained as new raw
data; the scientific download ledger remains4,375,978,153 bytes.

The Cambridge-hosted Tong pages timed out or returned502; the author's
davidtong.org PDF text was successfully inspected instead. PDF screenshot
retrieval failed. No image-based equation verification is claimed. The
source's explicit Euclidean sign footnote was checked in the arXiv HTML.
The overall research goal and production NO-GO remain unchanged.
