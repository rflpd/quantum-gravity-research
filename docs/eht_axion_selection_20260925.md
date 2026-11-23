# EHT polarization: source and observable selection

Previous turn: progress, closed a noncompetitive radiation benchmark.
This turn: progress, identified a recent calibrated-data release and rejected
two unsuitable observables before acquisition. Goal active, no discovery.
Prior S0-2 access/likelihood and superradiance-estimand closures respected.

## Primary sources and access

Official https://eventhorizontelescope.org/for-astronomers/data lists
2026-D01-01,2018/2021polarimetry, updated29June2026. Web tool readable;
local downloader got403, recorded and not bypassed.
Linked release https://datacommons.cyverse.org/browse/iplant/home/ckc/EHTC_M87-2018%2B2021_Jul2026 .
Indexed official README reports six datasets:2018Apr21 and2021Apr13/18,
each at227.1/229.1GHz. Absolute EVPA, parallactic angle and network
calibration are applied; leakage and residual R/L gain amplitudes are not.
2021R/L phases assume zero intrinsic Stokes V. These facts come from the
indexed README, not inspected visibility headers. Downloaded HTML is an
application shell, not the actual README or UVFITS. No visibility data acquired.
Indexed README MD5 d4127347b576e1424a4731f3eb310c76 is NOT verified locally.

`scripts/eht_axion_source_gate.py` acquired three pinned primary PDFs and
HTML shell; hashes/errors in `data/raw/eht-axion-source-gate-v1/receipts.json`.
No remote source executed. Sources:

-https://arxiv.org/abs/2105.04572v2: existing axion constraints from2017
 polarization; time/spatial EVPA analysis is prior art, not our idea.
-https://arxiv.org/abs/2311.01565v1: closure-trace axion constraints;
 text explicitly states invariance under overall EVPA rotation (theta0).
 Pinned v1 used, not asserted to be latest publication version.
-https://arxiv.org/abs/2603.03244v1: newer jet/soliton phenomenology;
 conditional predictions, not a calibrated observed axion signal.
Also checked https://pirsa.org/26050052 : May2026talk by Zhiren Wang
describes closure-trace work on2017 data. Does not establish whether someone
has already analyzed this newer release; no novelty claim for that extension.

## Quantified feasibility

`scripts/eht_axion_cadence_gate.py`, `-W error`, exit0.
Artifact `data/derived/eht-axion-cadence-gate-v1/report.json`.

Rest-frame T=h/(mass energy) gives47.8665days at1e-21eV and4.78665days
at1e-20eV. No exact cloud binding/redshift or cross-year phase-coherence
model imposed. Three observing dates are not a dense light curve; actual
within-night sampling remains unknown until UVFITS inspection.

For chi_i=A+RM*lambda_i^2, the achromatic estimator has weights
[-56.5261,57.5261] at the two listed frequencies. Equal independent
angle errors are amplified80.65times in A. This is conditional algebra,
not actual EHT noise, and ignores wrapping/source spectral differences.
Do not call these closely spaced bands decisive Faraday discrimination.

## Chosen observable and next gate

Investigate spatially varying, time-dependent polarized structure with
calibration-insensitive closure traces, not uniform rotation (which they
discard), a bright-ring radius identified with a photon ring, or a fit to
three reconstructed images. This is an established method, not new physics.

Next bounded action: obtain the actual public README/file inventory through
the release's normal public interface, then select the smallest calibrated
visibility product. Inspect quadrangle/time coverage, polarization products,
thermal errors, averaging and calibration assumptions before any inference.
Need a physically specified spatial signal, flexible plasma null, injection
recovery and source-model sensitivity, with no guaranteed coupling bound.
This axion search would test beyond-standard-model physics around a black
hole, not on its own establish quantum gravity or unify GR and QM.

No fit, no candidate, no external messages/deletions; all processes terminal.
