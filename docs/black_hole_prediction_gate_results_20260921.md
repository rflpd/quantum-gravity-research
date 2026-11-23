# Black-hole prediction assessment: no-go for production

Date:2026-09-21. Approved scope:
[execution record](black_hole_prediction_execution_20260921.md), implementing
the unchanged [selection plan](black_hole_prediction_selection_plan_20260921.md).

## Decision

**NO_GO_UNRESOLVED_CONTROL_AND_COMPLETION. Close candidate B for now.**
The precise all-field coupled absorption result is not shown to be redundant
by the seven targeted sources inspected, but its novelty is not established
by that absence. More importantly, the current project lacks a justified
observable-level truncation uncertainty and a bounded complete calculation.
Those were explicit progression requirements, not tasks to waive after reading.

This is not proof that the calculation is impossible or uninteresting. It
is a decision not to launch a production search or another prerequisite batch
on the present evidence. No absorption correction, full quantum wave operator,
observed anomaly or gravity/quantum unification was computed in this batch.

## Precisely defined prospective result

The candidate is a formal leading charged-fermion-loop coefficient, in the
ell2 odd-metric/even-electromagnetic sector of a nonextremal magnetic RN
reference model. Use asymptotically flat, canonically flux-normalized channels
with a unit incoming gravitational wave, outgoing waves at infinity and a
regular ingoing solution at the future horizon. In a real, order-reduced local
action without extra open channels,

```text
A_g = 1 - |R_gg|^2 - |R_eg|^2
Delta A_g = -2 Re[ R_gg,0^* Delta R_gg + R_eg,0^* Delta R_eg ]
```

The second line follows by differentiating the first with respect to a
bookkeeping epsilon multiplying the specified one-loop action at epsilon=0.
It includes conversion back into an outgoing electromagnetic wave; subtracting
only gravitational reflection would not define total horizon absorption.
The formula presumes canonical asymptotic flux normalization at each order;
otherwise derivatives of the flux-weight matrix are also needed.

Fix ADM mass M, magnetic charge q, particle mass m, gauge coupling g and
asymptotic frequency omega in that derivative, with declared renormalized
low-energy couplings and independent Wilson coefficients. Do not fix the
corrected omega*r_h while allowing r_h to shift: that changes the physical
frequency. Earlier omega*r_plus reference values label the uncorrected model.
Independent local operators remain nuisance theory coefficients for a physical
total prediction. A conditional matter-loop coefficient can still be useful,
but does not identify a unique ultraviolet theory or prove quantized gravity.

## Equation-level novelty and equivalence table

| Primary source | Actual scope and locator | Relation to the proposed result |
| --- | --- | --- |
| Bastianelli/Davila/Schubert0812.4849v1 | Eq4.6; Sec5 weak-field matching including total derivatives | All-field one-loop leading curvature/two-gradient action is already known; not a completed coupled absorption observable |
| Nomura/Yoshida/Soda2004.07560v2 | Eqs3.25-30 and3.33-41 | Coupled magnetic-hole perturbations for derivative-free two-invariant nonlinear electrodynamics already exist; substituting only a local field Lagrangian omits derivative/curvature operators |
| del Rio/Ester2401.08783v2 | Eqs12-15,72-73,101-102; conclusions | Charged corrected backgrounds and coupled axial waves already exist, treating weak-field DH and quartic EH sectors separately; a generic quantum shift is not new |
| Karbstein2108.02068v1 | SecII Eqs1-2, pp3-5; SecIII and conclusions | Independent flat-space route to exactly two derivatives and arbitrary field powers, not the curved six-field gravitational operator or a bound on all omitted derivatives |
| Karbstein1903.06998v2 | Eqs7-9, PDFp3 | Corrected leading strong-magnetic-field all-loop asymptotics; not a finite-field, curved, two-invariant response remainder bound |
| Abe/Noumi/Yoshimura2305.17062v2 | Sec3.1 validity, printedpp13-14; Eqs5.3-5.6 and caveat | Strong-field EH black-hole validity already separates slow variation and failure of weak-field truncation; its extremality conclusions are not nonextremal absorption errors |
| Ahmed/Al-Badawi/Sakalli2608.23620v1 | Sec2 Eq2.1; Sec6 Eq6.1 | Exact solution within a quadratic NLED model at b=a/2, not the EH ratio7a/4; transmission is for a minimally coupled scalar, not coupled gravitational absorption |

