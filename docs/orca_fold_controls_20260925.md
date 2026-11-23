# ORCA Independent Fold Controls

Previous turn made progress: first nominal oscillated response-folded spectra.
This batch checks the contraction independently and extends numerical refinement.

## Independent Contraction

`scripts/orca_fold_controls.py` constructs sparse reconstructed-bin by true-bin
response operators separately for each final flavor, particle sign and CC/NC
channel. It first propagates flux on the true grid with an einsum contraction,
then applies the sparse response. This differs from the original response-row
weighting and accumulation. Shared flux and probability inputs mean this is
NOT an independent propagation model or external validation.

`.venv/bin/python -W error scripts/orca_fold_controls.py` exited0. Report:
`data/derived/orca-fold-controls-v1/report.json`.

- Identity-probability fold agrees with the original no-oscillation spectrum:
  maximum absolute bin difference1.0658141036401503e-13events.
- Oscillated fold agrees with the200pathpoint/8energy-node spectrum:
  maximum absolute bin difference1.5987211554602254e-13events.
- Neutral-current prediction conserves summed active flux: difference
  1.341149413747189e-13events relative to identity. Democratic mixing also
  conserves it. This assumes three active flavors and the release prescription.
- Randomly permuting serialized grid rows gives an identical reconstructed
  grid; labels checked for integer values, ranges, completeness and uniqueness.
- Four existing flux-parser tests rerun and passed.

## Published Normalization Anchor

Pinned paper2408.07015v2 table1 gives best-fit atmospheric-muon counts in
HPT/S/LPT order:7.1/22.2/87.5. Table5 gives rounded global normalization1.11
and muon normalization0.51. Applying their product to the acquired raw muon
template yields7.127088600648255/22.155240044709434/87.52839945011252,
matching all three displayed counts when rounded to one decimal place.

This supports applying the global and muon factors without the HPT/S
normalizations to this background component. It is a limited inference from
rounded table values, not a full confirmation of all nuisance conventions.
No extra time factor or fitted offset used. Table1 provides channel-by-channel
targets for the next reproduction; do not substitute only grand-total matching.

The paper's reported goodness-of-fit probability is1.20% (section5), already
published, NOT a newly discovered anomaly. Do not relabel it as quantum gravity.

## Refinement

The follow-on run uses(200,8),(200,16),(400,16) with unchanged physical inputs
and the previously declared numerical criteria. Results are recorded in
`data/derived/orca-oscillated-control-v3/report.json`; it is not a new physical
model fit. Original v2drivers remain in the v2directory; v3has its own snapshots.

Run exited0 on32Julia threads. Repeated200/8 probability file is byte-identical
to v2. Energy8to16 maximum bin difference1.83518e-7events, fractionalL1
6.04249e-10. Path200to400 maximum bin difference0.00384357events,
fractionalL1 1.26448e-5, Poisson-scaled squared difference6.09331e-6.
Both refinements pass all previously declared numerical thresholds.
Finest class totals HPT/S/LPT:1874.6362744376702/2069.9237667869456/
1903.7845258838372. Numerical precision is adequate for this provisional
nominal prediction; it does not qualify the physical/likelihood conventions.

Next: channel-by-channel published best-fit reproduction using explicit
nuisance transformations and energy-scale interpolation, not more numerical
resolution sweeps. All jobs terminal; goal active; no newphysics.
