# Fixed Fold Response: Independent Bounded Review

October 9, 2026. Internal analytic/code and saved-report review, not external
validation or a novelty assessment. Only this NEW file is owned and written;
no earlier frozen file was edited. No parent production integration was
duplicated. The bounded review is complete.

## Decision

The actual finite response R0=-integral_D U_C^eps:H[q_A] has the correct
causal-bank sign, tensor contraction, stationary complex continuation and
six-face source-Stokes representation in the inspected implementation.
The observation operator is computed independently, not from a balance
residual. The frozen report passes all six prospective gates. This supports
using the implemented field for the NEXT original two-leg integration,
subject to that integration's own controls. It does not establish that
integration, a canonical causal limit, or source-continuum convergence of
the differentiated response.

Principal retained gaps: source-integration and probe-source orders were
not separately refined for L R0; operator/TT controls are at the central
observation only; the first covariant jets are not saved for independent
reconstruction of the reported divergence; no finite initial-current
mismatch or sourced two-leg slab balance has been evaluated. These are
limits of this gate, not discovered sign or TT-continuation failures.

Inspected sources: [implementation](../scripts/holographic_bulk_fixed_response.py),
[protocol](holographic_bulk_fixed_response_protocol_20261009.md),
[tests](../tests/test_holographic_bulk_fixed_response.py),
[results draft](holographic_bulk_fixed_response_results_20261009.md),
[join geometry](../scripts/holographic_bulk_join.py),
[full tensor kernel](../scripts/holographic_bulk_global.py), and the
[previous operator implementation](../scripts/holographic_bulk_projector_pairing.py).
The earlier [join review](holographic_bulk_join_review_20261004.md) and
[causal projector review](holographic_bulk_causal_projector_review_20261004.md)
provide the canonical-contact qualifications; their conclusions are not
transplanted to a positive regulator here. Primary-source conventions
remain those of the local archived TT inverse/current sources, including
the [inverse equation (5.13)](../data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt).

## Regulator, Sign and TT

Use real Rindler coordinates (t,r,Y), N=r^2-1,
g=diag(-N,1/N,r^2), volume density r, and

```text
D = [0,.12] x [1.8,2.1] x [.4,.6] = compact_pair.BOX,
U_-^eps(X,Y) = U(t_X-t_Y-i eps; r_X,r_Y,Y_X-Y_Y),
U_+^eps(X,Y) = U(t_X-t_Y+i eps; r_X,r_Y,Y_X-Y_Y),
U_C^eps = i(U_-^eps-U_+^eps),
R0 = -integral_D U_C^eps:H[q_A],  eps in {.12,.08,.04}.
```

All invariant derivatives, mixed derivatives and tensor structures must
use the shifted time difference. `join.invariant_geometry` does this.
The metric and connection depend only on r: the holomorphic continuation
of the Killing-time translation has unit coordinate Jacobian and leaves
them unchanged. Thus pulling the observation argument to t_X-i eps
preserves BOTH observation and source TT identities on the analytic
domain. Keeping the unshifted stationary metric is correct here; shifting
only the scalar coefficient while retaining unshifted tensor geometry
would not be the same operation.

For 0<eps<pi and the real interior points used here, write dt=t_X-t_Y:

```text
Z_- = r_X r_Y cosh(dY)-sqrt(N_X N_Y) cosh(dt) cos(eps)
      +i sqrt(N_X N_Y) sinh(dt) sin(eps).
```

If dt is nonzero its imaginary part is nonzero. If dt=0, then
Z_- >= 1+sqrt(N_X N_Y)(1-cos eps)>1. Thus the fixed compact domains and
real observation stencils avoid coincidence and the real kernel cut at
these positive eps values. This licenses ordinary differentiation under
the finite integral and source Stokes on the continued branch. It gives
no estimate uniform as eps tends to zero.

For real points on conjugate branches U_+=conj(U_-), component by
component. Hence U_C=-2 Im U_- and the LEADING MINUS in R0 gives

```text
R0 = +2 Im integral_D U_-^eps:H[q_A].
```

The code's `+2*np.imag(...)` is therefore correct for its real source and
real raised source tensor. This simplification is not valid for arbitrary
complex smearing: that extension must form i(U_--U_+) before the complex
bilinear source contraction, without conjugating the source. No cap Wick
factor belongs on this entirely real source region.

## Source Stokes and Independent Operator

For each fixed observation pair of indices, trace and source divergence
of U vanish. For any smooth scalar q this gives

