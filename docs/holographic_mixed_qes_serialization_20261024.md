# Preserved QES report failure and isolated serializer correction

2026-10-24. The original QES pilot reached final report writing after
saving all35 numerical NPZ artifacts, then exited1 because numpy.bool_
is not supported by the default JSON encoder. The matched-Robin gate's
comparison produces that scalar type. The original script, prospective
protocol, saved arrays and failure.txt are retained in place. It has no
successful original report; neither a completed gate verdict nor total
wall-time metadata was persisted there.

The separate holographic_mixed_qes_runner.py wraps only JSON serialization,
converting a NumPy scalar to its Python item. All scientific functions,
grids, tolerances, source weights, endpoints and protocols are unchanged.
The original implementation remains frozen. The wrapper adds itself and
this correction note to the input-hash ledger and runs in a NEW v2
directory. An identical second run is justified by this concrete output
failure, not to obtain more digits or relax a gate.

After the corrected run, compare every named array in all35 retained
original NPZ artifacts with its counterpart bit for bit. Replay the
corrected report separately using the original scalar-replay routine
through the same wrapper. Do not overwrite original failure evidence or
pretend a serialization fix addresses a physical assumption.
