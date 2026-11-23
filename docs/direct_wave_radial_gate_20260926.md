# Single-frequency radial control

Date: 2026-09-26. Previous angular batch was progress. This batch obtains a
physical homogeneous radial solution and fixed-radius source value; no
trajectory-integrated waveform, event fit or new physics.

## Environment and provenance

Installed isolated `.tools/pybhpt`: pybhpt1.0.0, numpy2.2.6, scipy1.16.3.
Existing analysis environments unchanged. Binary wheels only; `pip check`
passes. Installation URLs/hashes/environment are in
`data/raw/direct-wave-pybhpt-gate-v1/install.json`; PyPI metadata and acquisition
receipts are alongside it. Installed pybhpt wheel SHA256 matches PyPI:
`81144fcdef07a741bc47536e930bce5b2a9756e591fe7c56e0ec3befb331cdf8`.
Documentation fetches by the local helper returned403, retained in receipts;
browser access and installed source were used instead. No bypass attempted.

Primary API reference:
https://pybhpt.readthedocs.io/en/latest/notebooks/radial.html
The library supplies homogeneous In/Up solutions and derivatives for real
frequencies. Its separate bound-particle amplitude API is NOT being used as
a plunge integrator. The documented tortoise coordinate fixes an additive
constant important to asymptotic phases.

## Calculation and results

Script `scripts/direct_wave_radial_gate.py`; immutable report and arrays:
`data/derived/direct-wave-radial-gate-v1/`.
Parameters: s=-2,l=m=2,a=.7,omega=.5,M=1. Radii 2.2,2.5,3,4,6,10.
Angular inputs read from the previous independently evaluated qnm/Jacobi
report, whose hash is retained. The radial solver's lambda agrees within1e-12.

Compute the conserved Wronskian:

```
W = (Rin*Rup' - Rup*Rin') / Delta
```

GSN,TEUK,AUTO relative variation across these radii is <1.8e-13.
Their radial values/derivatives agree in max-norm ratios below6.2e-14;
Wronskian method agreement is below2.8e-13. These are methods within ONE
package and may share boundary information, not three independent codes.

Forced MST gives W approximately4.9412+6.5366i at2.2-3, but drifts at4,
more at6, and fails severely at10 (relative change2625). Retain that failure.
Do not use a forced-MST full radial grid. This establishes a numerical
limitation of the tested setup, not a general package/theory error.

Boundary-specific MST evaluations (only In near the horizon, only Up far out)
approach their unit-transmission leading asymptotes. Horizon gaps1e-3,1e-4,1e-5
give ratio errors1.21e-3,1.21e-4,1.21e-5. Up radii100,1000,10000 give errors
.0314,.00310,.000310. These support the convention; finite-radius checks do
not prove exact normalization. In that convention inferred incident amplitude
W/(2i*omega) is6.536587661185753-4.941203897066387i.

At r=2.2 the exact-ISCO-constants source operator gives
-0.08275194456122195+0.17074953767251405i. Dividing by W gives
0.010533199714847032+0.02062217154085406i.
This is a LOCAL source factor, not an emitted wave, source integral, detector
signal or physically measured amplitude. The particle mass, phase, trajectory
measure and angular observer factor are not integrated here.

Two new tests pass: tortoise derivative and five-point differentiation of
radial solutions versus their supplied first derivatives. Script assertions
cover angular-eigenvalue agreement, W conservation, method comparisons and
boundary trends. Scope remains this one frequency/spin and selected radii.

```
.tools/pybhpt/bin/python scripts/direct_wave_radial_gate.py
.tools/pybhpt/bin/python -m unittest discover -s tests -p test_direct_wave_radial_gate.py
.tools/pybhpt/bin/python -m pip check
```

## Next

Use TEUK/GSN for a bounded continuous-source calculation, checking W on its
actual integration grid. First implement the generic-energy geodesic with a
turning-point-safe variable and conservation tests; do not reuse the old
exact-ISCO radial identity with altered energy. Then test one source frequency
with resolution and endpoint variations before a full spectrum. Preserve the
published release-radius discrepancy as unresolved. Cross-paper observable
normalization remains an explicit check, not a fitted scale to hide differences.

All sessions exited. Broad objective incomplete; no discovery.
