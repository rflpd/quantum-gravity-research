# Distance-prior interpolation audit scope

Standing-goal continuation; previous turn was progress (coordinate diagnosis and
independent roundtrip). Reuse local event and prior source capsules. Retain only
Bilby v2.6.0 core/prior/interpolated.py, <=64KiB new source,100GiB free floor.
No installation, downloaded-code execution, model fit, new event or deletion.
Reconstruct the reviewed grid/gradient/linear interpolation algorithm with current
NumPy/SciPy/Astropy; explicitly distinguish reconstruction from production replay.
Compare continuous density at all11908samples and a deterministic boundary grid;
check positivity/support/normalization and grid refinement. No fit-based threshold
or discovery statistic. Keep original failed coordinate test unchanged.
Starting cumulative source bytes2,414,592,537. Goal remains active.
