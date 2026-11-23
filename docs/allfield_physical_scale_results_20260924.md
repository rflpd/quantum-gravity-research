# Physical scale and production decision

Date: 2026-09-24. Previous user-facing turn answered the goal question but
made no research progress. This batch adds a reproducible SI conversion and
changes the research allocation decision. No discovery is claimed.

## Fixed model, not an astronomical source

The existing e=.3, eta=.5, mu=1000, chi_h=1 fixture implies:

| Classical reference quantity | Value |
| --- | ---: |
| Outer horizon radius | 2.70090e-28 m |
| ADM black-hole mass | 0.272776 kg |
| Hypothetical particle mass | 7.30597e14 GeV/c^2 |
| Frequency at omega*r_plus/c=.2 | 3.53315e34 Hz |
| Frequency at omega*r_plus/c=.5 | 8.83288e34 Hz |

The dimensionless particle mass and radius were already known in the
research-direction calculation. The addition here is the explicit SI
black-hole mass and frequency interpretation, not a new physical relation.
Stored digits facilitate replay; input G uncertainty limits physical accuracy.
The fixture evaluation coordinate r=2 means twice the classical horizon
radius, not 2 meters. The reference frequencies are prescribed inputs, not
calculated modes. These are source-frame quantities without cosmological
redshift. No observed object, population, lifetime or detection rate is inferred.

Derivation: q=chi_h*mu^2/e, r_plus/l_Pl=sqrt(4*pi/eta)*q, and
M_ADM=(1+eta)*c^2*r_plus/(2*G). The RN normalization agrees with the
[primary v2 source](https://arxiv.org/html/2004.07560v2), HTML Eq159,
and our stored lapse. PDF and HTML equation numbering differ.
The browser source was inspected; the already cached PDF hash is retained
in the receipt. No new raw source was acquired.

The particle Compton-length route reproduces the charge/eta radius; the
sum of inner and outer RN roots reproduces the ADM mass. Reconstructions
of mu, chi_h and eta pass the predeclared 1e-50 arithmetic tolerance.
Separate ordinary-float formulas pass 1e-12 relative checks. These are
independent arithmetic routes within the same theory, not external review.
Missing-2*pi and missing-charge mass-factor negative controls are rejected.

## Why relabelling fails

With e and particle mass fixed, hold eta fixed and rescale r_plus by s.
Then q must scale by s, mu by s and chi_h by 1/s. Alternatively, doubling
mu while holding chi_h and eta fixed halves the implied particle mass.
Tests verify both examples. A stellar-mass interpretation therefore requires
a different benchmark and revised field/derivative regime, not a unit change.

## Physical control table

| Requirement | Evidence and decision |
| --- | --- |
| Local numerical curvature-sector benchmark | Full u32 matrix and block checks pass; finite-order diagnostics only. |
| Strict one-loop contribution to a physical flux | Incomplete: background shift, constraints, current and continuation still needed. |
| Total physical truncation error | Unbounded: nominal hierarchy and weak B^4 ratio are not remainder bounds at chi_h=1. |
| Unknown UV contributions separated | Not established; finite local coefficients cannot identify a unique UV origin. |
| Empirical source and usable measurements | Not established for this sub-kilogram magnetic benchmark. |
| Discovery or unification | Neither established. |

The [loop-hierarchy audit](allfield_loop_hierarchy_results_20260924.md)
does not prove that higher loops dominate a flux correction. Conversely,
the much smaller numerical quadrature differences do not bound those loops.
No coefficient cancellation, observable projection, rigorous tail bound or
full two-loop action was supplied in this batch. These remain unknown, not
failed numerical tests. The earlier fixed-loop expansion and physical ADM
mass/charge matching conventions remain unchanged.

**Decision: retain this fixed benchmark as a numerical/theoretical control;
do not continue it as near-term astronomical discovery production.**
The [absorption no-go](bh_absorption_gate_results_20260924.md) stands.
No additional expensive Hessian grids or automatic chain of prerequisites.
This does not exclude primordial black holes, other masses/fields, laboratory
experiments or quantum gravity generally. No universal sensitivity limit was
derived. Completing the formal one-loop calculation could still be legitimate
theory work, but requires a separately justified scientific question.

## Next selection gate

Reopen candidate selection, not an already closed numerical scan. Require
one named physical departure, an explicit observable, an actual source or
experimental regime, and a nuisance-aware falsification route BEFORE a large
calculation. Rank by identifiable signal relative to both measurement error
and theoretical remainder, not by CPU utilization or ease of passing tests.

Carry forward inspected exclusions: the superradiance estimand comparison
found no matched-model discrepancy; the shield lane lacks calibration
products; the old flat retarded response does not supply a black-hole kernel;
heavy single-species vacuum curvature shifts already have a small conditional
envelope. None is reopened by the present scale conversion. Further candidate
screening must inspect their later records rather than restart those audits.
No new candidate has yet passed this gate; the overarching goal stays active.

## Reproduction

New files: scripts/allfield_physical_scale.py,
tests/test_allfield_physical_scale.py, the matching pre-calculation contract,
and data/derived/allfield-physical-scale-v1/checks.json.
The receipt pins code, contract, fixture, constants and cached source hashes.
The runner writes exclusively and will refuse to overwrite the result.

Replay without rewriting:

```bash
.venv/bin/python -m unittest tests.test_allfield_physical_scale tests.test_allfield_loop_hierarchy
```

Eight tests passed in 0.010 s. This includes four new scale tests and four
existing hierarchy tests; it is not a rerun of the entire research suite.
One serial process is appropriate for this small arithmetic check. No jobs
left running, installations, raw acquisitions, deletions or external outreach.
