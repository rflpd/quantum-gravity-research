# Semiclassical QNM Prior-Art Audit

This audit examines the local 2026 preprint
"Semiclassical Quantum Corrections to Black Hole Quasi-Normal Modes"
(DOI `10.22541/essoar.177007181.14594591/v1`). The retained PDF identifies
itself as a preprint that has not been peer reviewed. It is useful prior art
because it claims a modified Regge--Wheeler calculation, but it is not
silently adopted as a validated solution for the current massive-field
branch.

## What The Manuscript Supplies

The manuscript uses a massless conformally coupled scalar in the
Hartle--Hawking state, writes a static metric as

```text
ds^2 = -A(r) dt^2 + B(r) dr^2 + r^2 dOmega^2
A=f(1+h a1),  B=f^-1(1+h b1),  f=1-rH/r,
```

and gives explicit functions `a1,b1` in Eqs. (24)--(25). It then writes a
Regge--Wheeler potential correction and reports a complex fundamental-mode
coefficient. This is a different state and field-content branch from the
current Matyjasek--Tryniecki massive, local DeWitt--Schwinger branch.

## Coordinate Consistency Gate

For the printed metric, the physical tortoise coordinate is

```text
drstar_phys/dr = sqrt(B/A)
                   = f^-1 [1+h*(b1-a1)/2] + O(h^2).
```

The manuscript's Eq. (27) instead prints the uncorrected Schwarzschild
coordinate `rstar=r+rH ln(r/rH-1)`. Converting the wave equation from the
physical tortoise coordinate to that printed coordinate and removing the
induced first derivative generates the equation-level term

```text
D = 2*s*(omega^2 - V0) + (1/2)*d^2s/drstar0^2,
s=(b1-a1)/2.
```

This term is nonzero for the manuscript's explicit `a1,b1`. With the common
source normalization stripped, the audit evaluates `|D/Vsc|` for the printed
`ell=2` frequency as approximately `0.213` at `r/rH=1.5`, `0.361` at `2`,
`0.897` at `3`, `3.21` at `5`, and `14.55` at `10`. These numbers are not
uncertainties or physical shifts; they show that Eq. (29) cannot be imported
as a complete coordinate-consistent potential without an additional
clarification or derivation. The audit does not assert that the authors could
not absorb the term through a different master-variable convention; the
printed equations do not document such a cancellation.

## QNM Inner-Product Gate

For `Im(omega)<0`, outgoing and ingoing QNM solutions grow exponentially on
the two real-tortoise-coordinate ends. The manuscript's Eq. (30) is written
with complex conjugation and `|Psi|^2`, then evaluated on a finite grid
`[-500 rH,+500 rH]`. Without an explicit analytic-continuation or regulated
QNM bilinear prescription, that real-axis integral is cutoff-dependent in
principle. The manuscript says custom code is to be made public upon
acceptance; no code was available in this audit.

## Decision

```text
source_prior_art_present = true
full_retarded_kernel_for_current_branch = false
coordinate_consistency_closed = false
QNM_bilinear_regularization_closed = false
current_massive_m^-2_or_m^-4_branch_validated_by_this_paper = false
new_physics_claim = false
```

This is a useful route map, not a failed search. It tells us that the next
credible gravitational-QNM batch must specify the corrected tortoise/master
variable and a convergent QNM bilinear or direct boundary-value solver before
using any reported coefficient. The current scalar-WKB controls remain
valid as explicitly labeled test-field proxies.

## Reproducibility

```bash
python3 scripts/audit_semiclassical_qnm_prior.py --run
python3 scripts/audit_semiclassical_qnm_prior.py --verify
python3 -m unittest discover -s tests -p 'test_semiclassical_qnm_prior.py' -v
```
