# GPS Author-Example Product Gate

Previous source recheck was progress: direct JPL access contradicted a stale
README access warning. This batch acquired one listed product pair from the
author's actual example epoch and inspected source and metadata, not spectra.

## Pinned Source Contract

Author repository commit4832c565e35ef8c4cf4629480b109bf8715b7e17.
`data/raw/gps-source-gate-v1/` retains AnalyseGPS.py (11548bytes) and notebook
(1954136bytes), with URL/time/SHA256 receipts. Both were read as text/JSON;
neither was imported or executed. Fetcher: `scripts/gps_source_gate.py`.

Source establishes:

- Example: GPS week2300/day0. Main notebook loops weeks2280..2313 inclusive.
- Legacy filenames: jpl23000.clk.gz and jpl23000.sp3.gz.
- Clock sampling30s;2881 bias epochs expected to produce2880 first differences.
- Fractional frequency is diff(clock bias)/30. Each clock is demeaned and
  weighted by inverse empirical variance before averaging.
- The notebook uses calculate_GPS_spectrum_single, not the opposite-orbit-pair
  function. The latter's docstring in the single function is misleading; inspect
  the body. Orbit data are not consumed by that actual single-series route.
- Shared clock reference means satellite-to-reference series are not independent
  sensors. Inverse individual variance does not encode full cross-covariance.
- Notebook amplitude confidence bands and marked features are published-analysis
  context, not a calibrated new-discovery threshold or fresh discovery.

## Bounded Acquisition

Listed under https://sideshow.jpl.nasa.gov/pub/jpligsac/2300/:

- JPL0OPSFIN_20240350000_01D_30S_CLK.CLK.gz:8242448bytes,
  SHA256 c8db078bd08b1e999b3878b527a3129b8d55ad3c40868e824ac8a2ed567af1be.
- JPL0OPSFIN_20240350000_01D_05M_ORB.SP3.gz:256532bytes,
  SHA256 0706b874260a22a48b3a1241cc442add32fd8a37f11837e5d33f8169245d6c93.

Total8498980compressed bytes. Originals, directory listing, acquisition/header
receipts in `data/raw/gps-product-pilot-v1/`; fetcher `scripts/gps_product_pilot.py`.
Both returned200, satisfied16MiB compressed/128MiB decompressed caps and passed
gzip EOF/CRC checks. Local hashes establish retained identity, not publisher
checksum authentication. Decompressed SHA256 hashes also retained; no expanded
bulk files stored. No additional weeks or days downloaded.

Clock header: RINEX3.00, GPS time system, USN7 reference, IGS20 frame; generation
timestamp20240901. Orbit header: SP3c,2024-02-04,289epochs,300s interval, GPS time,
IGS20. Current product-generation/version identity with the authors' original
legacy files remains unproven: a compatible epoch is not bitwise replication.

## Timestamp-Only Completeness Check

Parsing only AS identifiers and calendar fields (not bias/formal-error values),
using calendar datetime differences from2024-02-04 in the stated GPS time scale,
finds32satellites.31have exactly the set0..86400s inclusive at30s increments,
with2881records. G05has2872records, no duplicates or off-grid tags, and lacks
seconds20190,20220,20760,32280,48120,66450,66990,67410,76290. Completeness is thus
verified more strictly than the author's count-only selection for this sample.
The orbit receipt counts289epoch lines, matching its header; position values,
per-satellite orbit completeness and reference interpretation remain unqualified.

## Next Gate

Read authoritative RINEX-clock/SP3 field definitions and JPL product-generation
documentation; establish how missing values, event flags and reference changes
must be treated. Then implement a strict independent parser with timestamp-grid
tests, explicitly exclude G05 from the complete-series replay while retaining
its raw data, and reproduce the author's one-day processing descriptively.
Include synthetic finite-difference response and shared-reference controls before
interpreting any feature. Do not assume this processed product is a direct clock
measurement with unity transfer, or call a familiar artifact new physics.
The optical2023 final holdout and closed cavity branch remain untouched.
