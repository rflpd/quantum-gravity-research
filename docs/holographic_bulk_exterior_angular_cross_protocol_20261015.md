# Source/azimuth crossed control

Freeze before launch. Reuse source48/64 baseline8 at distance3, radial4,
polar4, only after source64 full replay against source48 and hash/payload
checks. Keep all earlier failures. New cases: rotate baseline8 nodes in the
planar observer-centered plane by pi/8 with unchanged depths/volumes; generate
independent midpoint16 azimuth nodes at the same radial/polar rule/domain.
Run sources48/64 and Fourier24/32 on every case/observer ring, cutoff128,
k cutoff48, radial36, transition64, original weights and fixedQ36.

For each new case require relative threshold1e-3 on source integrated changes,
source absolute-node-change sum / fine total norm, spatial changes against
baseline at BOTH source orders, and source/spatial mixed difference / fine64
total norm. Also require the two existing integrated/absolute-node momentum
gates. Report absolute values and full pointwise diagnostics. Undefined ratios
fail aggregate gates, not silently zero. Mixed tensor is
[H64,new-H48,new]-[H64,base-H48,base]. It is not an error bound.

Never subtract unrelated node indices between spatial rules; only same-node
source/momentum comparisons have per-node change sums. Rotation and increased
order are separate controls; neither provides a general alias-free guarantee.
Strict semantic geometry audit applies separately to each case. Preserve exact
state weights, observer/source identity, complete coverage and finite values.

Use32 processes and one declared numerical thread per library. Record startup
environment and all local input/artifact/payload hashes. Exclusive output; no
resume interface. Save terminal report even on failed gates. Passing is only
source/azimuth control at fixed radial4/polar4/distance3. Radial/polar/joint
refinement, cutoff/panel and image qualification, domain/tail closure, collar
completion and the full state/metric/modular volume+surface/matter/shape/
counterterm/entropy objective remain. No fitting or new physics claim.
