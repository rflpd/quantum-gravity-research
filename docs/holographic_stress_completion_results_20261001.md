# Physical completion comparison

Date: 2026-10-01. The previous goal turn made progress by proving the
two-observable one-contact exclusion. This batch tests what the comparison
target represents, without changing the minimal action or fitting a coupling.
The active goal is not complete: community-open qualification remains partial.

## Result

An explicit sum S of three Ward-normalized stress blocks reproduces the
stipulated formal target K=-9, a1=-36 exactly. It does not define a physical
single-valued Euclidean scalar four-point function: continuing it around a
closed loop can change its value. The full exchange F1 constructed earlier
does return to its original value. Thus their agreement on the stress
normalization does not justify identifying their lowest scalar data.

This is evidence for the importance of the omitted completion terms, not
a violation of gravity or quantum mechanics. We have not identified S with
the entire finite-c VMFT construction, nor proved that the difference from
S is the unique possible completion. The general distinction between
vacuum blocks and full exchange is already published in
[1811.05710v4, section 3.1 and section 5.1 footnote 25](https://arxiv.org/html/1811.05710v4).

## Independent checks

The [target audit](holographic_scalar_target_review_20261001.md) verifies
that the second observable is commensurable under the specified assumptions.
The unit-leading global and Virasoro blocks assign the same squared OPE
coefficient to the isolated lowest primary. The direct stress descendant
at z^3 has already been subtracted. Fixing the physical external dimension
adds no finite correction because the leading free scalar coefficient is
2 independently of that dimension.

Source attribution needs care: the literal unsquared ratio in 2107's
(2.34) and its coefficient stated in (2.36) are not the same expansion.
The stipulated target follows from two chiral residues and one identical
scalar multiplicity, 2r^2, and agrees with (2.36). We do not silently use
2r, infer authorial intent, or claim a publication error. The audit gives
page/equation references, retained PDF hashes and a separate elementary
crossed-block check of the finite constant.

The [parent argument](holographic_stress_completion_argument_20261001.md)
and [independent continuation review](holographic_stress_completion_review_20261001.md)
derive, at D=3/2 and b=conjugate(z),

```text
delta S = 8pi i D^2 (z-b) [1/U-U^D], U=|z|^2,
```

for z winding once counterclockwise around 1 but not around 0. At the
basepoint z=1+i/2 the change is 18pi[5sqrt(5)/8-4/5]>0. This analytic
witness disproves single-valuedness; no numerical error bar is needed.
Opposite chiral branches are essential. Resetting every logarithm to its
principal value hides the winding and introduces a cusp instead.

Section 7 of the continuation review supplies the stronger full-exchange
proof, after the parent argument/report were frozen. The complete fixed
Mellin inverse is absolutely convergent and real analytic throughout
positive U,V. Gamma decay dominates its spectral sum and polynomial
insertions uniformly on compact positive sets. The explicit pole term
has a removable singularity at V=1. The three exchange maps and real
prefactors preserve this domain. Therefore a closed nonsingular Euclidean
loop has delta F1=0, and R=F1-S obeys delta R=-delta S.

This establishes a property of the adopted perturbative representation;
it is not a finite-G or microscopic UV-completion proof. Its local analytic
continuation justification is stronger than merely evaluating the same
positive invariants at two endpoints. No full-loop numerical integration
was used or needed.

## Lowest scalar contribution of the omitted terms

Combining the new stress-block expansion with the previous independent
full-exchange residue calculation gives

```text
R(z,z) = z^3 [9 log z + delta a1] + o(z^3),
delta K = 9/2,
delta a1 in [21.1715536156,21.1717396610].
```

The interval is an exact rational certificate shifted by 36, with outward
decimal rendering. The same contact-invariant gap as before remains in
[23.6248521157,23.6250381612]. This is a reexpression of that comparison,
not an independent second determination of the full exchange coefficient.
A single-valued local contact cannot cancel the monodromy of S at the
function level, either. Neither statement rules out arbitrary other
interactions or all theories sharing those two scalar numbers.

## Reproduction and checks

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_stress_completion.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_stress_completion.py'
```

The [report](../data/derived/holographic-stress-completion-v1/report.json)
has SHA-256
`1ca529c22aa596e43b730ec4f541c92fdf94a9957f474868dfc9ca6fba1b83f3`.
It retains script, argument and upstream hashes, six diagonal diagnostics,
twelve loop diagnostics, the branch-reset negative control and scope flags.
The later full-E analytic proof is in the review, not retroactively claimed
to be part of this report's original hashed argument.

All six new tests and report replay pass. The broader suites pass 280 tests:
203 holographic, 67 entropy and 10 citation tests. The loop diagnostics use
three radii, two orientations and two meshes. Their largest discrepancy
from the analytic formula is 2.85e-14 (rounded up), an observed floating
difference, not a certified numerical error bound. The full-minus-block
finite estimate rises from 20.65538 at z=.03 to 21.16289 at z=.0001,
consistent with the derived limit but not used to fit or certify it.

The two reviews are independent agent checks, not external peer review.
No failed scientific check was suppressed, and no old artifact was replaced.

## Bounded literature pass and next gate

Fresh primary-source inspection confirmed the already known VMFT/full-EFT
distinction. Searches included "AdS3 graviton spin zero anomalous dimension",
"Virasoro mean field OPE coefficients finite spin", "2107.07516 correction
OPE", "interacting bulk entanglement AdS3 scalar quantum extremal",
"Bootstrapping Quantum Extremal Surfaces II", and "graviton exchange
single-valued AdS3 scalar". Search silence is not evidence of absence.

The [2024 scalar precision study](https://link.springer.com/article/10.1007/JHEP10(2024)189)
was recognized as prior material, not a new discovery; see the existing
[overlap audit](holographic_precision_overlap_20261001.md). A linked
[June 2026 vector study](https://link.springer.com/article/10.1007/JHEP06(2026)280)
was screened only at publisher abstract/reference level. It treats massive
spin-one excitations and reports an edge-mode interpretation tension in a
massless limit. That is a separate lead, not evidence resolving our scalar
coefficient or a reason to silently switch fields. No new PDF archive or
full-paper claim is made for that lead.

Decision: retain the scalar comparison as a narrow technical review
candidate; do not advertise it as novel physics. A source-grounded physical
completion realizing the formal pair remains unidentified. The next useful
step is to connect the now-qualified finite scalar coefficient to the
specified quantum-entropy observable with an explicit remainder, and
present the comparison as a checkable model question. Shared-input entropy
consequences must not be described as independent confirmation. Current
community-open qualification, moving numerical error coverage and finite-G
remainder control are not upgraded by this batch. No external contact.
