# Simulation sources: temporal suitability gate

## Decision

No checked source supplies a ready-to-use, independently justified hourly
spatial-polarization covariance for our2021 axion search. This bounded search
is not proof that no suitable dataset exists. It does rule out treating these
specific leads as immediate solutions or downloading them indiscriminately.

Previous turn made progress by quantifying a required prior. This batch pins
source metadata, reads newer simulation work and verifies a decisive cadence
mismatch. No physics discovery, empirical fit or external contact.

## Cooling simulations

Primary paper: Long et al.,2026, arXiv2606.16818v1,
https://arxiv.org/html/2606.16818v1
Journal DOI10.1093/mnras/stag1149, published17June2026.
The paper finds polarization variability depends on radiative cooling. Its
images use10 gravitational-time spacing and M87 mass6.5e9solar masses.
Its data-availability statement offers data upon reasonable author request;
no public time-series download is given there. Its emission normalization is
not tuned to the observed0.5Jy flux. Therefore these models are informative
alternatives, not automatically a calibrated M87 nuisance prior.

Local exact HTML and extracted paragraphs:
`data/raw/eht-simulation-papers-v1/cooling.html`.
SHA256 d2d5dcacc7e739a7f3d2f6eba8a41c598e7bc736665874c17bdd3a4a2776c8ca.
Local publisher fetch403 recorded; public arXiv acquisition succeeded.

Executed dimensional calculation in `scripts/eht_simulation_cadence_gate.py`:

    t_g = GM/c^3 = 8.89325 hours
    published snapshot spacing = 10 t_g = 88.9325 hours = 3.70552 days

At this uniform cadence, the Nyquist period is7.41104days, longer than the
illustrative4.8day signal. More importantly, such sampling does not directly
measure hourly slopes. One hour is0.112445t_g. Even receiving those snapshots
would not by itself resolve our stated prior requirement. Denser underlying
output or independently justified dynamics would be needed; interpolation
cannot be presented as evidence about unobserved rapid variability.

## Illinois public fluid library

Public browser: https://thz.astro.illinois.edu/v3_grmhd.html
Reference: Dhruv et al., arXiv2411.12647v1,
https://arxiv.org/html/2411.12647v1
This is a non-radiative ideal-GRMHD fluid library; its public release covers
the25000-30000t_g interval. Radiation/polarization require postprocessing.
The portal lists v5 as forthcoming. These distinctions prevent substituting
fluid output for an observed or ray-traced polarization movie.

The ordinary browser API for MAD spin+0.94 returns1001HDF5 entries; an example
is torus.out0.05000.h5, displayed size144.04MB. Inventory JSON117118bytes and
source pages are pinned under `data/raw/eht-simulation-source-gate-v1/`.
No HDF5 payload fetched, no byte-accurate total estimated, and no cadence
inferred from file names. A fluid-to-observable pipeline would need validated
electron thermodynamics, viewing geometry, frequency, radiative transfer,
resolution and sufficiently dense physical-time output before prior use.

## Misleadingly named search lead

Zenodo13912497, "M87's polarized maps", was checked through its public API.
The actual response lists10PDF maps, labelled POS1/POS3 and1995-1999, not a
numerical GRMHD movie. Metadata retained; no PDFs downloaded. Search-result
volume estimates were not treated as authoritative file inventories.

## Local artifacts and checks

- `scripts/eht_simulation_source_gate.py`: archive pages and metadata receipts.
- `scripts/eht_simulation_papers.py`: public manuscript HTML and provenance.
- `scripts/eht_simulation_cadence_gate.py`: executed time-unit conversion and
  cadence assertions; report under `data/derived/eht-simulation-cadence-v1/`.

All commands terminal. Per-source403 is retained, not hidden by runner exit0.
No author request, restricted-data access or large payload download attempted.

## Next bounded action

Keep the2021 empirical axion fit unqualified. Before another simulation search
or expensive ray-tracing effort, inspect the public code accompanying the
published2017 axion analysis (https://github.com/XueXiao-Physics/Axion_EHT_2021).
Identify exactly how it handles intrinsic source variation, calibration and
time sampling, and whether its released likelihood can be reproduced without
inventing missing nuisance inputs. This is a reference benchmark, not a way
to import an unjustified prior or call a published result our discovery.

Any future candidate movie must pass an explicit contract: numerical Stokes
arrays, time units and ordering, cadence suited to the tested period, physical
emission parameters, convention checks, and model diversity. No treating a
convenient simulation as the true source. Overall research goal remains active.
