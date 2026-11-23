# GPS Ground-Control Feasibility

Previous turn completed authorized, reproducible cleanup: progress in storage
state, not new physics. This batch advances the pending reference-control gate.

## Verified Coverage

Rehashed the existing 2024-02-04 CLK product against its original SHA256 and
read gzip through EOF. Timestamp-only inventory found 119 ground AR identifiers,
113 with exactly 2,881 distinct epochs from 0 through 86,400 seconds in GPS time.
There were no duplicate or off-grid ground epochs. Incomplete stations and counts:
ANMG 2868, BOAV 2864, HNUS 2782, IISC 2880, SGOC 2857, ZECK 2862.
Every missing epoch is retained in the JSON inventory. HOB2 is complete;
USN7 has no AR records. Absence is not a measured zero reference fluctuation.
No ground bias/uncertainty value was converted or spectrum inspected.

## Historical Configuration

Two official logs were retained (50,047 bytes total), with URL, retrieval time,
HTTP status and SHA256 in `data/raw/gps-ground-stations-v1/receipts.json`.
DOMES identifiers were matched against the CLK header, not only station names.

- [HOB200AUS log](https://network.igs.org/api/public/download/HOB200AUS.log?lower_case=1):
  DOMES 50116M004; section 6.18 places an external hydrogen maser with 10 MHz
  input from 2023-03-27 onward (open end), covering the sample date.
- [USN700USA log](https://network.igs.org/api/public/download/USN700USA.log?lower_case=1):
  DOMES 40451S009; section 6.4 records external hydrogen maser, 10 MHz input,
  from 2020-06-10 onward (open end). Older section 6.1 steering notes are not
  evidence of the exact steering policy in 2024.

These are retrieved historical configuration entries, not contemporaneous
noise calibrations. Browser and downloaded log line numbers differ; use section
identifiers and the locally hashed files. Neither station identity nor clock
type establishes independent noise or a null response to the proposed field.

## What Would Break The Degeneracy?

An illustrative two-channel contract is

    satellite average = s + r + n_s
    ground comparison = g*s + r + n_g
    difference = (1-g)*s + n_s - n_g

Here the common-reference sign is absorbed into r. The response matrix has
determinant 1-g. A known g distinct from 1 can in principle separate signal and
reference. Unknown g leaves amplitude calibration unresolved; g=1 cancels the
signal as well. This is algebra, not a derived response for the actual product.
Ground and satellite solutions share GNSS processing, so their covariance
cannot be inferred from station separation or their different names.

Decision: HOB2 is a feasible timestamp/configuration candidate, not a qualified
physical control. Next inspect the JPL receiver/satellite estimation and time
reference conventions alongside the paper's propagation response. Derive the
response of a ground-ground comparison through that processing, including
correlated errors, before fitting amplitudes. Do not assume g=0 because both
ground stations have the same clock species. If the required processing response
cannot be established, stop physical attribution on this product and record
that limitation rather than expanding to more days or optimizing peaks.

## Reproduction

`scripts/gps_ground_inventory.py` and
`data/derived/gps-ground-inventory-v1/checks.json` retain the complete inventory,
header and source hashes. Acquisition outputs refuse overwrite. Three tests
pass: day rollover with deliberately unreadable amplitude fields, duplicate and
off-grid detection, and exact full-grid completeness. Run:

    .venv/bin/python -m unittest discover -s tests -p test_gps_ground_inventory.py

No physical discovery, threshold calibration or independent confirmation was
obtained. Active goal remains incomplete; no heavy-field branch was reopened.
