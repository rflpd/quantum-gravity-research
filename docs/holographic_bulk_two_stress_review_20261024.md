# Independent two-stress feasibility review — 2026-10-24

**Accept the separated Gaussian matter identity and both analytic supplements, within their stated domains.** No correction to the Wick counts, coefficients, Euclidean vertex sign, de Donder diagnostic, heat-contact coefficient, or crossed trace formula is required. **Neither a mean-stress-only approximation nor an integrated physical missing-matter calculation is established.** The crossed block has a strictly positive double trace for the actual opposite-cap source. Its physical contraction needs a trace/constraint completion; the line block additionally needs a distributional contact and renormalization prescription.

Reviewed inputs are the frozen [argument](holographic_bulk_two_stress_argument_20261024.md), [protocol](holographic_bulk_two_stress_protocol_20261024.md), [contact supplement](holographic_bulk_two_stress_contact_20261024.md), and [trace supplement](holographic_bulk_two_stress_trace_20261024.md). This review writes only this new sidecar. No parent implementation, production run, or actual-source quadrature was executed; no frozen artifact was modified. Independent checks used ephemeral symbolic algebra and elementary Wick enumeration. Parent numerical receipts are distinguished below. This is a feasibility review, not completion of the pure-source reconstruction or a novelty assessment.

**1. Normalization, derivatives, and the three blocks**

Use independent amplitudes alpha,beta and fixed-reference normal ordering. For F=:T(X)::T(Y): and Q=:O^2:/sqrt(2), the normalized expectation is

```text
<F>_(alpha,beta) = <F exp(-alpha Q_b-beta Q_c)>_0
                   / <exp(-alpha Q_b-beta Q_c)>_0.
```

Since <Q_b>_0=<Q_c>_0=0, quotient differentiation gives exactly

```text
partial_alpha partial_beta <F>|_0
    = <F Q_b Q_c>_0 - <F>_0 <Q_b Q_c>_0.
```

There is no further subtraction of the product of the source-induced stress means. Normal ordering each stress is not normal ordering their entire product. The two source minus signs multiply to plus, and a mixed derivative has no Taylor factor 1/2.

At a common finite regulator, the quadratic source changes the inverse scalar covariance by sqrt(2) times each source projector. Differentiating the inverse, with C=C_0, gives

```text
C_alpha(X,Y) = -sqrt(2) B_b(X) B_b(Y),
C_beta (X,Y) = -sqrt(2) B_c(X) B_c(Y),
C_alphabeta(X,Y)
 = 2 d_bc [B_b(X)B_c(Y)+B_c(X)B_b(Y)].
```

The normal-ordering constant cancels in the normalized expectation. These are coefficientwise identities with separated insertions; they do not assert existence of an unregulated finite-coupling point-source Gaussian measure.

For the canonical symmetric jet matrices A=K_ab(X), B=K_cd(Y), put W=C_XY in jet notation. The exact Gaussian formula is

```text
<:T_X::T_Y:> = mu_X mu_Y + 2 tr(A W B W^T),
mu_X = tr[A(C_XX-C_XX,0)],   mu_Y analogous.
```

At zero source both means vanish. Differentiating the connected part yields

```text
2 tr A [W_alphabeta B W_0^T + W_0 B W_alphabeta^T
        + W_alpha B W_beta^T + W_beta B W_alpha^T].
```

Together with the mean derivatives this reproduces, without a sign or factor change,

```text
M_mean  = 2[(u_b^T A u_b)(v_c^T B v_c)
            +(u_c^T A u_c)(v_b^T B v_b)],
M_cross = 8 (u_b^T A u_c)(v_b^T B v_c),
M_line  = 8 d_bc [u_b^T A W_0 B v_c+u_c^T A W_0 B v_b].
```

The matrix K in the argument is the canonical minimal stress for m^2=-3/4, including its mass term. Substitution of an improved stress would change this calculation.

**2. Independent Wick and coefficient checks**

Eight labelled fields have 7!!=105 perfect matchings. Forbidding every contraction within an individual normal-ordered vertex leaves 60. A useful independent graph proof treats X,Y,b,c as four degree-two vertices: there are three double-edge partitions, each with four labelled matchings, and three four-cycles, each with sixteen. Thus 12+48=60.

The double-edge partition (XY)(bc) contains four matchings and is exactly the normalization subtraction. The remaining partitions are:

