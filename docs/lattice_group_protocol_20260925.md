# Frozen Separation Summary Check

Use exactly three rows of Data Fig3d. Parse CSV with the standard CSV parser;
accept only Around[number,positive_number] with finite decimal/scientific
numbers. No expression evaluation. The first column is wavepacket separation,
not source-mass distance; do not use it as a Yukawa radial coordinate.

Compute the descriptive inverse-variance combination of the three summaries,
using the existing summary function. Do not multiply their errors by a new
reduced-chi factor: their uncertainty construction may already include scaling.
Compare with all-block mean/error and the reported33.3. Group covariance and
memberships are unavailable, so this is NOT a new independent measurement,
a significance calculation for differences, or a proof of exact aggregation.
No alternative weighting choices or row exclusions. Retain every mismatch.
