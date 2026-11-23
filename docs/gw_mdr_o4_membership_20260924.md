# O4a Dispersion Acquisition and Frozen Membership

## Result

The retained archive contains 43 old alpha-zero event files identical byte for
byte to our earlier release and 40 nonoverlapping new events in the authors'
combined selection. No new density values were evaluated in this batch.
This is data qualification, not an anomaly or independent detector analysis.

## Provenance

- Release: https://dcc.ligo.org/LIGO-P2600129/public (v2).
- Download: https://dcc.ligo.org/public/0206/P2600129/002/MDR.tar.gz
- Local source: `data/raw/gw-mdr-o4-v1/MDR.tar.gz`.
- Compressed size: 198,631,206 bytes, matching recorded HTTP Content-Length.
- SHA256: `09e98eaed4360f7f645be6c39329a4e32a309fe65c9a86db14b76483e832490e`.
- No publisher checksum was supplied on the inspected landing page. The local
  hash establishes replay identity, not publisher-attested integrity.
- Full gzip read to EOF passed its CRC/length checks. Archive members were
  inspected in place, not extracted to filesystem paths.
- Retained source total: 4,036,657,091 bytes. Free disk at check:
  129,278,214,144 bytes, above the 100 GiB floor.

## Selection and Checks

`scripts/gw_mdr_o4_membership.py` parses literal assignments from the authors'
plotting script using AST, without executing it, and reads the event-name CSV.
The default alpha-zero path selection was also inspected directly in source.
The exclusion is GW231123_135430, preserving the published analysis choice;
GW231028_153006 remains included with the default grid. No outcome-based
selection or exponent search was performed.

`data/derived/gw-mdr-o4-v1/membership.json` records all names, member paths,
source/script/mapping hashes, and the 43 old-file hash comparisons. Checks
require unique archive member names, unique event lists, disjoint periods,
exact old membership, and exact coverage of the default new alpha-zero files.
Additional waveform variants are not substituted silently.

Replay command:

```sh
.venv/bin/python scripts/gw_mdr_o4_membership.py
```

An existing manifest must match exactly; the script does not overwrite a
different selection. The new density payloads are not read by this script.
The second execution passed exact manifest replay; Python compilation also
passed. Both executions completed, with no remaining batch process.

## Next Gate

Qualify the physical-amplitude prior, waveform, cosmology and calibration
conventions against the linked analysis paper and supporting material. Freeze
the numerical comparison protocol before evaluating the new grids: alpha=0
only, old 43 versus new 40, then cumulative 83, using prior-correct products
and the established support/refinement controls. Do not treat the cumulative
83 as an independent confirmation of the old 43. Event nonoverlap also does
not remove shared pipeline and calibration systematics.

If an essential convention cannot be established, label the comparison
conditional or defer inference rather than asserting the gate passed. A
posterior interval excluding zero would itself not establish new physics.
No new discovery, calibration certification or theory bridge is claimed.
