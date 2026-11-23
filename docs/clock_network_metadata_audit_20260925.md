# Clock Network Metadata Audit

## Acquisition

The2023 archive from [Zenodo16539534](https://zenodo.org/records/16539534)
was acquired within the previously documented90MiB cap. Exact87204378bytes;
publisherMD5 d72833aa30a5f43f500ca111329bf412 matched. SHA256:
`1da17551f7a4920d5c1cd3df82d19ff28fc5afbadbd8390810af77393aed4989`.
Original: `data/raw/clock-network-2023-v1/campaign.zip`.
Receipt includes URL, time, source metadata and acquisition-script hashes.
About120GiB remains free, above100GiB reserve. No2022 archive fetched.

Remote preview failed in the browser, so the permitted bounded full-archive
fallback was used. `scripts/clock_network_acquire.py` checks size/checksum,
inventories ZIP members, and reads only small YAML entries. No archive programs
executed, no data files extracted or amplitudes parsed.16 original YAML files
are preserved under numeric local names, with member mapping and hashes in
metadata.json. Inventory contains360 entries including directories.

## Format And Gaps

[The producer's format specification](https://github.com/INRIM/optical-link-data-format)
defines a scaled comparator (nu_B-rhoBA*nu_A)/sB, not necessarily a plain ratio
or antisymmetric difference. Nominal ratio numerator/denominator require
arbitrary precision. Counter interval, timestamp position (lag) and weighting
are optional metadata fields. Flags distinguish invalid0, experimental1 and
valid2. The format labels timestamps MJD; that alone does not determine their
time scale or averaging-window position.

All16 released channel YAML records omit interval, lag and weighting. The
release's advertised1s grid is not proof of a one-second rectangular counter
kernel. Metadata includes nominal-frequency strings, scales and some redshift
or uncertainty fields. Missing fields or zero uncertainty entries must not be
interpreted as absence of systematic uncertainty or as permission to reapply
corrections. Original numeric strings remain intact; use Decimal or an equivalent
exact parser for subsequent ratio calculations, not binary floats.

Five channels contain PTB_Sr3_CombKnoten, the clock with the previously documented
uncorrectable shift. They remain archived but are provisionally excluded from
discovery modeling. Eleven channels remain for further qualification; this is
not eleven independent detectors. Channel availability, valid overlap and
time-series noise covariance are not yet established.

## Next Gate

Inspect only comment headers and timing/validity columns, plus the paper's
acquisition methods, to resolve scale, counter weighting and applied corrections.
Preserve flags1 and2 separately. Determine whether useful synchronized coverage
exists after the declared PTB-Sr3 exclusion. Do not silently fill missing metadata
with package defaults. If response calibration remains unavailable, retain a
coverage-only result rather than fitting a physical coupling.

The prior source-search turn was progress: identified accessible records and
changed acquisition selection. This turn verifies real payload access and finds
specific metadata gaps. No new physics, spectral search or jobs left running.