| Sector | Graph before the graviton is added | Matchings |
| --- | --- | ---: |
| Mean | Double edges Xb,Yc or Xc,Yb | 8 |
| Crossed | Four-cycle with neither XY nor bc edge | 16 |
| Line | Two four-cycles containing both XY and bc | 32 |
| Total after normalization | | 56 |

Each Q contributes 1/sqrt(2), so each matching carries an overall 1/2. For scalar quadratic probes the five surviving monomials are B_b(X)^2 B_c(Y)^2, its exchanged partner, B_b(X)B_c(X)B_b(Y)B_c(Y), and the two C(X,Y)d_bc B(X)B(Y) orientations. Their coefficients are respectively **2,2,8,8,8**.

Independent recursive enumeration reproduced 105/60/56 and 8/16/32. An exact rational check compared all three blocks against the surviving matchings for all 36 symmetric canonical stress-component pairs: 108 equalities, all with zero residual. This used a synthetic positive-definite ten-variable covariance, not the physical Green function: C=LL^T, L_ii=3+i and L_ij=((3i+5j+2) mod 7)-3 for i>j, zero-based indices, with canonical matrices at r_X=3/4, r_Y=4/3. It checks polynomial factors and derivative-index bookkeeping; it is not an actual-source or physical-kernel test.

**3. Euclidean sign, topology, and renormalization**

For covariant h_ab, delta I_m=-1/2 integral h_ab T^ab. Thus exp(-I_m) contains exp(+1/2 integral hT). With <hh>=G D, contracting two such linear vertices gives

```text
(1/2!) (1/2)^2 G integral T D T = +(G/8) integral T D T.
```

At first order in G, taking log Z retains the source-normalized scalar expectation of this insertion. Consequently the argument's +1/8 multiplying M in log Z is correct; -log Z reverses the sign. This checks the two-linear-vertex term only. A quadratic metric vertex, tadpole/reference terms, source metric dependence, and composite/operator counterterms do not follow from this calculation. D must include the actual kinetic normalization, index measures, gauge and domain; the calculation does not identify D with the existing TT inverse.

After adding the graviton, mean and crossed graphs are distinct four-external-scalar exchange attachments. A graviton connects the two scalar-disconnected mean pieces, so log Z does not eliminate that sector. For a single real scalar the crossed block has the same perturbative order as the mean block. No flavor limit, small parameter, or physical cancellation suppressing it has been established. Its nonzero trace below supplies a particularly direct obstruction to treating mean stress as the complete response. Component norms are not entropy fractions.

The line sector contains a scalar and a graviton between the two bulk vertices, with d_bc as a spectator boundary propagator. It is a one-body self-energy topology. If the *completed*, renormalized boundary two-point function of the chosen single primary is held at fixed physical dimension and unit normalization, its separated correction delta d_bc^ren vanishes. The corresponding disconnected composite contribution, delta(d_bc^2)=2 d_bc delta d_bc^ren, then vanishes as well. This statement requires the full integrated self-energy, seagull, mass/wavefunction and boundary/operator normalization contributions in a common prescription. It does not set M_line to zero pointwise, remove an arbitrarily restricted vertex region, or hold an off-shell bulk covariance fixed. Composite-Q anomalous dimension/mixing, connected four-point exchange, and allowed local interaction terms are separate issues.

Topology alone also does not select the paper's Euclidean/Lorentzian vertex placements or fold windows. Setting alpha=beta=lambda gives d_lambda^2=partial_alpha^2+2 partial_alpha partial_beta+partial_beta^2: the cross-cap calculation omits the same-cap terms and is not a replica or entropy derivative.

**4. Source gap and conservation: exact but local qualifications**

The opposite caps obey |tau_b-tau_c|=1+s+t>=1. Hence

```text
0 < d_bc <= [2(cosh(1)-1)]^(-3/2).
```

For finite r, f_b>=sqrt(1+r^2)-r>0. On a compact bulk region, B_b and any fixed finite number of jets are bounded uniformly over the compact source support, in regular local frames. The bump source is integrable and nonnegative. Ordinary dominated integration therefore justifies the stated cross-cap source integrals and bulk derivatives at fixed separated points; mean and crossed blocks remain smooth across X=Y. The preparation gap is a sufficient restriction here, not a regulator for bulk coincidence. These statements give no same-cap source-coincidence subtraction, conformal-boundary estimate, modular-boost bound, or global graviton integral.