Links: [Bastianelli](https://arxiv.org/abs/0812.4849v1),
[Nomura](https://arxiv.org/abs/2004.07560v2),
[del Rio/Ester](https://arxiv.org/abs/2401.08783v2),
[Karbstein derivatives](https://arxiv.org/abs/2108.02068v1),
[Karbstein loops](https://arxiv.org/abs/1903.06998v2),
[Abe et al.](https://arxiv.org/abs/2305.17062v2),
[Ahmed et al.](https://arxiv.org/abs/2608.23620v1).

All seven version histories were checked; cached versions match the listed
latest arXiv versions at inspection. In particular1903.06998v2 explicitly
corrects a factor1/2 in the reducible contributions relative to the earlier
and published versions. The exact quadratic-NLED action and corrected all-loop
page were visually inspected and their images retained. We did not execute
author code or independently certify these papers' complete results.

Potential gap: a fixed-input, strict-loop, full-magnetic-field leading-gradient
coupled absorption coefficient with the background/current corrections included.
That is narrower than every broad topic in the table. Four additional full
texts plus three cached sources do not certify that no equivalent result exists.
Searches included absorption, magnetic black holes, DH curvature couplings,
derivative expansions and strong-field loops; no fifth new full text was opened.

## Physical window: plausible, not certified

Use canonical Maxwell density -F^2/4, kappa^2=8*pi*G, F_theta_phi=q*sin(theta),
hbar=c=1 and the non-reduced Planck mass M_Pl=G^(-1/2). Reuse the previously
checked definitions with r0 the uncorrected outer horizon:

```text
eta = kappa^2*q^2/(2*r0^2),  0 < eta < 1
mu = m*r0,  chi_h = g*q/(m^2*r0^2),  x = m/M_Pl
mu*chi_h = g*sqrt(2*eta)/(sqrt(8*pi)*x)
```

At fixed species x,g and fixed eta, mu and chi_h cannot be scanned independently.
The earlier mu=1000,eta=0.5,g=0.3 cases at different chi_h described different
hypothetical species. Their mass conversions were not rerun. A putative
strong-field yet slowly varying family instead requires an overlap

```text
1 << chi_h << g*sqrt(2*eta)/(sqrt(8*pi)*x),  mu >> 1
alpha = g^2/(4*pi),  alpha*beta1*log(chi_h) << 1
beta1 = 1/(3*pi) for spinor QED in Karbstein's convention
```

The logarithmic condition concerns asymptotically strong-field loop counting,
not an all-radius error bound. B decreases to zero at infinity; a strong-field
asymptotic formula alone cannot cover the full scattering domain. Large field
strength does not itself imply rapid variation or large spacetime curvature.

For example, analytically on the classical exterior let y=r/r0>=1 and
f=(1-1/y)*(1-eta/y). Then B=q/r^2 and

```text
|d_(proper radial) B|/(m*|B|) = 2*sqrt(f)/(mu*y) <= 2/mu
```

This simple background-gradient diagnostic establishes why a slow-variation
window is possible. It does not control the perturbation's tensor derivatives,
response functions at strong field, quantum state, or its scattering sensitivity.
In particular, a static-observer frequency diverging at the horizon is not by
itself proof of EFT failure; one must assess regular ingoing solutions and
appropriate local invariants/frames. No such complete wave-domain check was
performed here. The local large-mass action is not a choice of a complete
quantum state: del Rio/Ester explicitly notes after Eq12 that its asymptotic
expansion loses state information. The execution record's adiabatic-vacuum
language is a working approximation, not a verified global-state prescription.

## Error inventory that prevents a pass

* Gradient/curvature: higher-derivative and higher-curvature field-dependent
  coefficients and their induced operator envelope are unbounded in this
  project. Karbstein SecII explains why higher momentum orders of the same
  two-point tensor do not simply generate the full higher-gradient action.
* Loops: a formally well-defined one-loop coefficient need not dominate every
  omitted higher-loop effect. Known constant-field leading logarithms do not
  bound the curved finite-field response derivatives. The 1PR/1PI functional
  distinction must be handled consistently before combining higher-loop
  external-field formulas with a self-consistent background calculation.
* Background and flux: the required order-epsilon quadratic operator includes
  S1''[phi0]+S0'''[phi0]*delta_phi, with S0''[phi0]*delta_phi=-S1'[phi0].
  The loop Hessian alone is insufficient. Corrected constraints, order
  reduction, horizon conditions and conserved current remain unassembled.
* Matching/state: pure-gravity and allowed mixed local coefficients, quantum-
  state contributions outside the local expansion, and particle content need
  an explicit conditional specification. Their being small was not proved.
* Observable propagation: no justified bound maps the omitted operator to
  Delta R or Delta A_g. Small density ratios, quadrature errors or a nearly
  unitary solution of a truncated model do not provide that bound.

This does not assert that higher loops necessarily exceed the proposed full
one-loop result. It separates formal perturbative coefficients from a claimed
physical prediction with quantified omitted terms. Arbitrary effective
coefficients can also mimic a single scalar absorption shift if their response
is nonzero; resolving that needs additional fixed matching or independent
observables, not better floating-point precision at one frequency.

## Remaining work and cost assessment

| Required output | Reusable part | Missing part / cost status |
| --- | --- | --- |
| Corrected stationary background at fixed M,q | Classical RN and background insertion | Complete variation, integration constants, regular shifted horizon; symbolic cost not measured |
| Coupled order-reduced wave operator | Classical six-field constraints and derivative-free control | Full matter action plus induced background, continuation and consistent elimination; cost unbounded by existing pilots |
| Physical current and boundary normalization | Classical current and Green-identity checks | Corrected higher-derivative variational current and horizon/asymptotic matching |
| Absorption coefficient | Existing classical/local radial infrastructure | Corrected operator required first; independent radial and insertion formulations |
| Total conditional uncertainty | Known hierarchy indicators | Omitted-term envelope and observable sensitivity bound missing |

The shortest credible route is still the full dependency chain above, not
one more classical test grid. After deriving the operator, two frequencies,
two incident columns and two formulations would already imply eight radial
column solves before boundary and precision refinements. This is a bookkeeping
lower-level task count, not an executed pilot or an upper bound on total work.
No defensible aggregate time/CPU estimate for the symbolic closure can be
inferred from the earlier short classical tests. **The bounded-completion
gate therefore fails as well as the controlled-prediction gate.** More workers
do not supply missing equations, assumptions or error estimates.

## Execution and preservation

Steps1-2 completed within the stated scope. Step3 produced an analytical
necessary-window assessment, not certified complete control. Step4 mapped
the shortest complete work and found no justified upper budget. Step5 is
the no-go decision. Four new full texts reached the reading cap; three
cached papers were reused. **No new numerical science run, synthetic case,
operator build or scattering solve was launched.** No case grid was needed
to diagnose the failed gates; consequently no numerical specification or new
science test suite was warranted. The previous full suite was not rerun.

New PDFs+receipts:4,345,936bytes. Cumulative counted retained acquisition:
2,200,823,347bytes. This is not total disk use or network traffic. Acquisition
was serial with no failure/retry. Ahmed PDF text extraction exited zero with
one font-type/embedded-font mismatch warning; the unchanged PDF and inspected
page image are retained. Other conversions exited zero without warnings.
No installations, paid services, observations, author-code execution, external
messages, publication or deletion. No active background worker remains.

Ledger: `data/index/black_hole_prediction_gate_v1.json`. Sources/derived text
and page images use the `black-hole-prediction-gate-v1` directories. Small
checkpoint and receipt: `data/verification/black_hole_prediction_gate_*`.

```bash
.venv/bin/python scripts/black_hole_prediction_gate.py
.venv/bin/python scripts/black_hole_prediction_gate.py --checkpoint
```

Default mode checks cached source receipts without downloading and writes a
fresh audit report. Checkpoint mode additionally checks frozen dependencies,
cached source identities and every archived member. Syntax/integrity checks
are not science tests or peer review. The small bundle supplements older
backups. Source hashes establish byte identity, not scientific correctness.

## Restart rule

Do not resume this production target merely because the previous classical
checks passed. Reopening requires a genuinely new input: an independently
reviewable reduced operator/control argument or a specifically bounded missing
derivation, plus a supported novelty case. No new prerequisite batch is
proposed by default. A replacement research candidate is not selected here.
The broad unification goal is unfinished; this decision prevents treating
incremental verification as evidence that a final theory is approaching.
