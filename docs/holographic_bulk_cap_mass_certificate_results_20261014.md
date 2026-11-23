# Certified Source Mass and Future-Cutoff Tail Feasibility

The preceding turn derived a stronger kernel envelope but retained a
very loose source-mass bound. This turn analytically integrates the
source angle and encloses the remaining integral with interval arithmetic.
It also combines kernel smoothing with the first source-derivative bound.

## Mass Enclosure

The actual source convention uses dphi/(2*pi), not dphi. For
r=exp(-s-.5), angular integration gives

    average_phi Omega^3 =8r^3(1+4r^2+r^4)/(1-r^2)^5.

One derivation differentiates the identity
average(a+b cos(phi))^-1=(a^2-b^2)^-1/2 twice in a and divides by2,
then substitutes a=1+r^2,b=2r and multiplies by8r^3.

The remaining integrand factors as A(s)B(s) defined in the protocol.
A decreases: r and exp(-s) decrease, and every positive factor in the
angular expression increases with r. B increases to s=1 and decreases
afterward, with zero endpoint limits. Cellwise lower and upper bounds
therefore enclose the true integral without assuming a quadrature error.

mpmath.iv at30 decimal digits encloses all exponentials/arithmetic.
Exported floating endpoints are moved outward with nextafter. The
8192-cell enclosure for BOTH caps is

    0.06346412897892909 <= M_both <= 0.06366747292040159.

The1024/4096/8192 enclosures are nested. Final relative width is0.003205
or less, passing the required0.01. This width is sufficient for the
tail prefactor; it is not a precision claim for the response itself.
The old upper bound261 is replaced by a verified upper bound more than
4000 times smaller. The independently sampled source sum is used only
in a regression test, never as an enclosure endpoint.

## Combined Tail Bound

The reduced kernel envelope H(k,Q) is valid when either datum has
|q|>Q. The original smooth capped Gaussian obeys

    ||high_Q h|| <= N*min(1,(16/GAP+1/(sqrt(2)*ell))/Q).

Multiply the reduced response envelope by this factor. At sufficiently
large Q the resulting estimate decays as Q^-4. The script evaluates
constants and bound expressions with interval arithmetic and exports
upper endpoints outward. Both caps are already included in M_both.

| Q | Absolute combined tail upper bound |
| --- | ---: |
| 48 | 0.003565932474793791 |
| 96 | 0.00032383027556318495 |
| 192 | 2.0239142918425508e-5 |
| 384 | 1.2649425370223202e-6 |
| 768 | 7.905884769859385e-8 |
| 1024 | 2.5014710721151294e-8 |
| 1536 | 4.941177030141785e-9 |
| 3072 | 3.0882354952416887e-10 |

Q1024 is the first TESTED cutoff meeting the fixed absolute tail budget
3e-8. It is not asserted to be the minimal possible cutoff. This is a
tail-only feasibility result: NO response at Q1024 has been computed.
It does not certify the existing Q48 response. That gate remains FAILED.
Quadrature, source-window, k/radial truncation and floating errors remain
separate. Do not apply smooth derivative bounds to the sharp y window.

## Reproduction

Three new mass/certificate tests and24 focused DN tests pass. These
support the implementation; the analytic enclosure proof supplies the
mass bound. No full-suite claim. Production intentionally exits1 on the
current-Q48 certificate failure. Report has six provenance entries.
Full replay matches all values/provenance, then intentionally exits1 on
that same current-cutoff failure. All owned jobs are terminal.

Independent Ptolemy review checked the analytic normalization, monotonic
enclosures, interval implementation, and combined prefactors. Independent
40-digit interval mass calculations and70-digit tail comparisons agree.
Two supplemental tests now check outward rational export and domination
of high-precision tail values, bringing the mass/certificate tests to5.
Reviewer closed. Scope limitation: cutoff powers are formed before
interval conversion, which is exact for the production integer cutoffs.
Do not use the frozen implementation as a certificate for arbitrary
floating cutoffs without converting those inputs to intervals first.

```
python3 scripts/holographic_bulk_cap_mass_certificate.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_mass_certificate.py
```

Report: data/derived/holographic-bulk-cap-mass-certificate-v1/report.json
SHA256: 6275dbebb81eb0a56b2ecb958db4c055fe58205aabbe496c03d19a5398758f5f

## Next Calculation

Design a stable banded or adaptive two-momentum integration reaching a
certifiable cutoff, or sharpen the source-weighted bound enough to make
a smaller cutoff certifiable. A dense uniform two-momentum grid may be
unnecessarily expensive; the cap transform and localized probe have
structure that must be preserved, not approximated away without bounds.
First verify high-frequency source transforms and within-band resolution.
Then combine independent error budgets before accepting a continuum
response. The full state/modular/QES/matter/entropy goal remains ACTIVE.
