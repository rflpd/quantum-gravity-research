# Clock Network Timing And Flag Audit

## Result

Parsed timestamp and validity columns only from328 archived data files,
8505457rows across16channels. Frequency and uncertainty columns were not
converted or analyzed. Archive SHA256 was reverified and all read ZIP entries
passed their built-in CRC checks. All timestamps/flags finite, flags limited
to0/1/2, and no duplicated published timestamp within a channel.

The predefined four-site star has11746 coincident nonzero-flag records:

- NPL_YbE3-PTB_Yb_CombKnoten
- NPL_YbE3-INRIM_ITYb1
- SYRTE_Hg-NPL_YbE3

These pairs avoid PTB-Sr3. They share NPL-YbE3 and may share link noise;
they are not three independent confirmations. Matching published timetags
does not establish physical simultaneity or contiguous exposure duration.

## Timing Precision And Initial Failure

The first script attempt required timestamps to be within1ms of an integer
second. It failed at0.0432001529s on INRIM/NPL and produced no result directory.
Inspection showed six-decimal MJD timestamps: the published quantum is0.0864s.
This is a representation precision issue, not established hardware mistiming.
Nearest-rounding would imply up to43.2ms quantization uncertainty, but the actual
rounding procedure has not been verified.

The amended audit does NOT relax a physical synchronization criterion or snap
times to seconds. It matches integer microday ticks after verifying compatibility
with that grid, and reports the integer-second residual separately. Therefore
the overlap count is a nominal timestamp-coincidence result only. No phase fit
or transfer-function assumption follows from it.

## Flag Convention

Every channel has zero flag2 records. All nonzero flags are1. A strict flag2
selection yields zero overlap, while nonzero selection yields11746. The
[release description](https://zenodo.org/records/16539534) defines0 as invalid
and other values as valid. The generic format additionally distinguishes1 as
experimental and2 as valid. Preserve that convention mismatch explicitly;
do not claim the release has no usable data merely because flag2 is absent.
Nor does flag1 establish calibration quality. Do not remap flags silently.

## Headers And Methods

All328 comment headers are retained in the output. The sampled per-channel
headers identify `06-calc-clocks.py`, generation timestamps, the comparator
and flag columns, and two systematic-uncertainty columns. They do not supply
the missing counter response in the inspected examples. The paper HTML search
for counter/synchronization returned no matches; that search is not proof that
the methods are undocumented elsewhere. Read the actual acquisition and
processing references before selecting any defaults.

## Reproduction And Next Decision

Script: `scripts/clock_network_coverage.py`.
Outputs: `data/derived/clock-network-coverage-v1/checks.json` and `headers.json`.
Receipt includes script/archive hashes, per-channel file/row/flag counts,
MJD ranges, duplicate checks and grid residuals. It refuses to overwrite output.
The prior acquisition turn was progress; this turn establishes actual nominal
overlap and specific timing/flag limitations. No jobs remain running.

Next bounded task: inspect paper acquisition/processing references and locate
the named processing script or its documented equivalent, read-only. Resolve
whether outputs were interpolated, averaged, drift-corrected or filtered, what
their timestamp scale/lag means, and how flags were assigned. No amplitude scan
until a response can be defended. A timing grid alone is not the measurement
kernel. Do not download another campaign to evade these unresolved questions.