For the polarized canonical stress,

```text
S_ab(u,v) = partial_(a u partial_b) v
            -g_ab[(grad u).(grad v)+m^2 uv]/2,
div S(u,v) = [(Box-m^2)u grad v+(Box-m^2)v grad u]/2.
```

Thus mean and crossed blocks are conserved on their smooth bulk domain. The line block is conserved at X distinct from Y because its differentiated Green leg solves the homogeneous KG equation there. But (-Box+m^2)C=delta_g, so differentiation produces coincidence contacts. Independent symbolic checking of the stated radial H3 Green function gave its separated KG equation and unit small-sphere flux; the latter, not a separated residual, fixes the delta. Separated conservation cannot justify contact-free integration by parts. Source-supported Ward terms, metric variations, boundaries, and seagulls must be retained in the completed identity.

**5. The crossed source is not TT: the sharper physical gate is valid**

This independently confirms the [trace supplement](holographic_bulk_two_stress_trace_20261024.md). Write a=tau-tau_b, c=tau-tau_c, theta_b=phi-phi_b, theta_c=phi-phi_c. Direct differentiation with the global inverse metric gives

```text
grad f_b . grad f_c - f_b f_c
 = sinh(a)sinh(c)-cosh(a)cosh(c)
   +cos(theta_b)cos(theta_c)+sin(theta_b)sin(theta_c)
 = -R_bc.
```

Since B_b is proportional to f_b^(-3/2),

```text
grad B_b . grad B_c = (9/4) B_b B_c [1-R_bc/(f_b f_c)],
tr S(B_b,B_c) = -(1/2) grad B_b.grad B_c+(9/8) B_b B_c
              = (9/8) R_bc B_b B_c/(f_b f_c).
```

For b=c the trace vanishes. For opposite caps R_bc>=cosh(1)-1>0, and every other factor is positive at finite Euclidean bulk points. Therefore

```text
tr_X tr_Y M_cross = 8 tr S_X(B_b,B_c) tr S_Y(B_b,B_c) > 0.
```

Integration against the original nonnegative, nonzero source preserves strict positivity. In particular the integrated crossed block cannot be traceless in either leg. This is an exact source-specific statement, not an inference from finite-point numerical agreement. It says nothing about the sign of the full response or a gravitational contraction.

The proposed trace completion has the correct coefficients and sign. The KG product rule gives

```text
tr S(u,v) = -(Box-3)(uv)/4.
E[2 psi g] = -Hess psi+g Box psi-2g psi,
tr E[2 psi g] = 2(Box-3)psi.
```

With E[h]=8 pi G S, psi=-pi G uv supplies the required trace. Bianchi conservation and the trace equation then imply

```text
S_rem = S - E[2 psi g]/(8 pi G)
      = S + (g Box-Hess-2g)(uv)/8
```

is locally conserved and traceless. This agrees with the existing [cap trace construction](holographic_bulk_cap_constraint_results_20261013.md). It is a decomposition of the same minimal stress and Einstein equation, not adoption of an improved scalar action.

**Required physical qualification:** the old traceless mean-source treatment cannot supply the complete crossed exchange by itself. The particular conformal field does not choose homogeneous additions, admissible boundaries, source variations or the graviton covariance. The tensor response must match the chosen trace representative. The earlier [fixed-regulator TT domain result](holographic_bulk_finite_regulator_tt_domain_review_20261015.md) does not automatically establish the required global domain for this new two-stress source. Nor does a TT projection include the omitted physical trace response.

**6. Local integrability and the contact diagnostic**

The [complete-kernel coincidence analysis](holographic_bulk_compact_pair_review_20261004.md) establishes U=O(1/d) in regular Euclidean frames for the qualified full TT inverse, including its reconstructed tensor coefficients. Together with bounded mean/cross blocks on compact sets, it gives a locally absolutely integrable auxiliary contraction: the relative-coordinate radial bound is integral_0^eta r^2/r dr. This remains true after the bounded cross-cap source integration. It is a local feasibility result for that specified inverse; it neither makes the crossed source TT nor establishes the full physical contraction.

