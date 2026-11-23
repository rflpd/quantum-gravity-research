# Grouped matrix production contract

Freeze before production. Scientific design is unchanged from integrated
matrix v1:64 nodes,12/20 Laguerre orders, u20,60-digit derivatives,175 allowed
pairs,11,200 scalar entries. Original v1 data remain immutable. Import their
verified3,500-row closed checkpoint as a separately checksummed baseline.
Use the frozen vector evaluator qualified in vector-batch and vector-range
receipts. Pin both receipt hashes and all their source hashes.

The remaining7,700 entries are350 pair/angle groups of22 proper times.
Each group is saved as one atomic, exclusive JSON record with SHA256 and
exact planned coverage. Retain group latency as group latency. Never assign
that latency to every entry. Groups with id divisible by50 additionally
compare the last-time entry against a fresh frozen scalar evaluation:
relative1e-40 if reference magnitude>1e-50, otherwise absolute1e-50.
Preserve failed comparisons and stop new chunks. These are implementation
checks using the same kernel, not independent physical evidence.

Up to32 spawn workers, native threads1. Submit chunks of at most32 groups,
check positive finite time budget between chunks, finish in-flight work.
Default64 groups/600seconds per invocation. Per-directory exclusive flock.
No overwrite, no truncated-record repair. Publish files using fsynced
temporary content and an exclusive hard link, then fsync directory. A crash
may leave .pending files: retain and report them, never trust as committed.
Committed groups can resume even if a batch summary was not written.
Missing baseline can be reimported from the pinned original; a malformed
existing baseline/manifest/group must fail closed. Source mismatch fails.

Retain original complete-node probe checks and final full-matrix assembly,
coarse/fine Frobenius and maximum-entry thresholds1e-6, imaginary1e-30,
node and integrated probe relative thresholds1e-25. No final integral until
all11,200 entries exist. Save failure decisions as well as passes. Cap32MiB,
reserve100GiB. Store per-batch group-prefix digests and metadata; final
receipt pins manifest, baseline, group digests and all scientific checks.

Tests before scale-up: synthetic multi-invocation resume with prefix
preservation, malformed/duplicate/missing groups, nonfinite values, locks,
changed manifests and scalar negative controls. Then two actual invocations
demonstrate resume before a larger batch. Do not infer discovery or physical
operator validity from numerical success; remaining physics gates persist.
