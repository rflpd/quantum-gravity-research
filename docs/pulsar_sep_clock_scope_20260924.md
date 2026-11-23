# Paired clock-chain coverage audit

Previous batch progressed by identifying a historical clock-tail issue.
Acquire pinned current IPTA clock files ncyobs2obspm,obspm2gps,gps2utc,
utc2tai,tai2tt_bipm2019 plus the historical Nancay/Paris pair.<=5MiB,
one serial connection,30s request timeout,100GiB free floor. Verify git blob
SHA1 and size from inspected repository trees, plus local SHA256. No install,
automatic clock replacement, author-code execution or fit.

Inspect headers, numerical ranges, duplicate epochs and sentinel rows.
Distinguish measured entries, declared cancellation/extrapolation policies,
and synthetic far-future endpoints. Assess the post58000 paired cancellation
before interpreting the old tail as a physical timing error. Do not infer
original-author runtime identity from current maintainers' files.

This batch does not implement Tempo2's leap/clock interpolation or certify
full barycentric conversion. Next runtime candidate must preserve paired
versions and the complete named chain rather than mix old/new corrections.
