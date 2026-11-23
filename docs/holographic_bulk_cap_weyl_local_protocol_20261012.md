# Separate local-subtraction numerical check

Use the exact unrestricted-heat short-distance coefficient
Fdiv=Jtotal/(8*sqrt(pi)*ell^3), not a fitted reference value. Evaluate
R=sqrt(2)*pi*(V-F-2*Fdiv) at ell=.16,.08,.04 from the actual source.
This is a cancellation-sensitive quantity; the previous component gates
do not suffice. Compare period64/grid32768 with period128/grid65536 at
the same513 profile positions and source128/256. Preserve the old report.

Freeze gates: [F,V] componentwise domain difference<1e-5; absolute
difference of R between those domains<2e-6. No gate requires R to vanish,
have a chosen sign, or fit a power law. Three cutoffs cannot prove the
analytic beyond-all-powers statement. Save separate report/provenance and
fresh replay. This uses the declared finite-part radial prescription, not
unsubtracted contact-inclusive boundary stress.
