# NS5 Smeared Response and Conditional Quantum Map

September30,2026. A smooth receiver preserves the computed classical mixed
response. We derived a preparation generator on the selected reduced input
family and verified the corresponding cubic Weyl-polynomial quantum
identity. Two challenges show why this is not yet an NS5 quantum prediction:
the receiver responds to a symplectically complementary input, and an
uncomputed higher-order term can alter the quantum response while preserving
all computed classical derivatives. No entanglement or new physics found.

## Smeared Receiver

The classical observable is R=int du dv w(u)w(v)q(u,v), with each smooth
bump w supported in(.40,.48) and normalized to unit integral. This is a
fixed coordinate-density weight in the prior boundary-anchored chart,
not a metric-volume average. It avoids using an unsmeared point value or
assuming an operator can be restricted to a null line. A full quantum
gravitational dressing of this chart-based receiver is still missing.

The prior hierarchy was reused without changing its archived scripts.
Four linear and20cubic smeared coefficients were evaluated on N256,512.
The fine constant-field normalization error is3.67e-11. The mixed canonical
coefficients are

```text
T_002 = -0.1699933855,
T_022 = +0.04189716257.
```

Sixteen full nonlinear evolutions of canonicalized inputs supply different
mixed amplitude differences. After the frozen amplitude extrapolation they
give -0.1699933452 and+0.04189719168, respectively: differences4.03e-8 and
2.91e-8. These compare a perturbative hierarchy to full evolution using
related numerics; they are not an independent PDE implementation or an
observational error budget. All20 coefficients meet the frozen grid gate.

## Reduced Preparation Generator

On one input leg, the normalized symplectic form is
Omega/C=[1+c^T K c+O(c^4)]dc_0 wedge dc_1. The radial convention from
[the cubic batch](ns5_cubic_results_20260930.md) is
c=d[1-d^T K d/4]+O(d^5). Thus its inverse is
d=c[1+c^T K c/4]+O(c^5).

With J=[[0,1],[-1,0]] and the convention i_X Omega=-dH, the normalized
Poisson matrix is -J/[1+c^T K c]+O(c^4). The two displacement generators
on this preparation submanifold are

```text
G_0(c) = -c_1 [1+c^T K c/4] + O(c^5),
G_1(c) = +c_0 [1+c^T K c/4] + O(c^5).
```

A separate symbolic audit verifies that their Hamiltonian flows reproduce
partial c/partial d through quadratic order and that their brackets are
constant through that order. The two legs supply independent blocks.
These are reduced classical generators, not yet full gauge-invariant
gravitational operators or experimentally implemented local sources.

## Conditional Quantum Identity

Let epsilon=hbar/C and use canonical variables D with
[D_i,D_j]=i*epsilon*Pi_ij, Pi=-diag(J,J). The minus sign is important:
one oscillator representation is D=(Q_A,-P_A,Q_B,-P_B), with
[Q_A,P_A]=[Q_B,P_B]=i*epsilon. Define G_i=Pi_ij D_j and

```text
U(s) = exp[-i s_i G_i/epsilon],
U(s)^dagger D_i U(s) = D_i+s_i,
R3 = F_i D_i + T_ijk Weyl(D_i D_j D_k)/6.
```

All repeated indices in R3 are summed. For this specified cubic operator,

```text
(i/epsilon)^3 [G_i,[G_j,[G_k,R3]]] = T_ijk * identity.
```

The adjoint actions commute because generator commutators are central.
For a linear generator the first Moyal term is exact, so the formula is
not just a small-epsilon estimate within this polynomial algebra. Taking
an expectation gives the third derivative of the displaced-state mean,
independent of the reference state for exactly R3.

