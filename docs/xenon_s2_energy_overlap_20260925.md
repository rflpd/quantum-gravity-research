# Fixed S2 window fails the atomic-model overlap gate

Previous goal turn: progress through response/data acquisition. This batch:
progress through a quantitative energy-overlap test that changes the next
action. Goal remains active; no discovery or empirical collapse constraint.

## Inputs and executed calculation

Verified local official XENON1T ER response and binning from tree
5a364bc8709f2561e5a013ddea6993a5a7c8e313. Hashes rechecked before use.
The ROI165.3-271.7PE is the authors' fixed example, not an optimized window.
Atomic reference: https://arxiv.org/abs/2608.07205v1,
local `data/raw/radiation-frontier-v1/atomic2026v1.pdf`.
The paper evaluates isolated-atom Ge/Xe rates in1-100keV and leaves
crystal/liquid interatomic correlations for future extensions. This is an
evaluated range, not a proven sharp mathematical validity threshold.

Runner `scripts/xenon_s2_energy_overlap.py`, `-W error`, exit0.
Outputs `data/derived/xenon-s2-energy-overlap-v1/report.json` and
`acceptance.csv`; runner hash retained.

Fixed-window acceptance peaks at a released energy node0.18803keV with
probability0.01978957. Computing piecewise-bin response weights gives:

| Diagnostic input shape | Fraction from1-10keV | Center-mask check |
| --- | --- | --- |
| Flat in deposited energy | 0.000505466 | 0.000520673 |
| Inverse deposited energy | 0.0000917734 | 0.0000950189 |

These are NOT normalized physical collapse spectra and do not include
neutral-atom cancellation. The second shape is deliberately only a
diagnostic: it must not be promoted to a low-energy radiation prediction.
The fractions therefore do not prove equivalent suppression for every
physical model. They show that generic smooth spectra favor energies far
below the current isolated-atom calculation's evaluated range.

Partial S2 edge bins assume locally uniform density; center masking gives
similar qualitative support. True-energy integration uses released node
responses and clips endpoint bins to0.05-10keV. Neither edge comparison
establishes fine-grid convergence of the detector response.

## Decision

Do not combine the fixed low-S2 example window with the1-100keV atomic
calculation to claim a calibrated bound. A reliable sub-keV extension would
need liquid response/charge correlations and photon-deposition validation;
the detector's ER matrix does not itself supply an emission spectrum.

This closes that specific pairing, not all XENON1T data or all collapse
models. A higher-S2 interval selected on physical response alone could
overlap the supported calculation, but would lose the authors' example
nuisance-adjusted event allowance. Do not select a new interval by scanning
the search data, or assume the24.7-event allowance transfers to it.

Next decision must precede a fit: either identify a published, accessible
sub-keV liquid-xenon emission calculation with a usable uncertainty model,
or establish a model-driven higher-energy window and explicit statistical
coverage treatment. Existing restricted RDF data and nominal-only response
uncertainties remain unresolved. No more numerical refinement of the same
fixed-window diagnostic is warranted.

No new downloads except primary-page verification; no external messages or
deletions. All processes terminal. Preserve null results and response assets.