```text
U_ab{}^{cd} H[q]_cd = nabla_c(U_ab{}^{cd} partial_d q),
R0_ab = -sum_faces integral_face U_C,ab{}^{cd} partial_d q_A dSigma_c.
```

Each upper face has sign + and each lower face sign -. The source gradient
stays at REAL Y. `source_data` symmetrizes its face tensor, raises both
source slots, and includes the directed weight and r once. The full
3-by-3 contractions already count off-diagonal symmetric components.
`lower_contraction` has the correct factors 2 on the double mixed structure
and on each term of the symmetrized final structure. Its observation
indices remain covariant. All six source faces, including t=0 and t=.12,
are retained. Batching the scalar jets in groups of 128 bounds temporary
arrays without altering nodes, weights or contractions.

The integration region is FIXED as X changes. No observation-dependent
Theta(t_Y-t_X) is inserted, so differentiating R0 introduces no moving
time-window derivatives. This is not an advanced inverse. Conversely,
the fixed restriction 1_D H[q_A] is not globally a conserved TT test
tensor: its source-boundary terms cannot be discarded when interpreting
the projector action.

Put Q_R=L_X R0, with L=-Box_tensor-2. Then

```text
Q_R = -integral_D (L_X U_C^eps):H[q_A].
```

The parent differentiates `boundary_response` through the previously
reviewed fourth-order, 13-evaluation tensor operator. Its derivative-slot
connection, both tensor-slot connections, connection derivatives and
metric factors are retained. This is a legitimate independent operator
evaluation of the same R0, using all six source faces; it does not use
an intended Green balance or force Q_R=H[q_A]. Analytically R0 and Q_R
are TT at this regulator. The separated projector is not assumed zero
or an identity tensor delta.

For physical fields R_f=kR0, M=kA0, k=3G/sqrt(2), one has
tau_Rf=alpha Q_R with alpha=3/(16pi sqrt(2)). The future sourced test is

```text
div W(A0,R0) = A0:Q_R-R0:Q_A,   Q_A=L A0,
omega_P(M,R_f) = [k^2/(32piG)] W(A0,R0).
```

The selected exchange is still -9G/(64pi) integral_D A0:H[q_A]. The
sourced identity alone does not identify that exchange with an initial
symplectic current; both operators, all observation faces, terminal datum,
kernel defect and finite R_f-kH[q_A] mismatch remain necessary.

## Finite Equal-Time Tensor Components

At equal real coordinate time, scalar coefficients are real because
Z_->1, but odd-time tensor structures are generally imaginary. For total
time-index parity n_t across BOTH tensor legs, time reflection gives
U_+=(-1)^n_t U_- at equal time. Even sectors have zero bank difference;
odd sectors can have a nonzero one. Thus "equal time" does not license
setting the whole regulated kernel to zero. A mixed source column can
pair with a nonmixed observation column and survive.

Independent raw-kernel evaluation at X=(.06,1.95,.5), Y=(.06,1.84,.43)
gave the following real components (lower indices):

| eps | U_C,tt;tr at equal real time | Norm of all odd-time components |
| --- | --- | --- |
| .12 | -.2086145094 | 1.258805767 |
| .08 | -.1229499957 | 1.539495204 |
| .04 | -.04890683452 | 1.482159257 |

The even-time-component norm was zero at these points. These are smooth
finite-regulator values, not evaluated distributional delta contacts or
evidence for a limiting contact coefficient. Canonical equal-time values
and normal jets require the established smeared distributional prescription
and limit order. They cannot be imposed on finite eps, nor derived by
extrapolating these three regulators. Exact causal support is absent at
positive eps; source or terminal faces cannot be removed by a causal
support argument from the canonical limit.

The report's central descendant mismatches near .999 concern t_X=.06,
finite D and finite eps. They neither contradict the ordered initial
Cauchy theorem nor compute its finite INITIAL symplectic mismatch. The
three sampled observation times include the source endpoints, but their
sampled tensor values alone do not determine an initial surface pairing.

## Independent Local Checks

Read-only inline checks used the complete raw kernel, with bytecode writes
disabled, not a duplicate response integration. At X=(.06,1.95,.5),
Y=(.02,1.84,.43), all three eps values gave exact numerical conjugacy of
explicit upper/lower geometries and zero residual between
-i(U_--U_+):T and +2 Im(U_-:T), for the real symmetric test tensor with
upper triangle (.3,.2,-.1,.7,.4,-.2). Explicit raw contraction versus the
collapsed formula had relative residuals 7.69e-13, 1.42e-12 and 6.48e-12.
These measure floating-point cancellation at these selected points, not
a rigorous all-domain precision bound.

