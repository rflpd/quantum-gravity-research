# Magnetic background check: necessary screens are not tidal validity

The frozen [contract](strong_field_background_contract_20260918.md) derives
a first-order metric correction using the full one-loop, constant-magnetic-
field Dirac action, integrated through its weak/strong transition. This is
a semiclassical background calculation, not a coupled tidal-mode solution.
See `scripts/strong_field_background.py` and its12 tests.

## Results

The dimensionless radial function F is1.333291011e-6,0.01104162378,
1.227442957 and5.025947787 at chi0.01,1,100,10000 respectively. Extending
only the weak-field term to chi10000 instead gives1,333,333.333. That
extrapolation is rejected. Independent proper-time quadratures agree to
1.615e-13 relative; adaptive/fixed radial integrations to1.678e-13; the
largest96/192 difference is2.145e-14. These are numerical checks, not full
physical error bounds. Weak-field density and Einstein coefficients pass.

Twelve fixed recipes use chi10000,m rplus1000,ell2. For g0.3,eta0.5 the
action correction is0.00525945 of Maxwell and the inferred horizon shift
is0.00763852 of the classical horizon gap. At eta0.99 the same ratio is
37.8107 despite small curvature. The fixed-M,Q horizon expansion is not
uniform near classical extremality; this does not rule out a separately
constructed quantum-corrected extremal solution. Noumi2601.20962v2 Eq.6
uses a fixed-horizon parametrization, not this fixed-M,Q expansion.

Only two recipes pass all seven declared necessary screens (g0.3/1 at
eta0.5). **They are NOT certified fully valid.** The g4pi recipe has loop
parameter g^2/(16pi^2)=1 and action correction9.2282; a controlled
small-loop prediction cannot be inferred from that example.

The ell2 inner beta matrix from2602.00349v2 Eq.6.9 has a consistent
extremal limit with Eq.6.11. This is only a source algebra check. The PDF's
Sec.6.4 leaves exterior weak-field matching as a further problem. No
far-zone Love constant, lifetime, signal-to-noise or observation is computed.

## Important next gate

The source's displayed perturbation equations use a restricted function of
S=F^2. A full Dirac action also depends on P=F dual(F). Although P=0 on a
pure magnetic background, a radial electric perturbation has delta P!=0.
Its quadratic action can therefore depend on L_PP(S,0), absent from a
background-only evaluation of L(S,0). This must be tested before importing
the source's matrices as full QED predictions. The saved background remains
valid within its stated approximation; its two screen passes are not a
substitute for this constitutive-response test. No author-error or novelty
claim is made from identifying this scope question.

## Verification and recovery

Primary `data/derived/strong-field-love-v1/background_20260918T203622725092Z.json`,
SHA256`1f3b30bdb5af3beeea0fc2afe2455b1d8b1606adbbb27029c0504530467a18c7`,
22,070 bytes,4 actual workers,0.928163s. Replay0.921825s matches exactly
excluding timestamp, runtime and worker timings.12 new tests pass1.202s;
347 main tests pass61.957s. Native/ringdown suites not rerun. No failures.
Code SHA256`8c96625a3303861e719cf3b7bcda898782b5ccec87fe592b24fc9f6b15892baf`.

Two pinned PDFs plus receipts added1,428,529 bytes. Source ledger
`data/derived/strong-field-love-v1/sources_20260918T202926420318Z.json`,
SHA256`6ddad019acbcdcafa3e9a843b2233e04856da7acefc2b3dad263286b1e14e1eb`.
Cumulative counted acquisition2,179,819,443 bytes. The earlier Bastianelli
source was reused. No packages, QNM solves, observations, fits, author-code
execution, paid work, outreach or deletion. Goal ACTIVE, no discovery.
