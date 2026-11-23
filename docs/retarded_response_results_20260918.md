# Finite-Mass Retarded Response: Results

## Decision

**A known flat-space quantum response is now calibrated; no black-hole quantum
ringing prediction or discovery follows.** The finite particle threshold is
not itself a resonance. The reviewed nonlocal black-hole proposals do not
provide a ready-made replacement for the required matter stress kernel.
This is a bounded source audit, not an exhaustive absence or novelty claim.

Standing continuation remains active. The next targeted task is to examine
whether reported growing black-hole field correlations survive conversion to
stress-energy response, before treating them as gravitational instabilities.
Do not expand the stopped heavy/local search or invent a curved kernel by
substituting a covariant wave operator into the flat result.

## Source Audit

[Anderson, Molina-Paris and Mottola](https://arxiv.org/abs/gr-qc/0209075v1)
give a causal stress-response framework and an explicit massive-scalar
Minkowski calculation. PDF locations: Eqs. 3.4, 3.9-3.11; 4.2-4.5; B37a,
B44, B46-B47. We reproduce only its tensor channel. The kernel needs local
contact terms/subtractions as well as the stress commutator. It is not the
expectation value of stress alone. The independent local gravitational
counterterms are not inferred by our calculation.

[Rahaman's fractional-operator proposal](https://arxiv.org/abs/2511.11726v1)
was checked in the PDF, including Eqs. 1, 3-4, 11, 25, 36 and Appendix-I.
Its specified spatial operator is not a supplied covariant matter-loop
susceptibility. We found a dimensional-normalization concern described below;
no author clarification or QNM overlap computation was performed.

[D'Agostino and De Falco](https://arxiv.org/abs/2507.01698v2), Eqs. 1-5,
29-39, address a Deser-Woodard auxiliary-field gravity model. Their axial
analysis is gravitational, not merely a scalar test wave. However, that
model is not thereby matched to our quantum scalar or Dirac field. Its full
perturbation derivation was not reproduced or certified in this audit.

The machine-readable source decisions, PDF hashes, review depth, queries and
metadata-only leads are in `data/index/retarded_response_source_audit_v1.json`.
Three PDFs with receipts retained: **1,755,595 bytes**, acquisition 2.001675 s;
offline check 0.006574 s. Cumulative counted sources: **2,172,210,728 bytes**.
Receipts attest local first retrieval, not publisher signatures.

## Reproduced Quantity

Conventions: eta=(-,+,+,+), hbar=c=1, m>0, Minkowski vacuum, q=k^2/m^2,
k^2=|p|^2-(omega+i0)^2. Our dimensionless response is Fhat=960*pi^2*F_T.
The subtracted polarization obeys Pi_R=-(k^2)^2*F_T. The spectral density
rho_T is unrelated to the earlier normalized lifetime symbol rho.

The implementation changes variables in the spectral dispersion integral:

```text
Fhat(q) = 2q integral_0^1 du u^6/[4+q(1-u^2)].
```

For real q<=-4 an explicit cut prescription is essential; naive quadrature
is rejected. A separate QUADPACK Cauchy-weight quadrature checks the real
principal value above threshold. The absorptive sign is checked against
the positive spectral density, including negative-frequency conjugation.
This is an implementation cross-check of published formulas, not a fresh
loop derivation or independent experimental confirmation.

All **39 fixed cases** pass: six spacelike, eight timelike/threshold, four
upper-half-frequency, 18 derivative-expansion, three projector cases.

- Largest spacelike closed/integral difference: 1.38e-45 with 60-digit
  arithmetic. This is internal agreement, not 45-digit physical accuracy.
- Largest above-threshold real principal-value difference: 2.67e-15 in
  double precision; the predeclared tolerance was 1e-10. Reported quadrature
  errors are estimates, not rigorous numerical enclosures.
- Flat tensor projector transverse, traceless, idempotence and orthogonality
  residuals are at most 2.78e-16; ranks are five and one for off-shell tensor
  and scalar projectors. This is not a count of five propagating gravitons.
- Cut signs satisfy Im(Pi_R)=pi*rho_T for positive frequency. Im(Fhat) is
  negative, so confusing F_T with Pi_R would reverse a physical sign.
- Fhat(-4)=-2/5 is finite. Its ratio to the first derivative-expansion term
  at this endpoint is 7/5. This does not bound a curved or state-dependent
  response, and the series error bound is not applied at its convergence edge.

The low-energy coefficients calculated from the integral are
`1/14, -1/252, 1/2772, -1/24024, ...` for successive powers of q.
For N terms and |q|<4, the geometric expansion of the denominator gives

```text
|remainder| <= |a_(N+1) q^(N+1)| / (1-|q|/4).
a_1=1/14; a_j/a_(j-1)=-(j-1)/(4j+10).
```

This analytic remainder applies only to this known flat scalar-loop form
factor. It is not a full EFT error bound. Tests reject use outside the disk,
null projector division, invalid inputs and an unimplemented lower-half-plane
QNM continuation. Evaluating four points does not establish global causality.

## Dimensional Concern

Our inference under explicit conventions: geometric M and ell_nl are lengths,
derivatives have inverse length, and microscopic couplings are held fixed.
The printed deltaL=ell_nl^(2s)*(-Delta)^s has length power zero, whereas L0
has power -2. Giving epsilon power -2 makes their sum dimensionally valid,
but the relative shift then scales as
`epsilon*ell_nl^(2s)*M^(2-2s)`, not their displayed M^(-2s) dependence.
Alternatively, a dimensionless epsilon requires a different dimensionful
coefficient, such as ell_nl^(2s-2). We did not substitute a repaired model.

Under the additional stated eikonal assumptions k~ell/M and omega~ell/M,
the omega^2 denominator gives ell^(2s-2), not ell^(2s). The ledger checks
these powers at s=1/4, 1/2, 3/4. An unstated coupling redefinition might alter
interpretation. This is a conditional consistency objection and an exclusion
from our pipeline, not a discovery, misconduct allegation or full refutation.

## Missing Bridge

A flat quadratic action cannot determine the earlier cubic Weyl operator:
its expansion about flat space begins at h^3 and has no quadratic contribution.
Consequently the new calibration does NOT independently reproduce the earlier
heavy cubic coefficient or determine its finite-mass black-hole continuation.
An arbitrary independent cubic term is a concrete ambiguity in that inference.

A credible curved calculation still needs a specified state, renormalized
two-point stress response and contact terms, consistent mean geometry,
linearized conservation/gauge identities, horizon/infinity boundary data,
controlled local matching and continuation onto the QNM sheet. These entries
remain null rather than guessed. A thermal symmetric noise kernel and a
retarded commutator are different objects; equilibrium relations cannot be
assumed for a nonequilibrium state.

Metadata leads, not downloaded or reproduced: the [2026 classical Green-function
calculation](https://arxiv.org/abs/2603.07747v1) supplies propagation, not quantum
stress susceptibility; the [2026 Planck-star spectrum](https://arxiv.org/abs/2602.19833v1)
explicitly limits its effective-metric interpretation; a [thermal Schwarzschild
noise approximation](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.85.044037)
is not automatically the desired retarded kernel. The [four-dimensional
Hadamard-growth lead](https://arxiv.org/abs/2407.21108) motivates the next
stress-observable audit, not a gravitational-instability claim.

## Reproduction

```bash
.venv/bin/python scripts/audit_retarded_sources.py
.venv/bin/python scripts/retarded_response_calibration.py --run
.venv/bin/python -m unittest discover -s tests -p test_retarded_response_calibration.py -v
```

Ledger: `data/derived/retarded-response-v1/calibration_20260918T171657693743Z.json`,
21,220 bytes, SHA256 `2929c4f25c26ba8607040a3977726b241301586bdc172899a1a9b52478384a80`.
Code SHA256 `044308fd13c7cf4be61cbe0501808510ac9621882256a3473fc0169b018c3310`.
Config SHA256 `14bf8ca55b62dc1fec656109c6bfbdaec562901820e8c0c4efac9392de927c98`.
Contract SHA256 `6f4b0515e24fd3d2a828e039beffa70341fb74698c683cb00fd04d70844e56a3`.
Source ledgers end `171234078917Z` and `171728136602Z`. PDF text conversions
are retained in the same derived directory, not counted as acquired bytes.

One worker; 0.436249 s calculation excluding import/source verification.
mpmath 1.3.0, NumPy 2.5.3, SciPy 1.18.1; no installations. All saved scientific
fields and source hashes reproduce with the same code. Twelve new tests
passed first execution; **236 main tests pass in 2.012 s**. Separate ringdown
and native suites were not rerun. Logs: `data/verification/discovery_retarded_*`.
No new QNM solves, observations, fits, holdouts, MCMC, author-code execution,
paid work, outreach or deletion. All subprocesses completed. The research
goal remains active; this calibration does not meet its discovery criterion.