For M_line, W contains up to two derivatives of C~1/(4 pi d). The naive pointwise envelope is therefore U W=O(d^-4), giving integral_epsilon^eta r^-2 dr. **A nonintegrable upper bound proves neither divergence nor nonintegrability of the actual tensor contraction.** It only fails to establish absolute convergence by this estimate. Distributional second derivatives also contain contacts, whose multiplication with a singular inverse needs a common regulator/extension.

The de Donder example in the contact supplement is a correct independent warning against interpreting that envelope as a divergence. In dimension n>2,

```text
tr S(u,e_mu) = -(n-2)u_mu/2,
S(u,e_mu):S(v,e_nu)
 = (u.v)delta_munu/2 + u_nu v_mu/2 + (n-4)u_mu v_nu/4.
```

Subtracting the trace product divided by n-2 gives exactly

```text
S(u,e_mu):P:S(v,e_nu)
 = [(u.v)delta_munu+u_nu v_mu-u_mu v_nu]/2.
```

Independent exact symbolic contractions in dimensions 3,4,5 gave zero residual for all 50 component pairs, consistent with this general-dimensional derivation. For symmetric W_munu only (u.v) tr(W)/2 remains. With a flat translation-invariant massless Green function, W=partial_X partial_Y C and tr W=-Delta C is zero away from coincidence **but equals delta as a distribution**. This demonstrates a leading separated cancellation, not absence of self-energy/contact terms. P is not the project's full AdS TT kernel; curvature, mass terms and the other vertices are not covered by this diagnostic.

The supplement's common heat regulator also has the stated coefficient. Fourier transforms of C_epsilon and delta_epsilon are exp(-epsilon p^2)/p^2 and exp(-epsilon p^2). Therefore

```text
integral C_epsilon delta_epsilon d^3x
 = (1/(2 pi^2)) integral_0^infinity exp(-2 epsilon p^2) dp
 = 1/[4 sqrt(2) pi^(3/2) sqrt(epsilon)].
```

This is an exact regulated toy contact product. It is not a divergence coefficient or subtraction prescription for the physical AdS calculation. Pointwise tests, however accurate, cannot determine that prescription.

**7. Numerical evidence and disposition**

The protocol is appropriate for validating the separated polynomial and its actual-source implementation. Its combined Frobenius refinement gates do not establish relative convergence of every small component, global estimates, or distributional Ward identities. The separate [direct-source replay](holographic_bulk_two_stress_replay_protocol_20261024.md) addresses a useful factorization risk; the trace check addresses a physical input that norm agreement alone would miss.

Parent reports, not rerun here: all eight production gates passed over eight cases; Wick relative discrepancy <=3.509e-16; time32->48 change <=9.786e-9; angle64->96 change <=2.991e-15. The time12/angle20 direct double-source replay agreed <=8.655e-16 and passed three gates. See [production receipt](../data/derived/holographic-bulk-two-stress-v1/report.json), [saved components](../data/derived/holographic-bulk-two-stress-v1/cases.json), and [replay receipt](../data/derived/holographic-bulk-two-stress-v1/replay.json).

The saved [contact receipt](../data/derived/holographic-bulk-two-stress-v1/contact-check.json), read but not rerun, records nine zero symbolic residuals, zero full separated contraction versus -13/3 with the trace term omitted, and four passing heat/contact gates. The saved [trace receipt](../data/derived/holographic-bulk-two-stress-v1/trace-check.json), also read but not rerun, records positive crossed double traces 1.45068632267729e-7 and 9.5904138163941e-8, direct-positive-integral agreement <=5.33e-15, mean/cross double-trace ratio <6.74e-17, and three passing gates. These are compatible finite controls of the independently derived identities; they are not additional physical-kernel evidence.

**Disposition:** accept the argument and two supplements as a separated, normalized real-scalar matter ledger with a valid local feasibility split. No frozen-text correction is required. The substantive restriction is now explicit: a nonzero crossed **trace sector** accompanies the previously omitted crossed exchange, and the line sector has an unresolved **distributional contact/renormalization problem**. Any interpretation of these passes as justifying mean-stress-only matter, deleting the line integrand, replacing the full graviton by TT alone, or obtaining an integrated physical value would require correction. The action-selected full contraction, boundary/domain and contact prescription, remaining source/metric vertices, and original modular volume-and-surface identification remain gated. There is no physical kernel or entropy claim here.
