# Scalar Pair Reconstruction of the Prepared Metric

October 4, 2026. The actual prepared matter state now independently
reproduces the stress tensor and constrained metric previously obtained
from F_J. This identifies a leading vacuum-to-two-scalar matrix element;
it is not a complete metric operator, physical graviton cut, entropy
correction, or order-G state dictionary. The full goal remains active.

## What Changed

Previously the local Einstein test took kappa H[F_J]/(16pi) as its matter
source. This batch constructs the source directly from canonically
normalized scalar creation/annihilation modes and the ACTUAL compact
preparation coefficients. It never calls H[F_J] to construct that stress.
The Hessian formula is used only as an independently evaluated target.
The resulting stress is integrated to reconstruct the areal metric.

All seven prospective gates and a fresh complete replay pass. Eight new
focused tests and the full321-test bulk regression pass (111.868 seconds;
the eight are included, not additive). All11 local input hashes are
checked. This is model validation of a leading matter contribution, not
a novelty or empirical discovery claim.

## Canonical State and Stress

Use Delta=3/2, m^2=-3/4 and the frozen Jacobi modes, whose Klein-Gordon
normalization and boundary coefficient were independently checked in the
[source derivation](holographic_bulk_source_argument_20261001.md).
Labels (p,q) have energy omega=Delta+p+q and spin ell=p-q. The actual
compact profile gives the Laplace moment M(E), including the gap1/2.

```text
|psi1> = (1/2) sum_ab K_ab a_a^dagger a_b^dagger |0>,
K_ab = -sqrt(2) c_a c_b M(omega_a+omega_b) delta_(ell_a+ell_b,0),
S_mn(u,v) = (d_m u d_n v+d_m v d_n u)/2
           -g_mn[(du.dv)+m^2 uv]/2,
delta<T_mn> = 2 Re sum_ordered_ab K_ab S_mn(u_a,u_b).
```

S is the aa coefficient of the canonical vacuum-normal-ordered real-scalar
stress tensor. The factor1/2 in the ket cancels the two bosonic contractions.
The final factor2 includes the reflected bra. Neither a distinguishable-
particle convention nor a second identical-particle factor is appropriate.

At energy3+2k, p,q run from0 to k and the partner is (k-p,k-q). This
enumerates ALL pairs in the angular-momentum-zero shell, including nonzero
and opposite individual angular momenta. Using only radial scalar modes
is not the angularly averaged source state.

The independent scalar-square check gives
delta<:phi^2:>=-F_J/(sqrt(2)pi). The stress gives
delta<T>=kappa H[F_J]/(16pi), with the unchanged kappa=-3/sqrt(2).
No fitted normalization or entropy coefficient enters either check.

## Which Constraint Operator

For the reflection-even axisymmetric stress sector, define a and b by

```text
a(t,r) = -16pi integral_0^r ds s T_tt(t,s)/(1+s^2),
b(t,r) = -8pi integral_r^infinity ds s
                  [T_rr(t,s)+T_tt(t,s)/(1+s^2)^2],
C_rr = -a/(1+r^2)^2,
C_tt = -a-2(1+r^2)b,     C_tr=C_phiphi=0.
```

The physical metric coefficient is delta g=G C[delta<T>] for the tested
vacuum-to-pair response. The regular center fixes the mass integration
constant; the boundary clock fixes the lapse constant. Conservation
supplies the time constraint. These are free-matter matrix elements of a
leading constrained field in a specified coordinate gauge, not a claim
that its unsmeared composite is a finite operator on every state.

**Qualification to the prospective operator wording:** angular averaging
alone does not remove T_tphi or T_rphi. A rotationally invariant density
matrix with nonzero angular momentum requires an axial/frame-dragging
metric component. The ACTUAL full-circle scalar-source preparation also
preserves reflection, and the complete pair sum cancels both components.
The displayed diagonal map applies to that even sector. The original
protocol/report remain unchanged; this explicit qualification prevents
extending their successful test to arbitrary rotating states.

In canonical gravitational power counting one may write schematically
g=g0+sqrt(32piG)q_free+G C_matter+other terms. The omitted terms include
other sectors, gravitational nonlinearities, dressing and interaction-
dependent operator/state data. This batch identifies only the indicated
vacuum-to-two-scalar matter matrix elements. It does not establish a
complete operator equality by dropping those terms.

## Numerical Results

