# Independent Scalar-Loop Normalization Contract

Bounded development batch, 2026-09-18, under standing continuation approval.
Previous goal turn made progress by checking source inconsistencies and
geometry; no discovery or external blocker. This batch tests the physics
normalization needed before curved response work, not another mode scan.
The formulas and previous results are known in advance: not a blinded test.

## Scope

Independently derive the flat-space tensor stress response of one real free
scalar from Wick contractions and a Schwinger/Feynman-parameter bubble.
Check the cut via two-particle phase space with the identical-particle factor.
Compare with the already saved AMP spectral density and subtracted form
factor, without adjusting a coefficient to make agreement occur.

Use h_ab=delta g_ab, signature (-,+,+,+), matter coupling +h_ab T^ab/2,
positive-frequency fields exp(-i E t), and explicitly define the retarded
susceptibility and Fourier sign. A response named Pi in different papers is
not automatically the same signed object. Do not import a source sign without
mapping its variables and action. Keep any unresolved source mapping explicit.

## Fixed Checks

- Two traceless symmetric polarizations of norm squared 2; exact four-moment
  Gaussian contraction and Wick factor 2. Report projected and tensor-channel
  coefficients separately, including the normalization division.
- Conserved on-shell two-scalar stress vertices for three fixed momentum pairs
  and curvature-improvement couplings 0, 1/6, 1. The timelike spin-2 projector
  must remove the improvement contribution. This tests the spectral cut,
  not a complete off-shell curved Ward identity or all contact terms.
- Independent subtracted parameter integral compared to the saved closed
  response at q=k^2/m^2 in 0.01,1,10,-1,-3.9,-4,-4.1,-5,-8,-16 and
  q=1+0.5i,1-0.5i,-5+0.25i,-5-0.25i. Real cut lips checked at both frequency
  signs. Split quadrature at known thresholds and preserve failures.
- Exact first eight local coefficients of the bubble from beta-function
  integrals, compared with the earlier response series, not fitted.
- Positive-energy scalar-pair phase-space normalization at s/m^2=3,4,5,8,16,100;
  retain zero support and the massless-limit interpretation as a separate
  analytic limit, not a new numerical massless response solver.
- A damped-oscillator Kubo transform checks Fourier and retarded-cut signs.
  Derive the relation between metric and inverse-metric variations explicitly.
- Audit whole-line versus half-line imaginary-part extraction of the source
  plane-wave integral. A relative factor discrepancy does not justify changing
  its full curved kernel. Do not assign a physical decay rate to an on-shell
  massless graviton in flat vacuum or conflate affine and coordinate time.

## Limits

Reuse cached AMP gr-qc/0209075v1 and Stanley-Hollowood 1106.4675v2 PDFs with
hashes. No new acquired payload, packages, author code, observations, fits,
QNM solves, outreach, paid services, deletion or edits to frozen prior inputs.
Counted acquisitions remain 2,173,319,389 bytes. One CPU worker, 120 s numerical
arithmetic ceiling and 1,000,000-byte ledger ceiling; retain test and failure
logs. No need to occupy 32 CPUs for small exact algebra and quadrature.

Passing checks establish a local derivation of known flat physics, not an
independent research-group replication or new physics. Curved external modes,
contact terms, state, global boundaries, controlled omitted terms and matching
of curvature operators remain separate requirements. No mixed-tidal response
integral unless those requirements are independently supplied in later work.

## Output

Derivation report with source/convention map, reproducible implementation,
focused tests and a hashed run ledger. Update handoff/current state and make
a verified checkpoint. Keep the broad discovery goal active.
