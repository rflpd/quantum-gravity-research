# Matter-Transfer Calibration: Contract And Derivation

Date: 2026-09-17. Written before numerical execution of the approved
[five-step batch](quantum_mediation_calibration_plan_20260917.md).
Status: **ANALYTIC CANDIDATE; NUMERICAL CHECKS PENDING AT WRITING**.
Later execution and the final decision belong in a separate results report.

## 1. Local Source Audit And Gate

All four PDFs and receipts are already cached in
`data/raw/physics-bridge-references/discovery-audit-v1/`. Their original
versioned identifiers and hashes are frozen in the execution configuration.
No new paper or code has been acquired. This is a targeted local comparison,
not an exhaustive novelty search or independent replication of their QFT.

| Source | Exact inspected location | Consequence |
| --- | --- | --- |
| Aziz-Howl, 2510.19714v3 | Main eq. (5), sec. 5.2, Appendix B.7, especially discussion of fixed position-like modes, switching the gravitational interaction and matter propagation; B.9 boundary example | Their attribution of the process to gravity is contested. Gravity-off calibration need not constrain the same matter propagator. Our closed four-mode model does not encompass their full field/boundary calculation. |
| Marletto et al., 2511.07348v1 | pp. 1-4: product-unitary argument, ultra-local assumptions, propagation and perturbative-truncation objection | Exact local dynamics and consistent subsystem definitions are required controls; a classical parameter enabling a matter channel is not thereby a quantum mediator. |
| Gundhi et al., 2604.19696v3 | Main eqs. (3)-(19), especially coefficient matrix (12)-(14) and fixed/evolving partitions | Coherent exchange, rank-two projected amplitudes and diffusion-generated entanglement are already explicit. Repeating their lattice example is not a new result. |
| Tibau Vidal-Iyer, 2607.03429v1 | Sec. V, eqs. (46)-(56); secs. VI-VII, references [14]-[27] | A four-mode two-boson exchange/postselection example and species/barrier controls are known. Mode entanglement differs from an evolved-particle factorization. |

Specific candidate gap in the equations inspected: a sharp, phase-independent
Bell-fidelity ceiling in terms of the two prepared input modes' measured
cross-subsystem probabilities, with an explicit attainability construction.
The inspected sections do not supply that operational inequality. This
justifies one bounded verification, **not a claim of originality**.

The general coefficient determinant, Schmidt decomposition, passive bosonic
optics and entanglement from postselection are standard prerequisites.
The identical-particle literature cited by Vidal-Iyer (notably Wiseman-Vaccaro,
PRL 91, 097902, 2003) and calibrated linear-optical entanglement literature
are unresolved prior-art leads; their full texts were not acquired for this
batch. Do not certify novelty or launch a larger search on this evidence.

## 2. Frozen Physical And Measurement Contract

Modes are ordered `(A0,A1,B0,B1)`. Input is exactly
`a_A0^dagger a_B0^dagger |vacuum>`; the readout basis is fixed in advance.
Each subsystem has one accessible path qubit in the successful sector.
The model contains precisely two identical bosons, four orthonormal modes,
closed number-conserving quadratic evolution, and no hidden modes, losses,
two-body forces, occupation-dependent dynamics or initial correlations.

The calibrated endpoint `U` is a single common unitary for the calibration
and witness settings, not an independently fitted propagator per input.
`P_ij=|U_ij|^2` denotes the complete single-particle basis-input population
table. The measured directional transfer probabilities relevant to this
input are

```text
l = P_(B0,A0) + P_(B1,A0)
r = P_(A0,B0) + P_(A1,B0).
```

Postselect exactly one particle in A and one in B; report the probability
`p>0` as well as the conditional state. Total particle number remains two even
in rejected events, so total retention alone is a vacuous exchange test.
The witness is `I/2-|Phi+><Phi+|`; negative expectation means Bell fidelity
`F>1/2`. This witness does not detect every entangled state.

For uncertain population records use simultaneous, same-setting bounds
`l<=L`, `r<=R`; no experimental confidence level is assumed or manufactured.
The interval simplification below requires `0<=L,R<=1/2`. Outside that range,
retain exact-probability statements where available or the conservative
ceiling 1. No arbitrary central estimate replaces an upper confidence bound.
State preparation and readout are ideal in the theorem; actual uncertainty
there needs an additional justified allowance before comparison to data.

## 3. Derivation

The two occupied columns are orthonormal. Partition them as
`x=(a,c)=U e_A0`, `y=(b,d)=U e_B0`, where each vector is two-dimensional.
The unnormalized successful coefficient matrix is

```text
M = a d^T + b c^T.
||a||^2=1-l, ||c||^2=l, ||b||^2=r, ||d||^2=1-r.
z=a^dagger b=-c^dagger d; s=|z|^2.
u=(1-l)r; v=l(1-r); D=(1-l)(1-r)+lr; k=sqrt(u v).
p=||M||_F^2=D-2s.
|det M|=sqrt((u-s)(v-s)).
```

The probability identity uses column orthogonality, not independent phases.
The determinant follows by factoring `M=[a,b][d,c]^T` and taking Gram
determinants. Hence `0<=s<=min(u,v)<=k`.

