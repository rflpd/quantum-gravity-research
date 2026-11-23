# Mixture moment: primary derivation located

## Source and correction to the research direction

The author manuscript of Reed Essick, RNAAS5,220(2021), DOI
[10.3847/2515-5172/ac2ba7](https://doi.org/10.3847/2515-5172/ac2ba7), was readable
as [mirrored full text](https://www.researchgate.net/publication/355071280_Constructing_Mixture_Models_for_Sensitivity_Estimates_from_Subsets_of_Separate_Injections).
Publisher/ADS retrieval failed; this is a manuscript transcription, not verified
against a newly downloaded publisher PDF. Eq13 retains mixture weights outside
the squared residual. Eqs19-22 use duration fractions for disjoint periods;
the intrinsic draw probability can remain period-specific. Thus missing monthly
metadata need not prevent evaluating this particular approximation. It still
does not certify our2026 release's applicability or repeated-campaign coverage.

Repository exploration of gw-distributions at
`f772e0845f2428b24b6f7a94ce023d9973bf45a5` found generic I/O, not a verified
release-construction recipe in the inspected paths. Do not claim the entire
repository was exhaustively searched. ADS PDF returned HTTP403. No further
raw sources were retained this batch; cumulative retained-source bytes unchanged
at3,590,859,271.

## Implemented expression

Let m count ALL detections under the frozen cuts, M be total_generated,
w be mixture weights, and r=target/draw (zero outside target support).
The transcription diagnostic computes

`mu = sum(w*r)/M`

`v13 = sum(w*((m/M)*r - mu)^2) / (m*(m-1))`.

Do not replace w*r with a single combined weight inside the square. Do not
remove zero-target detected rows when defining m or summing centered residuals.

## Local measured results

Code: `scripts/gw_mixture_moment.py`.
Artifact: `data/derived/gw-mixture-moment-v1/result.json`.

- All selected rows:1,478,693; zero-target selected rows:1,339,894.
- Mean:0.11604327101587454, reproducing the frozen control.
- Variance expression:4.364012749386902e-06.
- Nominal relative sigma from expression:1.8002094750673887%.
- Expression effective count:3085.701514037865.
- Previous squared-weight concentration count:1555.6416146671334.
- Direct/expanded-expression relative discrepancy:5.0198560586078855e-17.

These are distinct diagnostics, not contradictory measurements. The1.80% is
not an empirically calibrated confidence interval. No population parameters
were fitted, support altered, weights clipped or detection cuts changed.

Three algebra fixtures, original-file SHA256 verification, baseline mean check,
expanded expression check and exact full-file result replay pass. No third-party
code was imported or executed. Replay:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_mixture_moment.py --verify
```

## Next gate

Stop searching generic I/O utilities for a variance answer already located in
the primary derivation. Test the Eq13 approximation under repeated synthetic
experiments matching fixed-count versus acceptance-stopped campaigns, keeping
within-period versus disjoint-period designs separate. Determine conditional
versus unconditional coverage and document failures. Then seek release-specific
justification for whichever case applies. This is statistical validation of
the data path, not a new physical model. A target-support proof and actual
scientific-model identifiability are still required before a catalog fit.

The full quantum-gravity goal remains open; heavy-curvature conclusions unchanged.
No batch jobs remain running, no new installation, deletion or raw acquisition.
