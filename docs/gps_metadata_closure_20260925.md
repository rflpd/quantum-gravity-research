# GPS Attribution Pilot Closure

Previous batch was progress: it established the estimator-response requirement
and retained primary processing documentation. This batch completed the promised
bounded metadata check. Decision: **CLOSE_CURRENT_GPS_PHYSICAL_ATTRIBUTION_PILOT**.
This is a local qualification failure, not a refutation of published constraints
or proof that GPS cannot test new physics. Do not repeat metadata searches or
download additional clock days absent a new, specific response-calibration input.

## New Verified Evidence

Three source payloads (45,543 bytes) were retained by
`scripts/gps_metadata_gate.py` in `data/raw/gps-metadata-gate-v1/`.
URL/time/status/size/SHA256 receipts include decompressed hashes. Gzip streams
were read through EOF within bounds. No additional clock measurements fetched.

The [legacy IGS14 week-2300 archive](https://sideshow.jpl.nasa.gov/pub/JPL_IGS_Products/IGS14/2300/)
does exist, including the old filenames. Earlier inability to find the legacy
products at jpligsac is not global unavailability. We did not download those
clock files or establish their byte identity with the authors' original input.

The [legacy weekly summary](https://sideshow.jpl.nasa.gov/pub/JPL_IGS_Products/IGS14/2300/jpl23007.sum.gz)
was generated February 14, 2024 and names USN7 throughout February 4-10. It
contains orbit/clock overlap diagnostics, clock stability, residual and site
summaries. Its clock repeatability removes a global linear fit across overlapping
solutions. That statistic is not an independent absolute reference-noise model
or spectral detection threshold. Its weekly station total cannot be equated to
the number of clocks in one daily file.

The [native metadata](https://sideshow.jpl.nasa.gov/pub/JPL_GNSS_Products/Final/2024/2024-02-04.meta.gz)
contains IGS20, antenna-calibration references, USN7 and generation timestamp
2024-08-31 01:33:56. It has no software-version, input-tree, observation-weight,
joint covariance or injection-response fields. Native metadata and the legacy
summary describe different processing generations; neither is silently attached
to the retained September-generated CLK as its exact configuration.

The checked sources do not supply a reproducible signal-injection path through
the actual estimator. No claim is made that such information cannot exist
elsewhere. Continuing this particular pilot without it would not answer the
attribution question. Preserve all data, source receipts, parser tests and
failed-assumption controls; no further deletion is justified by this closure.

## Retained Scientific Lessons

- Approximate common satellite response is degenerate with unrestricted common
  reference noise, under the explicitly tested assumptions.
- Ground-clock availability and a known clock species do not certify an
  independent physical null after joint network estimation.
- Reprocessing generations and formal errors must not be substituted for exact
  transfer calibration and full noise treatment.
- No significant signal was found or excluded by our pilot. No ground-amplitude
  scan, holdout opening or physical-coupling fit was performed.

## Next Route: Qualification Only

A search of local docs/scripts found no prior entry for the O1-O4a isotropic
stochastic-background release, unlike the already studied compact-event routes.
The official [LVK release G2502630](https://dcc.ligo.org/LIGO-G2502630/public)
lists per-run/per-baseline cross-correlation spectra, magnetic-noise budgets,
plotting scripts and published posterior products. Browser access succeeded at
the full LIGO-prefixed URL; the abbreviated URL failed. No payload acquired yet.

The [cosmology paper](https://arxiv.org/abs/2510.26848) reports constraints, not
a detection, across early-Universe scenarios. Replotting these constraints would
not be a discovery. A processed cross-spectrum can be useful only after its
normalization, frequency mask, variance, calibration and correlation treatment
are established; availability of a text file is not likelihood qualification.

Next bounded batch: read the isotropic search paper and release plotting script,
then acquire at most one listed cross-spectrum and its required metadata. Reproduce
one published fixed-template statistic before any alternative fit. Audit
astrophysical foreground and correlated terrestrial noise before selecting one
physically derived alternative. Check newer O4b products before freezing a
training/validation split; do not pool overlapping releases as independent data.
Do not reopen ringdown, dispersion or heavy-field branches under a new label.

The broad quantum-gravity/black-hole goal remains active and unachieved. This
turn changes the research route based on evidence, not the definition of success.
