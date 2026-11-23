# Circular source normalization control

Date: 2026-09-26. Previous tail batch was progress. This batch checks amplitude
conventions using a separate point-particle source API, not a plunge replacement.
No new physics, external-code replication or observed waveform.

## Primary implementation evidence

Downloaded pybhpt1.0.0 source distribution without installing or executing it:
`data/raw/direct-wave-pybhpt-source-v1/pybhpt-1.0.0.tar.gz`.
2,330,903 bytes; SHA256 matches the retained PyPI metadata:
`03ac96d821abf5b2d24a987f97a10467f7f5c3ea52cbf9541eaf5635fdb5e5cd`.
UTC/URL receipt is alongside it. Tar members were read in memory, not extracted.

`cpp/src/sourceintegration.cpp` lines1185-1200 constructs the circular source
at a radial/polar turning point and multiplies its internal integrand by
`-8*pi/W/upsilonT`. The Wronskian has the same orientation as our calculation.
The installed angular module uses full-sphere-normalized harmonics; our polar
source convention requires multiplying them and their derivatives by sqrt(2*pi).
The library source factor is evidence for a sign/convention distinction, NOT
by itself a complete term-by-term derivation of the conversion below.

## Numerical comparison

`scripts/direct_wave_circular_normalization.py` constructs the exact circular
specialization of the source coefficients by setting the radial-potential
square root to zero analytically. It avoids treating subtraction error in that
zero as radial motion. It compares the resulting local source/W with pybhpt's
separate `TeukolskyMode.amplitude('Up')` API at four prograde circular orbits:

| Spin | Radius | Relative error after fixed conversion |
| --- | --- | --- |
| 0 | 8 | 1.39e-14 |
| .5 | 6 | 1.92e-14 |
| .7 | 6 | 4.30e-15 |
| .9 | 4 | 1.48e-14 |

The tested relation is `Z_library = -2*pi * local_raw_circular_coefficient`
when the latter uses our unit polar normalization. The same constant was used
for all cases, not fitted individually. It was first suggested by a one-orbit
exploratory ratio, then tested across these four cases; this is not a blind
prediction. Both sides use pybhpt radial machinery, so common radial errors
are not excluded. The source implementations are separate.

The existing generic inward-source coefficients approach the exact circular
expression when E is raised from the circular value by1e-8,1e-10,1e-12 with
L fixed. Relative differences decrease roughly tenfold per step, from about
3e-4 to3e-6, consistent with the induced square-root radial speed. This checks
the generic-to-circular limiting implementation, not a physical plunging orbit
with those circular initial conditions.

Immutable result: `data/derived/direct-wave-circular-normalization-v1/report.json`.
Executed under a30second external timeout in `.tools/pybhpt`; exited0.
The four amplitude and twelve limiting cases passed script assertions.
No new unit-test file. All sessions terminal.

## Interpretation and next action

Do NOT multiply the existing plunge frequency coefficients by-2*pi on the
basis of this control alone. A periodic source produces a Fourier delta and
a discrete harmonic amplitude; the plunge coefficient belongs to a continuous
frequency integral. Observer harmonic and inverse-transform conventions must
also be matched. The saved plunge coefficients remain unchanged and explicitly
labeled raw modal coefficients.

Next write the discrete/continuous reconstruction conversion explicitly and
test a finite-duration monochromatic source integral against its analytic
Fourier transform. That fixes which2*pi factors belong to the transform rather
than to the physical source. Then use the convention consistently for a small
set of additional plunge frequencies. Do not interpret constant normalization
or sign conventions as a physical discrepancy.

Broad research objective remains incomplete. This strengthens the GR control
pipeline; it provides no quantum-gravity parameter constraint.
