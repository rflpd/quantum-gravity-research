# Equatorial Observer Reconstruction

## Progress And Scope

Previous turn: finite frequency coverage extended, with extension-only impact
checks passing. This turn reconstructs the equatorial observer contribution
and checks the accumulated resolution changes across the entire finite band.
It reveals a failed full-spectrum late-time joint gate. This is numerical
information, not a physical anomaly or an independently validated waveform.

Fixed theta=pi/2, phi=0, l=m=2, spin .7. For each frequency use the saved
polar angular eigenfunction s0, normalized to integral |S|^2 dx = 1:

```
raw(t) = integral Z_raw(omega) exp(-i omega t) d omega
equatorial(t) = integral Z_raw(omega) s0(omega)/sqrt(2*pi)
                          exp(-i omega t) d omega
equatorial_gaussian(t) = integral Z_raw(omega) s0(omega)/sqrt(2*pi)
                          exp[-(omega/2)^2] exp(-i omega t) d omega
```

No extra 1/(2*pi), no second radial response multiplication, no strain
conversion. These are finite [-2,2] single-spheroidal-mode contributions,
not a sum over all modes, a detector signal, or a spherical-harmonic projection.
The central estimate avoids exactly zero as before. Source-release clock
and startup durations 30/60/90M are unchanged.

## Verification

Reused 768 fine frequency nodes across 12 panels; total quadrature weights
sum to 4, all positive, all frequency nodes distinct and nonzero.
Verified 3360 selected source-array and angular-input files against saved hashes.
342 fine-grid nodes retain strict source-sampling failures. No new radial
integrations. Recomputed 129 angular values at two cutoffs for the independent
uniform-frequency-grid comparator on [.1,.9]; cutoff differences <1e-11.

The assembled raw response agrees with the previous saved total to maximum
absolute difference / maximum response magnitude = 1.766e-15. This checks
assembly bookkeeping, not independent physical accuracy. Two new tests pass:
known constant-spectrum inverse and explicit weighted complex summation.

## Whole-Spectrum Impact Gate

For every variant, add the separate panels' interval L2 coarse/fine differences
and source-resolution-change envelopes, dividing by that variant's complete
fine response L2 norm. The main positive [.1,.9] panel compares Gauss128
against the saved 129-node uniform Simpson spectrum, not the known failing
Gauss64 inverse. Other panels use their recorded alternate orders.

Summed resolution changes over 320..400M, as percentages:

| Variant | 30M startup | 60M startup | 90M startup |
| --- | --- | --- | --- |
| Raw | 0.20964% | 0.02173% | 0.00690% |
| Equatorial | 0.25208% | 0.02548% | 0.00687% |
| Equatorial + Gaussian | 0.19067% | 0.02209% | 0.00567% |

All three variants FAIL the joint 0.1% late criterion because of the 30M
startup. The other tested intervals (100..200,240..280,280..320,0..400M)
pass. The earlier extension-only pass remains valid in its stated scope;
it was not a full-spectrum accumulated budget. No threshold was changed.

Largest equatorial late 30M contributors (fraction of total): main positive
band 6.802e-4; [-1.65,-1.3] 6.195e-4; [.9,1.3] 5.802e-4;
[-2,-1.65] 5.483e-4. Errors are conservatively summed, not allowed to cancel.
These are measured resolution differences, not rigorous true-error bounds.

Sampled peak times change from 256M raw to 255.25M equatorial and 255M with
the Gaussian, at .25M time spacing, for all three startups. This is expected
sensitivity to weighting/filtering, not propagation speed, a GR anomaly, or
an arrival-time comparison with observations. Tiny recorded late startup
differences lie below the resolution-change budget and are not established
physical effects.

## Next Bounded Decision

Do not drop the failing 30M startup or fit anomalies to its late tail.
The failure is localized sufficiently to target refinement:

1. Independently refine the main positive [.1,.9] band using two Gauss96 panels
   and compare against Gauss128 and the saved uniform grid after weighting.
   This tests whether the main discrepancy is in the uniform comparator or
   the current fine estimate.
2. If required for the combined budget, refine [.9,1.3] and the two far-negative
   panels using Gauss96 vs64 instead of relying on their failing coarse32
   comparisons. Recompute the full accumulated budget, not just each addition.
3. Once numerical adequacy is demonstrated, prioritize a matched independently
   implemented physical comparator. Additional numerical precision alone does
   not advance the quantum-gravity objective. No discovery established.

## Reproduction

```sh
.venv/bin/python -m unittest discover -s tests -p test_direct_wave_observer_reconstruction.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/direct-wave/bin/python scripts/direct_wave_observer_reconstruction.py
```

Immutable output `data/derived/direct-wave-observer-reconstruction-v1` contains
all three time responses, compact fine spectra, additional angular values,
hashes, per-panel diagnostics and full interval gates. Runner refuses overwrite;
a new reproduction needs a versioned output path. All processes terminal.