Let the singular values of M be `sigma_1,sigma_2`. Then
`|tr M|<=sigma_1+sigma_2` and

```text
F = |tr M|^2/(2p)
  <= 1/2 + |det M|/p.
```

This is the usual two-qubit pure-state relation, not a new entanglement
identity. For `k>0`, use

```text
(k-s)^2-(u-s)(v-s)=s(u+v-2k)>=0,
D^2-4k^2=(1-l-r)^2>=0,
sqrt((u-s)(v-s)) <= k-s,
D-2s >= (D/k)(k-s).
```

Together these give the candidate operational ceiling

```text
F <= B(l,r) = 1/2 + sqrt(l r (1-l)(1-r)) / ((1-l)(1-r)+lr).
```

If `k=0` and `p>0`, M has rank at most one and `F<=1/2` directly.
If `D=0` there is no successful event, so conditional fidelity is undefined.
Do not assign it zero, one or an entanglement interpretation. The `s=k`
endpoint is handled directly when the inequality above has zero numerator;
if also `p=0`, it is excluded from conditional statements.

This is sharper than simply replacing the denominator by a success floor in
`F<=1/2+k/p_min`, which is also conservative. Unlike that loose bound, the
sharp expression uses the unitary relation between exchange and rejection.
There is no universal small-p divergence at fixed l and r. The model still
allows arbitrarily rare maximally entangled successes for asymmetric
`l=delta, r=1-delta`; a success-rate measurement remains operationally essential.

For `0<=L,R<=1/2`, monotonicity gives `F<=B(L,R)`: put
`t=sqrt(l r/((1-l)(1-r)))<=1`, so `B=1/2+t/(1+t^2)` is nondecreasing
in each transfer probability. This handles simultaneous interval upper
bounds without reconstructing all coherent phases. It is conservative for
the full table P; we do not solve the optimum subject to every table entry.

### Attainability And Ambiguity

Use disjoint real rotations in `(A0,B1)` and `(B0,A1)` so that

```text
x = sqrt(1-l) e_A0 + sqrt(l) e_B1,
y = sqrt(r) e_A1 + sqrt(1-r) e_B0.
```

They extend to a four-mode unitary. Here `s=0`,
`M=diag(sqrt((1-l)(1-r)),sqrt(l r))`, `p=D`, and `F=B(l,r)`.
Thus the ceiling is sharp for the coarse calibration retaining only exact
l and r, provided any required success floor obeys `p_min<=D`. If `p_min>D`,
no propagator with those exact l,r is feasible. Extra entries in P or a
tighter success interval may strengthen the bound; no global optimum for
that richer record is asserted.

Apply an output phase pi to A1. All 16 entries of P, l,r and p are unchanged,
but `F` becomes `1/2-k/D`. This is an ambiguity in the **fixed witness**, not
a change of the entanglement amount under a local unitary. At l=r=1/2 it
gives F=1 versus F=0 with the same populations and p=1/2. A relative coherence
measurement is needed to predict that fixed witness exactly; it is not
needed for the phase-independent ceiling. In this two-branch family the
relevant `Re(M_00 M_11^*)` suffices; that is not a general minimal-tomography
theorem for arbitrary U.

## 4. Predeclared Verification

The execution config fixes all cases, seeds, tolerances, resource caps and
parent/source hashes before any numerical case is run. Compare induced
creation-operator amplitudes with explicit exponentials of the ten-dimensional
two-boson Hamiltonian, including both bunched and successful sectors. Use
SciPy's matrix exponential, not a custom propagation solver.

Check full-state normalization, unitarity, projected probabilities, the
determinant/probability identities, the bound, its saturation and the phase
ambiguity. Include local dynamics, general and low-transfer generators,
destructive interference and rare-success cases. Conditional-state comparison
tolerance scales by `1/sqrt(p)` from a fixed absolute amplitude tolerance;
this is frozen in advance, not relaxed after a failure. Finite tests challenge
the derivation; they do not prove a continuum or global optimization theorem.

One explicitly out-of-domain control is a two-body controlled phase, bracketed
by local preparation/readout, that creates a Bell state with zero transfer.
It demonstrates the importance of excluding two-body interactions; it does
not refute the restricted quadratic-model bound or identify gravity.

## 5. Measurement And Decision Limits

For equal upper limits `L=R=e`, the allowed excess above one half is
`e(1-e)/((1-e)^2+e^2)`. To exclude this nuisance class at observed fidelity
`1/2+d` with `0<d<1/2`, the symmetric transfer cap must be below

```text
e_crit = (1-sqrt((1-2d)/(1+2d)))/2.
```

Use the lower confidence bound on observed fidelity after justified readout
and preparation allowances, and simultaneous upper bounds on transfers.
No actual observation or instrumental precision is available here. The
apparatus would also have to validate the closed quadratic four-mode model,
channel stability and postselection assumptions, not merely measure leakage.

Decision after checks: at most a verified restricted calibration result,
with broader novelty unresolved. Do not claim a paper error, a measurement
of quantum gravity, a laboratory-ready protocol or unification. A follow-up
can be proposed only for a precise remaining novelty/model-validity gap.
