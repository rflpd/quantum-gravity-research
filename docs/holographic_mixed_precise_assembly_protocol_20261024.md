# Precision correction for the convolution's final assembly

2026-10-24. After the original pilot and separately frozen residue audit.
The latter measured a6.6124e-8shared binary64 residue/prefactor discrepancy
in synthetic-lu-phase, while all original normalized pilot gates passed.
Preserve both records. This is a numerical component error, not new physics.

Add a separate adapter without editing the frozen convolution code.
Reuse its phase-balanced arrays and FFT convolution, retaining the final
compensated complex sum BEFORE its external power and step measure.
Evaluate those external factors, the three exact explicit residues,
crossing prefactors and final addition with mpmath at50and80digits.
Keep inputs as the exact supplied binary64 log components; transform
them at high precision for assembly. The FFT sequences still receive
rounded binary64 channel logs, so their coordinate, phase and Gamma
errors remain unbounded. This correction does not fix or certify those.

Repeat the10saved small finite-grid cases against their independently
stored80digit direct sums, requiring normalized discrepancy<5e-12.
Evaluate the8large saved log pairs with this adapter at50and80digits;
require normalized assembly change<1e-40. Compare each explicit pole
contribution against the independently stored90digit residue audit;
require absolute discrepancy<1e-30 and retain decimal complex outputs.
Record the old/new complete channel differences without interpreting
them as complete errors. No scalar/Gamma/FFT quadrature tolerances change.

Use at most32workers with single-thread scientific libraries. Save a
new data/derived/holographic-mixed-precise-assembly-v1 directory, with
exclusive writes and input hashes. No large square allocation or source
integration. A passing correction removes the measured shared assembly
problem on these cases; a uniform absolute1e-8floating-error theorem,
bounded source quadrature and the full bulk reconstruction remain open.
