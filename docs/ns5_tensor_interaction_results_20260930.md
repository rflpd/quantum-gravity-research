# NS5 Tensor Interaction Structure

September 30, 2026. We have moved beyond the phase-only Gaussian channel by
qualifying the classical interaction sources of its tensor probe. Odd
same-polarization amplitudes are symmetry-forbidden in the stated invariant
sector. Two tensors can couple to the two-dimensional metric and dilaton;
their exchange is a candidate source of a connected four-point response.
The reduced action and its source identity pass explicit checks. No connected
amplitude, quantum information prediction, or new physics has been obtained.

The preceding goal turn made progress through the channel calculation.
This batch adds executed symbolic reduction and equation-level checks, not
another phase or precision scan. The full research goal remains active.

## Literature Qualification

[Narayan and Rangamani](https://arxiv.org/pdf/hep-th/0107111v2), sections
2-3 and appendix A, studies the thermal NS5 background and a two-point
function/reflection problem. Its controlled supergravity regime is
mu >> k >> 1, with small tip coupling k/mu. It does not supply the connected
four-tensor observable we need. The archive is pinned to version 2.

[Chang et al.](https://arxiv.org/pdf/1407.7511v1), sections 2.1, 2.7 and 3,
does contain physical four-point amplitudes, but for massless DSLST states
on the Coulomb branch. The separated five-branes, spatial cigar, additional
coset/orbifold and RR external states differ from our thermal continuum
NS-NS tensor. These results cannot be transplanted by reusing the word
"cigar." We archived version 1 and read the setup and amplitude construction,
not an independent reproduction of their conformal-block numerics.

[Shenker and Stanford](https://arxiv.org/pdf/1412.6087), particularly the
four-point/scattering framework and section 4.1, was inspected online as
a possible separate holographic route. Its string-corrected shock-wave
calculation is not an exact thermal NS5 amplitude. No result from it was
computed or its PDF archived this batch.

This bounded search has not qualified a ready-to-use on-shell Lorentzian
four-tensor string amplitude. It is not evidence that none exists. The
classical reduction below is our derivation from the already archived
[NS-NS action and reduction formulas](https://arxiv.org/pdf/hep-th/9207016v1),
not a claim that any of these papers contains our complete proposed channel.

## Polarization Selection Rule

For T=diag(1,-1) in two flat brane directions, the proper rotation
R=((0,-1),(1,0)) has determinant one and R*T*R^T=-T. Equivalently,
R*diag(exp(q),exp(-q))*R^T=diag(exp(-q),exp(q)). A constant rotation relates
this polarization to the previously used off-diagonal tensor.

At zero brane momenta, with rotation-invariant background and state, the
path integral is invariant under q -> -q. Hence an odd number of identical
polarized tensor insertions has zero amplitude/correlation. This is a
symmetry deduction, not a novel selection rule. It does not apply to
arbitrary mixed polarizations, nonzero momenta, or a symmetry-breaking
coherent background. Tr(T^3)=0 and Tr(T^4)=2 are elementary checks, not
the proof by themselves. q*q*metric and q*q*dilaton are even and allowed.

In particular, a scalar cigar three-point coefficient from the bootstrap
batch is not a physical three-tensor interaction for this sector.

## Ten Dimensional Reduction

Start with the two-derivative string-frame action

```text
S10 = C10 integral sqrt(-G) exp(-2Phi) [R+4(dPhi)^2-H^2/12].
```

Use five flat, translation-invariant directions with internal metric
exp(2lambda)*diag(exp(q),exp(-q),1,1,1), sphere metric
L^2 exp(2sigma) dOmega3^2, and fixed magnetic flux H=2L^2 vol(unit S3),
where L^2=k*alpha'. The sphere harmonics are restricted to singlets.
Per unit flat volume define phi=Phi-3sigma/2-5lambda/2. Direct ten-dimensional
Christoffel/Ricci calculation, with arbitrary q(t,r), sigma(t,r), lambda(t,r)
on base diag(-A(r),1), agrees with the separately written warped-product
formula. Its flux norm is 24 exp(-6sigma)/L^2.

The covariant reduced action, up to the recorded weighted boundary divergence,
is

```text
S2 = C integral sqrt(-g) exp(-2phi) [
 R + 4(dphi)^2 - 3(dsigma)^2 - 5(dlambda)^2 - (dq)^2/2
 + (6 exp(-2sigma)-2 exp(-6sigma))/L^2 ].
```

The volume factor exactly cancels the shift in Phi. The raw curvature
Laplacians contribute the divergence of
exp(-2phi)*(-6 grad sigma-10 grad lambda); they were not silently discarded
when comparing local densities.

At sigma=0 the potential is 4/L^2, its first derivative vanishes, and its
second derivative is -48/L^2. Because the kinetic term is -3(dsigma)^2,
the classical breathing-mode mass squared is +8/L^2, not negative. This
is not an exact string-spectrum statement or a thermal-stability result.
There is no undifferentiated lambda potential or q-dependent coupling to
lambda in this shifted-field description. Fixing sigma=lambda=0 is permitted
in the restricted classical sector while retaining g, phi and q:

```text
Sretained = C integral sqrt(-g) exp(-2phi)
            [R+4(dphi)^2+4/L^2-(dq)^2/2].
```

No direct q^3 or q^4 self-term appears in this two-derivative parametrization
with fixed g and phi. That does not remove metric/dilaton-mediated
interactions. Classical consistency also does not make this a closed quantum
Hilbert space: virtual loops and production of other allowed modes must be
considered for a full quantum channel.

## Equations and Omitted Fields

The retained equations can be written

```text
R_ab+2 nabla_a nabla_b phi - (partial_a q)(partial_b q)/2 = 0,
R+4 box(phi)-4(dphi)^2+4/L^2-(dq)^2/2 = 0,
box(q)-2 dphi.dq = 0.
```

The vacuum black hole g=L^2 diag(-tanh(r)^2,1),
phi=phi0-log(cosh r), q=0 satisfies these exactly. Separately, the audit
checks all 55 independent ten-dimensional metric equation components,
the dilaton equation and the three potentially nonzero magnetic H equation
components. With sigma=lambda=0, the base equations reduce to the equations
above, the two polarized flat equations reduce to opposite multiples of
the q equation, and the remaining internal equations vanish.

The audit compares equation STRUCTURES for arbitrary q and phi on a static
diagonal base; it does not claim every arbitrary field configuration is a
solution. It shares the Christoffel implementation with the main script,
so it is a separate equation-level target, not independent software.
The covariant reduction formula supplies the general base action. No
unrestricted time-dependent ten-dimensional solution or nonsinglet
truncation theorem was proved numerically.

## Interaction Source and Conservation

Let delta g_ab=h_ab, delta phi=varphi, h=g^(ab)h_ab, and w=exp(-2phi).
The first variation of the quadratic q action gives

```text
S_hqq = C/2 integral sqrt(-g) w
        [h^(ab)-h*g^(ab)/2+2*varphi*g^(ab)] partial_a q partial_b q.
```

An independent direct differentiation of the perturbed metric determinant
and inverse reproduces this expression. Thus the tensor stress couples to
both retained gravitational fields. With normalization C suppressed, define

```text
T_ab=w[partial_a q partial_b q-g_ab(dq)^2/2],
J_phi=w(dq)^2,  E_q=nabla_a(w*nabla^a q).
```

Both components of the off-shell identity

```text
nabla_a T^a_b - J_phi*partial_b phi = E_q*partial_b q
```

vanish identically after direct expansion. As a challenge, on a flat base
phi=b*r, q=exp(2*b*r) solves E_q=0 but
nabla_a T^a_r=4*b^3*exp(2*b*r). Omitting the dilaton source leaves a nonzero
residual, equal to 4 at b=1,r=0. This is an algebraic counterexample, not a
finite-energy scattering state. Using a conserved-source graviton propagator
while discarding J_phi would therefore be inconsistent with this matter action.

Formally, eliminating coupled perturbations xi from
S=xi*K*xi/2+xi*J[q]+S_q gives -J*K^-1*J/2 at fourth order in q. This is
only an orienting expression: K contains constraints, gauge choices and
boundary conditions. No K^-1 was invented or evaluated. An in-out amplitude,
a retarded response, and a state-dependent noise kernel need different
prescriptions and cannot be interchanged.

## Verification and Next Work

The fixed symbolic identities and seven focused tests pass with SymPy 1.12.
Both reports replay exactly, and code/protocol hashes match. The full project
test suite was not run. The main report and equation audit use exclusive-create
output. All launched jobs are terminal. Reproduce with:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_tensor_interaction.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_ns5_tensor_equations.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_ns5_tensor_interaction.py -v
```

Report SHA256:
`365603ea1369428c0aba81b84707303fcbc0a14e117022fb19a96d0bef1b8a1c`.
Equation audit SHA256:
`9c8d2a47b8cbdd3209a5229c2cf90a0fee933d46bb8c61d08969ce8fc2a8af7b`.
The reports pin code and protocol hashes. Two new versioned PDFs total
872993 bytes; retrieval receipts and extracted text are retained under
`data/raw/ns5-tensor-interaction-v1` and `data/derived/ns5-tensor-interaction-v1`.
No astronomical downloads, package installations or parameter grids were used.

Next derive the coupled metric/dilaton constraints in null or another regular
coordinate system and choose a finite-support source/response observable.
Check constraint propagation and the boundary terms before solving for a
retarded connected kernel. Do not assume that a gauge simplification from
minimally coupled two-dimensional matter survives the explicit exp(-2phi)
coupling here. Preserve the large-k/small-coupling/local-energy regime;
asymptotic low energy alone does not control a near-horizon collision.
Only after that kernel and a quantum state are fixed can we test a genuinely
connected correlation or entanglement prediction. Exact string corrections
and global-state preparation remain separate open requirements.