The [prospective protocol](holographic_bulk_fock_constraint_protocol_20261004.md)
fixes12 points at t=0,.17,.3 and r=.2,.8,2,5; shell cutoffs8,16,24,32;
and separate source and radial quadratures64/96. Maximum relative errors:

| Check | Maximum |
| --- | --- |
| Scalar-pair stress versus independent H[F_J] | 2.10e-15 |
| Scalar square versus independent F_J | 5.87e-16 |
| Reconstructed mass function | 2.98e-15 |
| Reconstructed lapse function | 2.74e-14 |
| Stress shell24 to32 change | 6.66e-12 |
| Stress source64 to96 change | 7.42e-13 |
| Metric source64 to96 change | 2.19e-12 |
| Metric radial64 to96 change | 6.19e-15 |

The largest stress errors at cutoffs8,16,24,32 are respectively9.08e-4,
5.04e-8,6.66e-12,2.10e-15. The coarser truncations are retained, not
represented as passing the final threshold. These are numerical
refinements, not rigorous remainder bounds for an interacting entropy.
The preparation gap controls the underlying free-mode expansion; the
earlier norm-tail proof alone is not a pointwise stress-tail certificate.

Omitting the reflected bra produces50% error. Omitting nonzero-angular-
momentum scalar pairs produces20.49% to60.69% error across the test points.
These controls verify sensitivity to physical state content, not merely
arithmetic agreement between two versions of the same metric formula.

## Boundary Energy Is Not an Operator Zero

The mass constraint implies a(infinity)=-8 H_free, where
H_free=2pi integral_0^infinity dr r T_tt/(1+r^2). Its vacuum-to-pair matrix
element vanishes because the normal-ordered free Hamiltonian preserves
particle number. A direct whole-radius pair-energy integral is a unit-test
control of this cancellation.

For a one-particle number state, independently integrated energies are
1.5,3.5,2.5,5.5 for (n,|ell|)=(0,0),(1,0),(0,1),(1,2), with relative
errors below1.15e-15. The corresponding mass coefficients are -12,-28,-20,
-44. The negative coefficient in A+G a means positive physical energy;
it is not a negative-energy state. For ell!=0 these checks concern the
even energy/mass sector, not a complete rotating metric. A parity-even
mixture of the +/-ell states has the same energy and cancels the axial
stress. Thus the prepared tangent's vanishing first energy derivative
cannot be promoted to vanishing matter gravity or vanishing entropy.

## Physical Cut Still Missing

The paper's selected diagram uses a free-mode graviton cut and then
identifies smeared legs with mixed correlators. A successful constrained
matrix element is not proof that this substitution is valid without
initial interaction, gauge, boundary and matter terms. The new
[internal operator review](holographic_bulk_constraint_operator_review_20261004.md)
addresses that distinction. It is internal AI checking, not external
expert validation or a reproduction of the full selected diagram.

The lapse constraint is spatially nonlocal. Therefore the causal support
of its commutator must be derived in the actual gauge/domain; it cannot
be borrowed automatically from a local free field. Nor does a coordinate
change trivial at infinity license dropping the finite entangling-surface
charge. These remain physical identification questions.

The [primary paper's current arXiv entry](https://arxiv.org/abs/2512.11754)
was checked on October4 and still lists v2 of April14,2026 as its latest
version. This is a version check, not a citing-literature novelty audit.
The frozen local full text supports equations4.31-4.38 used by the review.

The completed review was read against the archived appendix E. It derives
the initial term G C[<[T_free(0),Q(s)]>] and distinguishes it from the
post-initial interaction integral. It also supplies fixed-gap spatial
bounds for these source matrix elements. This is a matching requirement,
not permission to add a second copy to the existing inverse. Its reviewer
has been closed. Next: [initial commutator matching](holographic_bulk_initial_constraint_next_20261004.md).
Review SHA256:3da06d78fd49df246dfc95a2f97cf1d28688e729e4d38267059d2fc3f3cd6284.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_fock_constraints.py --workers 12 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p test_holographic_bulk_fock_constraints.py -v
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py'
```

Report: data/derived/holographic-bulk-fock-constraints-v1/report.json

SHA256:5435aa1b49a6991ca02b901801e047f873e8b6f623d5bab8eb1b74dc59881c89.

Reports are exclusive-create and replayable. All earlier frozen sources,
results, failures and reviews remain intact. The complete remaining work
is tracked in the [ledger checkpoint](holographic_bulk_ledger_checkpoint_20261004.md).
