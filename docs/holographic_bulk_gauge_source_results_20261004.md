# Gauge Source Balance and a Surviving Surface Charge

October 4, 2026. The bare EH gauge transformation is now checked with its
source term, and the actual prepared metric has a nonzero second charge
that surface boost invariance alone cannot remove. The finite-region
balance includes both charges and both stress contractions. This changes
the next task: establish the corresponding semiclassical surface identity
before calling the published selected surface contribution reproduced.
The original full reconstruction goal remains active and incomplete.

## Fixed Conventions and Derivation

Use the unmodified EH potential, fixed-vector Noether variation and
ordered current in the [protocol](holographic_bulk_gauge_source_protocol_20261004.md).
On the background vacuum AdS metric, define the linear sourced stress by
T_h=delta(G_ab-g_ab)/(8piG). The identity is

```text
omega_P(h,Lie_zeta g) = -d chi_zeta(h) - zeta_b T_h^{ab} epsilon_a.
```

The code independently differentiates the Noether charge, volume form,
inverse metric, connection and EH potential. It compares with all five
P-tensor terms for a non-gradient vector and two nontrivial metrics: a
TT scalar descendant and a conformal perturbation. All three symbolic
residuals vanish exactly for both. The conformal case retains its trace
and nonzero potential. Omitting the source or reversing the charge sign
fails. This is a convention-fixed check, not a homogeneous-mode claim.

For the actual preparation let h=kH[F], V=-k grad F/2,
q=Lie_xi F, zeta=[xi,V]=-k grad q/2 and k=-3G/sqrt(2). Then

```text
h' = h+Lie_V g = -k gF,
B' = Lie_xi h' = -k gq,
T_h = kH[F]/(16piG),  T_B' = kH[q]/(16piG).
```

The first stress relation was independently reconstructed from scalar
pairs in the prior batch. The second follows from the linear Einstein
operator on a conformal field and (Box-3)q=0, not an extra free mode.
Bilinearity, antisymmetry and the gauge-source identity give

```text
Omega(h',B')-Omega(h,Lie_xi h)
 = - integral_boundary chi_zeta(h) + integral_boundary chi_V(B')
   - integral_Sigma zeta.T_h + integral_Sigma V.T_B'.
```

Every boundary here has the induced orientation. On the exterior slice
the inner surface is -dY; increasing-Y cross-section charges have the
opposite sign. No sign is silently absorbed into the printed paper's X.

## Second Surface Charge

For a conformal variation B=s g in three dimensions, direct variation gives

```text
chi_V(B)_c = epsilon_ab c [V^b grad^a s - (s/2)nabla^a V^b]/(16piG).
```

At the regular bifurcation surface, q=0, but q_p=2pi F_p and
q_m=-2pi F_m. With g_pm=1/2 and epsilon_pmY=+1/2 this implies

```text
chi_V(B')_Y = -k^2 F_p F_m/(4G).
```

The direct symbolic calculation separately retains delta Q and i_V theta;
their respective values after multiplication by16piG are
4pi k^2 F_p F_m and8pi k^2 F_p F_m. Zero B' on the surface does not
set its derivatives, its EH potential or this charge to zero.

For the unchanged reflection-symmetric compact preparation F_p=F_m.
Independent40digit differentiation of the unsplit source agrees with the
analytic first derivatives to1.34e-15 relative. The increasing-Y integral is

```text
integral_X chi_V(B')/G = -6.544271953977179e-7.
```

Source40x80 to64x128 changes3.03e-10 relative, Y quadrature128 to192
changes1.90e-14, and Y cutoff8 to10 changes3.34e-16. These are numerical
refinement diagnostics, not rigorous floating-point error certificates.
The gapped compact source gives F_p=O(sech^4 Y), so this charge has an
integrable sech^8 Y bound. No distributional contour limit is involved.

A preliminary24x48-to40x80 point test at Y=.7 failed1e-6 with change
1.161686e-6. It is preserved as an explicit failing-coarse-grid diagnostic
and regression test; the accepted source refinement was prospectively
40x80-to64x128. The tolerance and physical normalization were not changed.