Fourth-order finite differences independently tested divergence in BOTH
kernel arguments, using fixed spectator columns (tr), (rr), (rY) and the
appropriate metric/connection. Maximum normalized traces were below
1.1e-14. At step 1e-4, maximum divergence residuals for eps .12,.08,.04
were 3.36e-8, 3.61e-8 and 8.63e-8. At step 5e-5 they were 2.98e-8,
1.49e-7 and 2.36e-7: roundoff sensitivity is visible, so these checks do
not establish a fourth-order convergence regime. They do independently
support the analytic TT continuation and reveal no index/sign failure.

## Frozen Report and Replay

The [fixed-response report](../data/derived/holographic-bulk-fixed-response-v1/report.json)
has SHA-256
`88fa48419bcdd62e21b5abb6974ddbc2f0c07d3af7d9fedc46f7290046d797fc`.
All nine declared provenance hashes matched the inspected files. The
reviewer independently reconstructed all 27 boundary sums and Stokes
residuals, all nine volume order20/28 refinements, the three stored
operator-step comparisons and response traces, and all six gate evaluations.
The reported central control value exactly matches its saved order28
six-face response. Divergence gate reconstruction uses its reported
scalar residual: the covariant first jets needed to independently
reconstruct that residual are not stored in this JSON.

| Prospective check | Maximum observed residual | Threshold |
| --- | --- | --- |
| Order28 source volume / six-face Stokes | 3.85771152e-7 | 1e-4 |
| Volume order20/28 refinement | 1.72162942e-5 | 1e-4 |
| Central observation trace | 8.16666963e-15 | 1e-5 |
| Central observation divergence, reported | 2.53993603e-7 | 1e-5 |
| Central L R0 step .002/.001 | 1.31460105e-6 | 1e-4 |

Every row retains all six directed faces, so the sixth gate also passes.
All nine order12 Stokes comparisons fail 1e-4, with residuals from
2.65875519e-4 to 3.21668790e-3; they remain in the frozen report. The
largest sum-of-face-norms / norm-of-sum ratio among finest rows is 4.52312,
which measures between-face cancellation, not within-face cancellation.
The central L R0 norms are approximately 40.9761, 77.0206 and 140.873
as eps decreases. Their finite values and step stability do not imply
uniform derivative bounds in eps. Recomputed normalized operator traces
are below 7.0e-11 and antisymmetry norms below 2.2e-11.

The parent reports all four new tests passing, ten existing projector
tests passing, and a fresh full replay TERMINAL with all six gates passing
and exit status zero. The reviewer did not rerun these tests or the
production replay. The results draft's verification paragraph still said
replay pending when read; this later parent update supersedes that status.
No full-suite all-pass claim follows: the inherited coarse Ward failure
remains distinct from this batch.

## Controls Required for Next Integration

The finite local gate is accepted within its stated scope. In particular,
`source_quadrature` is refinement of integration over D, not variation of
the scalar probe-source rule, which is fixed at 1024. Before qualifying
the sourced slab balance, preserve these obligations:

1. Refine the D integration and probe-source rule independently for BOTH
   R0 and Q_R (and needed first jets) at the actual slab nodes. Current
   gates refine only the undifferentiated volume response in order and
   the central Q_R in stencil step. A derivative can amplify an unresolved
   integration error even when two steps agree. Comparing differentiated
   volume and face routes locally would be a useful independent control,
   but has not been performed here.
2. Test first-jet/stencil controls and TT residuals across the slab and its
   faces, not only at its central point. Record the actual first jets
   needed for the current and its finite initial mismatch. Retain the
   true positive-eps endpoint components and all temporal/spatial faces.
3. Evaluate both source contractions and the full Einstein current with
   the actual A0 and R0 on a declared common prescription. Neither the
   local operator test nor source-side Stokes proves this observation-slab
   Green balance or its exchange/initial-current comparison.
4. Keep the three eps values as separate finite-regulator diagnostics.
   No causal-limit extraction, advanced-window contact replacement,
   homogeneous U substitution, source-continuum certificate, physical
   covariance identification or entropy conclusion is licensed.

Final bounded assessment: no regulator/sign/TT or contraction obstruction
was found; saved finite source-Stokes and central operator controls pass
their prospective gates and support the next two-leg integration. The
broader reconstruction objective, state map, physical surface and matter
ledger remain unchanged and incomplete.
