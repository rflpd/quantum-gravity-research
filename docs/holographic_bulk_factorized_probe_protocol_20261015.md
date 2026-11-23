# Factorized evaluator probe, not production adoption

Use the frozen LocalBlasExterior jet/stress implementation unchanged, replacing
only its three dense matrix products with (C@A)@B for rank64 SVD factors of
P and Pz. Preserve original source arrays, source weights, radial36/Q36,
Fourier orders24/32, cutoff128 and transition64. Constructor parameters must
remain fixed. The experimental cache retains only one depth; P and Pz are
separately approximated, not assumed to define an interpolated derivative.

First compare eight selected completed physical checkpoint/order cases:
joint6, source48/64, both observers, first chunk of minimum-depth ring,
orders24/32. Check strict finite shapes and frozen tensor/square/contracted
terms with the existing rtol2e-12/atol2e-14 comparison. Save all outputs and
failures. Certify finite stored matrix residuals separately; those certificates
do not cover arithmetic of the factorized evaluator.

Run three serial timing triples at source64/order32/observer1. Rotate execution
order. Dense includes normal multiplier construction; factorized-cold includes
multiplier construction and SVD; factorized-warm reuses one cached depth.
Source constructors are outside timed regions. Record residual-certificate
cost separately; do not describe the timing triples as a fully certified
solver cost. Validate every timed field output against its saved checkpoint.

Hold shared guard/run locks, in that order, for the experiment, waiting for
the existing guarded production batch to finish. Do not restart production
or bypass locks. These timings do not establish32-worker throughput, exclude
all unrelated machine load, or justify changes to frozen production.

Bind numerical runtime identities to the accepted backend audit, preserve
before/after loaded-file inventories and all code/input/checkpoint hashes.
Production continues with its unchanged dense backend. Adoption still needs
rounded reassociation/jet/stress error control, Green-response error bounds,
broader physical controls and a reviewed, explicit migration strategy.
