# Finite-Mass Heavy-Field Form-Factor Audit

The local heavy-curvature calculation is controlled only in its declared
large-mass expansion. This bounded follow-up tests the same known massive
scalar tensor form factor at the saved Schwarzschild `ell=2,n=0` frequency
scale, using

```text
q = -(M omega_0)^2/(mM)^2
```

with `p=0` as an explicitly declared flat-space scale control. It compares the
closed form with the convergent low-energy series and its analytic remainder
bound for `mM = 10, 20, 50, 100, 1000`.

## Decision

The calculation is a finite-mass **validity audit**, not a black-hole response
calculation. The exact form factor and every declared series remainder bound
are stored in the JSON report. At the smallest tested mass ratio, `mM=10`,
the expansion parameter is already small because the saved dimensionless mode
frequency is `|M omega_0| ~= 0.384`; the series audit therefore tests a
controlled small-`q` regime rather than an order-one nonlocal enhancement.

This does not prove that a curved black-hole response is small. A curved
stress kernel, state, contact terms, spatial-momentum treatment and QNM-sheet
continuation remain absent. It does establish that the known flat scalar-loop
form factor does not itself invalidate the local expansion at this declared
frequency-to-mass scale.

Headline values from the saved run:

| `mM` | `abs(q)` | leading-term relative difference | 8-term remainder |
| ---: | ---: | ---: | ---: |
| 10 | 1.475448213e-3 | 8.639714827e-9 | 1.238088751e-34 |
| 20 | 3.688620534e-4 | 5.399336808e-10 | 4.722093929e-40 |
| 50 | 5.901792854e-5 | 1.382195465e-11 | 3.244836674e-47 |
| 100 | 1.475448213e-5 | 8.638690625e-13 | 1.237798155e-52 |
| 1000 | 1.475448213e-7 | 8.638680384e-17 | 1.237795249e-70 |

The leading-term column is a local-versus-exact flat form-factor diagnostic;
it is not a black-hole frequency shift or an observational error bar.

## Reproducibility

```bash
python3 scripts/heavy_form_factor_validity.py --run
```

The run overwrites the deterministic report
`data/derived/heavy-form-factor-v1/report.json`. Dependencies, config hash,
script hash, software version and all numerical rows are recorded there.

Verification status: the four-test focused suite
`test_heavy_form_factor_validity.py` passes, as does the independent JSON
headline check. A repository-wide unittest run is not green because the
unrelated `test_allfield_action_units.ActionUnitsTest.test_receipt_hashes_fresh_replay_and_wrong_gauge_scale`
test fails; that code path does not touch this audit and is retained as an
open repository-health issue rather than hidden.

Verified hashes:

```text
scripts/heavy_form_factor_validity.py
040da82016a99a3aaf0152d3a41e21b29bf74836336ac3e14b06935160a834c7
config/discovery_heavy_form_factor_v1.json
50506f9c7904d5b0f5a39e7a1327c3ab32c07dff747e8e01d87730aad88c4e61
data/derived/heavy-form-factor-v1/report.json
2bdfdb5a06792ea908a6dfb85d51d8aea1335fddd37a1e2074189bcb7a340bf4
```