## Original Wedge Finite Balance

The [supplement protocol](holographic_bulk_gauge_surface_balance_protocol_20261004.md)
uses t=0, 1.05<=r<=2.5, -2<=Y<=2. Both currents use full P contractions;
both charges use independent four-face quadrature. At order36, divided by G:

| Quantity | Value |
| --- | ---: |
| Original bare Omega | 7.360551382141437e-7 |
| Transformed bare Omega | 4.2457422379013114e-7 |
| Boundary chi_zeta(h), all four faces | 7.360551382375249e-7 |
| Boundary chi_V(B'), all four faces | 1.0402800149764631e-6 |
| Volume zeta.T_h | -1.9232018672660927e-7 |
| Volume V.T_B' | -8.080259779139276e-7 |

The complete transformation residual is7.83e-11 relative. Order24-to36
changes the current difference6.44e-7; source refinement changes each
nonzero aggregate by at most1.46e-8. Dropping the second charge gives
normalized error3.34; dropping both stress terms gives1.98. These are
finite-slice errors, not percentages of a physical entropy observable.

## Literature Hypothesis Audit

Reference16 of the archived modular-Witten paper is
[Faulkner et al.,1705.03026v1](https://arxiv.org/pdf/1705.03026v1).
Its Appendix C uses the derivative conditions C.3 to remove the second
charge; section2.1 imposes classical extremality. Our B' has nonzero
normal derivatives of its tangential trace, so that particular proof
cannot be transferred unchanged. The newer paper's Appendix D instead
uses generalized, quantum extremality. These are different conditions.

This is a specific obstruction to the bare-EH vanishing shortcut, not
a refutation of the physical entropy result. A matter-state or surface
completion could compensate it; no such compensation is established here.
The earlier printed plus-to-minus change from3.42 to3.43 also remains an
explicit convention/derivation issue, not a choice to fit a target number.
See the separate [internal review](holographic_bulk_gauge_source_review_20261004.md)
for the qualified gauge and semiclassical interpretation.

The completed review derives the geometric interpretation, with
K_a the mean-curvature covector and delta_X A=-integral K_a delta X^a:
chi_V(B')|X=V^a delta K_a/(4G) for boost normalization2pi.
Classical extremality would kill this charge. Generalized extremality
instead requires delta K_a/(4G)=delta s_a, where s_a is the bulk entropy
shape derivative, and would identify the charge with V^a delta s_a.
That equality is a required state-dependent test, not an evaluated
matter cancellation. The internal AI review is not external peer review.

## Reproduction and Scope

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_gauge_source.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_gauge_surface_balance.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py' -q
```

Gauge-source report:11gates and fresh full replay pass;
SHA2564b7a7c173e2b7f8bc7b5a3a1c5db79821c0b9a9fd586b6d3c4cca940574cd5c3.
Finite-balance report:7gates and fresh full replay pass;
SHA2568a37e061685d962b501f7c947b8638c72eac6d63329b0116ef998cc65589e65a.
Primary PDF/text and retrieval receipt are retained under the corresponding
gauge-source raw/derived directories. Prior frozen reports are unchanged.
The full bulk unittest suite passes348tests in121.009s, including the8new
tests (not additive). Both fresh replay runs are terminal and pass.
All29unique input hashes from the two new and two preceding initial-response
reports were rechecked with no mismatches. The completed internal review
has SHA25634c5ff5e6376dd4c51f10196e24c3bcc483a78f91c7ae867cdda9705e139797f.
Its agent was read and closed; all parent calculation sessions are terminal.

This is implementation and hypothesis-audit progress. Literature originality
is unestablished. No full unprojected contour, physical selected diagram,
renormalized matter-state response, state transfer, complete order-G sum,
empirical discovery or unification has been obtained.

Next follow the [semiclassical surface matching decision](holographic_bulk_quantum_surface_next_20261004.md),
while retaining the unprojected contour, state dictionary and complete
same-order ledger requirements. Do not repeat the bare-current check as
though additional precision would settle the matter-state question.
