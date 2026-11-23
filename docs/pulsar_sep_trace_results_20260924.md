# Read-only runtime trace

Previous turn: progress (fixed baseline evaluated and failure recorded).
This batch relinked the exact existing core objects with GNU link wrappers
around formBatsAll/updateBatsAll. No model source or parameter edits. Wrapper
records post-call observation names, sites, times, frequencies, errors, flags,
clock enable/deletion state and correction endpoints/values. Hashes, commands
and original object identities retained in pulsar-sep-trace-v1/checks.json.
Session32659terminal0. The output residual TSV is byte-identical to baseline;
the original failed acceptance result remains unchanged.

Audit:data/derived/pulsar-sep-trace-v1/audit.json. Both intercepted calls emit
12474rows. Every source name/site/time/frequency/error and declared flag
matches in order. Clock corrections enabled, none deleted. All routes end
UTC(OP)->UTC(GPS)->UTC->TAI->TT(BIPM2019), consistent with the staged five
links from ncyobs. This proves endpoint use for this reconstructed execution,
not original-author runtime identity or independently correct calibration.

Unexpected parser behavior:11360rows also carry -NewPAR4ft1200s as a flag,
taken from their hyphenated filename, with the following frequency token as
its value. readTimfile.C:250 onward scans line characters for flag markers.
Keep raw source unchanged. No resulting numerical effect has been proved;
trace a consumer or use a paired filename-only control before attributing the
reproduction discrepancy to this behavior. Published NPZ lacks full identities,
so external identity beyond its ordered numerical arrays remains unproven.

RN_PL source trace: Fittriple-compute.cpp:343 explicitly interprets quadrupole
slots as harmonic timing terms; Fittriple-init.cpp:574 only transfers physical
quadrupole coefficients when specialcase is empty. The generic warning in
Parameters.cpp:1828 is therefore not by itself evidence that RN_PL applies
an unintended physical quadrupole. Do not change integrator to silence it.

Saved relative BAT values are float64. Their maximum spacing is39.290171ns,
larger than the18.94ns maximum residual discrepancy. The earlier78.58ns
maximum BAT difference compares rounded coordinates, not high-precision
author timestamps. Do not use it as a clean estimate of calibration error.
Exploratory centered timestamp/residual difference correlation was0.1933;
subtracting or adding that rounded timestamp difference worsened the whitened
norm (1.3344/1.4001 versus0.2346). This is not a fitted correction or physical
conclusion, and no data/parameters were modified on its basis.

Next bounded controls: confirm absence/presence of consumers for extra flag;
filename-only paired control if needed, followed by numerical convergence
with unchanged physical parameters (integration tolerance/interpolation
resolution), retaining individual deltas. Compare deterministic repeat bytes
first. Baseline and trace already demonstrate repeatability with unchanged
model objects; numerical accuracy and published reproduction remain open.
No new gravity signal or discovery; no active jobs. Goal active.

Verification:34pulsar tests pass in11.009s (session11286terminal0), including
offline trace replay. These tests preserve and audit the failed reproduction;
they do not turn it into a passed scientific baseline.
