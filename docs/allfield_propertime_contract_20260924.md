# Bounded proper-time integration contract

Integrate selected raw Q:H and Z:R responses with exp(-t)/t^3, retaining the
subtracted curvature convention. Use the established fixture fields at scales
1e-6 and1; Q uses the closed potential third jet and Z the algebraic curvature
fixture. No physical loop prefactor, spacetime measure or units are inferred.
This is not integration of all tensor components or the complete current.

Before execution:50-digit arithmetic, Gauss-Legendre orders16 and24 on panels
[0,.01,.1,1,5,20,60]. Independently evaluate60..90 at order24. Six tasks,
six process workers, one native thread per worker. No downloads/installations,
100GiB free-space reserve, <1MiB derived output. Stop and preserve failures;
no automatic tolerance relaxation or repeated parameter searches.

Require relative16/24 difference<1e-7 for each selected response, dividing
by max(|fine|,1e-40); tail fraction<1e-18 under the same denominator. Require
imaginary part<1e-35 relative with the same denominator. On the weak-field
Q contraction require the integral agree with F:H_trace/36 within1e-8
relative. Tail interval is an empirical diagnostic, NOT an infinite-tail
bound or an EFT remainder bound. Fields are fixed while proper time varies.

Store panel contributions, checks, timing, source hashes and this contract's
hash in a new JSON artifact; refuse overwrite. Retain failures as evidence.
First-gradient P has an additional u integral and is explicitly deferred,
not silently omitted from a supposedly complete current. Integration of all
coefficients and their field/covariant derivatives remains unfinished.
