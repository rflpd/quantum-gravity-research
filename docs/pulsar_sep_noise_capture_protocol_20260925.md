# Frozen exact noise-phase capture protocol

Freeze before running: five cases, zero then quadrupole7 relative shifts
-1,+1,-0.5,+0.5. Reuse the current Boost 1.55 core, staged inputs and fixed
pulse driver. Only instrument Fittriple-compute.cpp in a separate directory.
Preserve exact hexadecimal native values: pre-noise toes and BATs; post-noise
toes; spin coefficients, reference, Doppler factor, period, phase offset;
actual weights/errors and fixed pulse counts. Record eight noise parameters.

Require every instrumented residual file byte-identical to its corresponding
frozen nuisance-batch output. Require pre-noise toes and BATs identical among
all five cases. No step changes or model fitting. One worker, native threads
one; compile/link 60 seconds each, evaluation180 seconds each; five cases
maximum, 128MiB output cap and 100GiB free disk reserve. Preserve failures.

Follow-on replay: stable trigonometric delay differences and polynomial
spin-phase differences at 60 and 90 decimal digits. Retain exact phase-zero
and actual centering. Compare vectors, not only norms. This capture alone
does not qualify a derivative, certify error, or establish any constraint.