The Weyl/Moyal framework and its quantum-correction caveats are described
by [Polkovnikov](https://arxiv.org/html/0905.3384v3), sectionII.1 and
equations8-13 of the archived PDF. Our signs and generator derivatives were
derived locally, not assumed from the paper's notation. The identity does
NOT prove that the true NS5 Heisenberg observable equals the Weyl
quantization of its computed classical cubic truncation.

Finite oscillator matrices independently check all20 identities at cutoffs
12 and16 and epsilon=.01,.0025. Errors on the retained occupation<=2 block
are below7.75e-14. Displaced-vacuum means check the generator sign to7e-18.
The full finite-dimensional CCR is not valid: its cutoff defect, ranging
from.03 to.16, is explicitly recorded rather than hidden. Low-block results
and state moments agree across cutoffs to roundoff.

## Higher Order and State Challenge

As an inference control, add lambda*D_0^2*D_2^3 to R3. This homogeneous
fifth-order term leaves every classical derivative through third order at
the origin unchanged. But its mixed002 displacement response is

```text
Delta response_002 = 6 lambda <D_2^2>.
```

For lambda=1 and epsilon=.01, product vacuum and product|1,1> states give
corrections.03 and.09. At epsilon=.0025 these are.0075 and.0225. The symbolic
identity and matrix check agree below8.33e-17 on the low block.

Lambda=1 is NOT an NS5 coupling or a proposed modification to the action.
The full NS5 action constrains its own higher-order terms; they must be
computed or bounded. This control demonstrates the insufficiency of the
computed third-order data alone, not a fundamental impossibility of
calculating quantum corrections or an ambiguity in a completely specified
theory. Operator-ordering and genuine dynamical quantum corrections are
additional issues not captured by inserting this control term.

Even the exact cubic-polynomial response does not determine fluctuations.
At epsilon=.01 both product states have the same mixed cubic response,
while their R3 variances are4.77134e-6 and1.56780e-5. These are algebra
controls, not predicted NS5 noise levels. Both reference states are
unentangled. The computed response alone supplies neither an output state
nor an entanglement witness.

## Missing Input Directions

On the initial u segment set chi=(s-.25)/.3, r=chi^2 f and h=-chi*f/A_u.
Remove its symplectic pairings with f,h:

```text
alpha = Omega(f,r)/C = -0.003421808427873478,
beta  = Omega(h,r)/C = +0.011690462815490289,
r_perp = [r+beta*f-alpha*h]/N,
N = 0.012574723739665918.
```

N gives unit weighted boundary L2 norm, not a canonical occupation or
quantum variance. Both residual pairings are below8e-15 in the separate
Gauss128/256 audit. The original adaptive integral emitted a roundoff
warning at its requested1e-13 tolerance; it is preserved. The independent
quadrature check meets the unchanged1e-10 acceptance gate.

Propagating this complementary profile gives receiver response
-0.05449491044 at N256 and-0.05449492604 at N512. Thus this fixed receiver
is not determined by the selected four input coordinates when other
allowed inputs can vary. This is not a quantum environmental-noise estimate
or proof that no alternative finite effective description exists. It rules
out silently treating the present chosen basis as a closed subsystem.

The distinction between field algebra, smeared observables and a physical
state is emphasized in [Fewster and Rejzner](https://arxiv.org/html/1904.04051v2),
sections4.2-4.3. In a field theory the state must supply suitable positive
correlations; a finite oscillator control is not a substitute for that
construction. The source also distinguishes formal Weyl algebras from
regular Hilbert-space representations in which the exponential relations
used above hold. Our matrix examples are representation-level checks.

## Next Research Decision

Do not run more two-oscillator examples or refine the same receiver grid.
The useful result is an acceptance condition for the quantum bridge:
extend preparation generators and the receiver to the full constrained
field phase space, specify an admissible full-field reference state, and
bound neglected higher-order/environment contributions before using the
cubic map as a quantum prediction. A restricted classical preparation
family by itself does not select that extension.

Next qualify a concrete full-field state and source prescription on the
finite exterior region, including boundary conditions and quantum
normalization, using the existing linear spectral model where applicable.
Check regularity and the string weak-coupling/derivative regime before any
state-dependent interaction or entropy calculation. Do not assume a global
thermal NS5 state is stable, identify arbitrary oscillator vacuum with a
black-hole vacuum, or interpret many-worlds as a prediction. The overall
goal remains active and unachieved.

## Verification and Provenance

All11 primary checks and both audit checks pass. Eight new tests and all39
selected NS5 tests pass; the full project suite was not run. The primary
and preparation audit reports replay exactly, with the numerical warning
noted above. Full nonlinear cases used up to16processes; four independent
matrix-control cases used up to4processes, one numerical thread each.
All launched jobs finished. No parent report/script was modified.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_quantum_response_map.py --verify --workers 16
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_ns5_preparation_generator.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_ns5*.py' -v
```

Report SHA256:
`617e15f4fb8b5938b72e83bb6f622f7d975cdbad294299c97050c27ec2558e7e`.
Preparation audit SHA256:
`94f42af4e20bd0a3cfdffe1592adfa79200d23d6e9f3e0ac9a772e29518c9044`.
Scripts/protocol hashes are pinned in the reports under
`data/derived/ns5-quantum-map-v1`; source PDF receipts are under
`data/raw/ns5-quantum-map-v1`. The two PDFs total1,862,730bytes:

- 0905.3384v3:1,345,179bytes, SHA256 `b88a806e23fa12d8792b5437898cad922baea79171b8aa131fc0c78d00494be5`.
- 1904.04051v2:517,551bytes, SHA256 `304eb17e60b44848a2f00e751d0243ae106878eef7cba8625651550a25565d16`.

Receipts retain UTC retrieval times; extracted source texts accompany the
reports. Numeric control values are not evidence for a newly discovered law.
