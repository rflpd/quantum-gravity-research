# Crossed metric: modular-diagram gate — 2026-10-24

**Decision:** a regular Euclidean solution of `E[h_bc]=8 pi G S(B_b,B_c)` supplies a crossed exchange building block. It does **not** establish the paper's selected Figure 4(a). At separated, labelled scalar vertices, the crossed block has the other external-line pairing (t/u channels), whereas Figure 4(a) has the mean-stress pairing (s channel). Its eventual matter/gauge/contact allocation requires an original-contour calculation. Regularity, reciprocity and the physical mixed correlator are three separate gates.

This bounded audit reads the requested [primary text](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt), Bhattacharya–Parrikar, *Modular Witten diagrams and quantum extremality*, v2, and checks Figure 4 against the [local PDF, printed p.29](../data/raw/holographic-citation-followup-v1/2512.11754v2.pdf#page=30). It uses local results only. No metric construction, grids, production replay, external contact or goal change is performed; only this memo is written.

The [physical-status audit](holographic_bulk_physical_status_audit_20261024.md) remains useful for its physical exclusions, but its proposed two-stress calculation is now completed. The [two-stress result](holographic_bulk_two_stress_results_20261024.md), [decision](holographic_bulk_two_stress_decision_20261024.md) and [crossed-trace review](holographic_bulk_crossed_trace_exchange_review_20261024.md), especially §§4–6, take precedence. The latter review is completed despite “pending” in the earlier result/decision/handoff. It accepts the separated-source scalar inverse, trace constants and source projection, while distinguishing the one-vertex cutoff from a reciprocal two-vertex prescription. The October 15 [continuous TT-domain theorem](holographic_bulk_finite_regulator_tt_domain_review_20261015.md), October 13 [weak-contour selection](holographic_bulk_weak_angular_results_20261013.md) and [exhausted sourced balance](holographic_bulk_balance_exhaustion_results_20261013.md) also already exist. None establishes the physical modular assignment below; repeating their compact/particular-field gates is unnecessary.

**The external lines fix which exchange is being discussed.** Put `S_bc=S(B_b,B_c)`. The [normalized real-scalar ledger](holographic_bulk_two_stress_argument_20261024.md), “Explicit canonical-stress decomposition,” gives

```text
M_mean  = 2[S_bb(X) S_cc(Y) + S_cc(X) S_bb(Y)],
M_cross = 8 S_bc(X) S_bc(Y).
```

For `Q=:O^2:/sqrt(2)`, the separated insertion kernel is `<T(X)Q(b)>=sqrt(2) S_bb(X)`. Thus the first mean term has both b legs at X and both c legs at Y, as in (4.25), (4.30). Each crossed vertex instead receives one b leg and one c leg. This is the sum of the crossed scalar pairings of the underlying four-point function. A graviton-only cut therefore does not produce two single-Q mixed legs for this block. A response to `S_bc` naturally occurs in a polarized/bilocal external-leg amplitude, not the single-local-Q mixed leg of (4.37). This observation does not introduce a bilocal deformation of the state.

**“Crossed” does not mean Figure 4(b).** That panel still has two scalar legs from each local Q arriving at a single stress vertex; it reverses which vertex lies on the Euclidean cap. Its fold cancellation cannot be assigned to `M_cross` merely by name. The paper explicitly distinguishes remaining s-channel placements from t-channel diagrams and only *expects* their contribution to belong to bulk matter relative entropy (printed p.31, after (4.38)). Its optional large-flavor suppression is unavailable for this fixed single real scalar. `M_line` is the separate scalar self-energy topology; its integrated seagull/counterterm cancellation remains unproved.

The necessary vertex-region map is:

| Placement in the original modular geometry | Kernel/continuation and status |
| --- | --- |
| Figure 4(a): X on the full Euclidean circle `0<tau_X<2pi`, carrying Q(b); Y on the real fold from 0 to s, carrying Q(c) | Selected (4.30): `K_T,E(X;b) G_W(X,Y) K_T,C(Y;c_s)`. For s>0, Y is restricted by causal support to the past of c_s within the fold. Negative s requires the corresponding reversed/advanced ordering. |
| Figure 4(b): same E/L regions, exchanged local-Q attachments | Cancels between forward/backward branches; §4.3 identifies it with `T3` in (4.41). This is not the split-leg crossed block. |
| Figure 4(c): both vertices Lorentzian; Figure 4(d): both Euclidean | Other same-order s-channel terms; `T4` and `T1`, respectively, in (4.41). They are not part of the selected (4.34). |
| `M_cross` with split b/c legs at both vertices | Other external-line topology at the same order. Its E/E, E/L and L/L branch sums must be derived separately; (4.40)–(4.44) explicitly derive only the s-channel example. |

In particular, the regular/excess-region split in (4.41) and the continuation of `T2` in (4.42)–(4.44) select Figure 4(a). Continuing a complete Euclidean solution without this split does not perform that selection.

**Three mathematical/physical identifications must remain distinct.**

1. **Sourced metric.** Interior Einstein equations, axis regularity and chosen asymptotic/gauge data establish a solution. The crossed trace is nonzero; `psi=-pi G B_b B_c` is its established particular scalar response, not the full tensor solution. Point-source products are outside the earlier L2 domain. The parent full-metric construction is outside this audit.
2. **Reciprocal regulated covariance.** Derive `h[T]=(1/2) D_reg T` from the same quadratic Einstein–Hilbert/GHY action, canonical half-vertex, boundary conditions and source/reference prescription. Reciprocity requires equal source/window/domain treatment at both vertices, or explicit compensating boundary/exterior terms. The reviewed trace pilot instead uses `X in Omega_epsilon, Y in H3`. Its difference from `X,Y in Omega_epsilon` need not vanish. Its surviving `(pi G/8) Phi -> -G/(16 R^6)` is a conformal-boundary conversion, not a QES charge. Preserve the correlated average `int J_-(b)J_+(c) S_bc(X)S_bc(Y)`; multiplying separately averaged stresses changes the graph.
3. **Physical Lorentzian legs.** Identify the covariance's continuation with the original-state Wightman/commutator kernels, including constraints, projector contacts, source metric variations and time-join data. In the convention of (4.26), (4.28), causal kernels are `i Disc`, equivalently observation-first `i[,]`. Track that convention consistently through (4.36)–(4.38), where the printed commutator notation suppresses an i. A real Euclidean metric alone specifies neither the SK boundary values nor the cut.

For the selected mean-source diagram, the still-required equality is the **source-contracted** version of (4.33)–(4.38):

```text
int_E dX int_fold dY K_T,E(X|b) G_W(X,Y) K_T,C(Y|c_s)
  ?= Omega_Sigma(K_h,E(.|b), K_h,C(.|c_s)),

K_h,E = int_E G_W K_T,E  ?= <h Q(b)>,
K_h,C = int_fold G_C K_T,C ?= i<[h,Q(c_s)]>.
```

Here E and fold retain the regions above; canonical vertex factors are understood after translating the paper's conventions. Appendix E, printed pp.46–47, requires cancellation of Euclidean vertices in the causal leg and the oriented real-fold composition. A homogeneous graviton completeness relation, equal initial data, or a finite two-leg Green identity does not by itself prove these equalities for the constrained sourced legs. Any extra join, terminal, spatial-face or contact contribution must be explicitly matched once.

**The observable requires both modular volume and actual surface.** Equations (4.8)–(4.13), (4.47) use the second source derivative and the full `dmu` with `f(s)=4 sinh^2(s/2)`. Use the existing [original-source dictionary](holographic_bulk_modular_source_results_20261009.md): action-source insertion sign, `Q=:OO:/sqrt(2)`, reflected compact cylinder caps with gap 1/2, transformed Rindler source, and noncompact modular weight. Opposite-cap normalization alone omits same-cap terms and is not this Hessian.

The required distributional identity, usable inside the gravitational symplectic pairing, is

```text
int_R ds K_h,C(s)/f(s+i tau_2)
  ?= Lie_xi K_h,E + I_hat(C+) + I_hat(C-).             (4.48–4.53)
```

Its pole gives the volume `Omega_r(<h>,Lie_xi<h>)`, (4.54)–(4.55), after causal restriction from Sigma to r. The vertical pieces (4.51), (4.57)–(4.67) require the physical tensor boundary value, boost Jacobians and horizon distributions. In particular (4.67) has

```text
I_++(C-) = -2pi delta(x+) int_0^infinity du <h_++(u,0,y)>.
```

Matching only this horizon coefficient is insufficient. The admissible gauge conversion must satisfy (4.69)–(4.73), with `V|_X=v` as in (2.24), decay at infinity, and the full sourced identity

```text
Omega_r(h,Lie_zeta g)
 = -int_X chi_zeta(h) - int_r zeta^a <T_ab>^(1) epsilon^b,   (4.68)
zeta=[xi,V].
```

The stress-volume term cannot be discarded. The paragraph after (4.73) explicitly leaves its cancellation by other matter diagrams uncomputed. Recovering the charge in (3.44) requires that cancellation, or an explicitly retained remainder, together with the original volume. Keep EH/GHY, source/operator, regulator and corner/join terms through the common limit; neither the trace pilot's boundary conversion nor an isolated HW charge replaces them. The existing weak-angular prescription concerns a particular field, and geometric exhaustion does not remove preparation regulators.

**Smallest falsifiable next analytic test: one separated E/L crossed branch sum.** Fix distinct original source labels b,c and separated bulk points X on the cap, Y on the fold with `0<s_Y<s`, all away from boundaries/contacts. Continue c to c_s using both contour orderings, preserving the labelled scalar attachments and canonical half-vertices. Compute the forward-minus-backward sum before any integration or metric solve. With `B_b^W(Y)` common to the two branches, bilinearity predicts the local factor

```text
i Disc_Y S(B_b^W(Y),B_c(Y))
 = S(B_b^W(Y), B_c,C(Y)),   B_c,C=i Disc_Y B_c.
```

Fix the overall i/sign and Wick multiplicity by the actual branch sum. Check causal vanishing outside the c_s cone and compare the resulting tensor with the selected `K_T,E(X|b) G_W(X,Y) K_T,C(Y|c_s)`. The latter's Y stress depends on c only; the crossed Y stress retains a b leg. The composite causal kernel is `i Disc[<T Q>]`, not the product of two scalar commutators. One nonzero separated tensor mismatch falsifies direct identification with Figure 4(a). A claimed equality instead needs an explicit contour/action identity accounting for the different attachments and every additional term; no such identity was found in the checked local results. Even a matching separated expression would still require the domain and surface gates above.

This test supplies the missing causal placement of the crossed sector without duplicating the parent's Einstein-response calculation. Its outcome can qualify an additional same-order matter contribution; it cannot establish a complete entropy result or novelty.
