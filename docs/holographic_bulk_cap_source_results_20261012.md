# Actual cap-source moments and constraint data

Previous turn PROGRESS: cap-profile wall stress and nonradial constraint
identities. This turn integrates over the actual compact source and both
reflected caps, at three finite heat cutoffs. Full objective stays ACTIVE.

## Calculation and evidence

The profile separates into h_ell(x-bx)*q_by(y), with the fixed smooth cap
filter in q. The transverse continuum momentum integral is analytic:

```
a=|ky|, t=ell^2*a^2/2
S(a)=a^2*[kve(0,t)+kve(1,t)]/(4*pi)
Y(a)=a^2*kve(0,t)/(2*pi)
S(0)=1/(2*pi*ell^2), Y(0)=0
A1=integral |qhat|^2*S dky/(2*pi)
Cyy=integral |qhat|^2*Y dky/(2*pi), Cxx=A1-Cyy.
```

Substitution kx=a*sinh(u), then v=2u, reduces the Gaussian transverse
integrals to modified Bessel K integrals. Unit tests independently use
adaptive integration. The y transform retains its finite periodic domain;
this is a continuum-x, periodic-y approximation, not an exact plane result.
Source-centered coordinates contribute only a phase to qhat; the fixed
filter is evaluated as chi(u-distance). Reflection preserves diagonal
moments. All original weights are retained: X_J=2*sum w_j*X(-|eta_j|).

[Original protocol](holographic_bulk_cap_source_protocol_20261012.md),
[script](../scripts/holographic_bulk_cap_source.py),
[report](../data/derived/holographic-bulk-cap-source-v1/report.json):
six of seven gates pass, full fresh replay matches and exits1. Independent
PCHIP interpolation of A1,Cxx,Cyy violated their exact dependent sum,
giving trace residual2.43340e-11 at ell=.16, above1e-12. Preserved unchanged.

[Follow-up protocol](holographic_bulk_cap_source_consistent_protocol_20261012.md),
[script](../scripts/holographic_bulk_cap_source_consistent.py),
[report](../data/derived/holographic-bulk-cap-source-consistent-v1/report.json):
interpolate only independent A0,Cxx,Cyy and define A1=Cxx+Cyy. Eight gates
and full fresh replay pass, terminal exit0. This preserves an exact
spectral definition; it is not a fit or independent gravitational evidence.
The trace gate is explicitly algebraic by construction.

All19 immediate provenance entries match. Report SHA256 values:

```
original: ba62212eae2334c29b04a4694aa688ceb58c1e3a715a839e63df062b0c8079af
followup: 22b0a5ba0480badb7b665835bc4f8df10fdcf49b0b468f7bb7bff841cbe85a67
```

Eighteen cap-pattern tests and eleven heat-pattern tests pass. These
include older cap-exhaustion tests; not all29 are newly added. Five tests
are new: three transverse/reflection/nesting checks and two interpolation
regression/domain checks. Full suite not rerun; historical failures retained.

The follow-up test file was added after the production dependency list;
its version is not frozen by that report. Supplemental reviewed test hash:
`tests/test_holographic_bulk_cap_source_consistent.py`
SHA256 `20ad42a1025370f8511f6a7b6a924cc314f672fa2675355bf3f8063df39bf0bf`.

## Numerical result

Wall zeta=.04, actual total source mass .06356570838080076. Units and
positive-action-source derivative convention match the wall argument.

| ell | Integrated Tzz | Mxx | Myy |
| --- | --- | --- | --- |
| .16 | -17.0801639044 | .341540108266 | .341666447908 |
| .08 | -48.8879254942 | .977749921479 | .977767098288 |
| .04 | -39.9518951958 | .799037806520 | .799038001311 |

Necessary zero-mode metric data at G=1, phat(0)=16*pi*(trace(M)*I-M):
diagonal(17.1740288436,17.1676783205),
diagonal(49.1479349264,49.1470715258),
diagonal(40.1640306377,40.1640208465), respectively.
These are integrated constraint data, not a position-dependent metric.

Largest observed componentwise errors across all three ell:

- Source quadrature:2.66610e-10.
- Source-position table refinement:6.28992e-9.
- Momentum-domain refinement:2.36924e-6.
- Profile-spacing refinement:4.44090e-16 (roundoff, not exact integration).
- Direct-versus-interpolated samples:3.55289e-6 at25 distance quantiles
  for each ell. Sampled agreement, not a uniform bound.
- New single profile versus saved side8 2D FFT:1.30152e-4.
- Algebraic trace compatibility:1.11023e-16.

A post-production check applies the same spectral formulas separately to
each saved refinement vector, comparing [N,Mxx,Myy] componentwise. Largest
derived differences: source1.71151e-10, table3.86711e-9, domain6.75266e-7,
spacing1.55432e-15. Thus component convergence does survive these specific
subtractions; no uniform cutoff-removal or entropy error bound follows.

The actual-source anisotropy (Cyy-Cxx)/A1 is approximately6.49357e-4,
1.10389e-5,1.56482e-8 as ell decreases. The last is below the current
domain-refinement scale and is not a resolved physical anisotropy claim.
The integrated moments need not vary monotonically with ell, and their
finite values are not evidence of a renormalized ell->0 limit.

## Review and limitations

Erdos (01a13078-aec1-7870-86fd-dffd2e9cbec1) independently checked the
Bessel reduction, normalization, reflection and source weights, then
reviewed both implementations read-only. No blocking production issue.
Reviewer confirmed the PCHIP failure mechanism and corrected dependent
sum, but did not run numerical tests or replays.

Known helper limitation: original `profile_table` assumes EVEN n when
setting its final real-FFT multiplicity to one. All frozen production grids
are even. Do not use it for odd grids without a separately versioned fix;
the frozen script is retained unchanged. The reviewer also identified the
test-provenance omission addressed by the supplemental hash above.

The saved 2D comparison is doubly periodic, unlike this cylindrical
approximation. Box refinement and spectral consistency are not independent
proofs of infinite-plane accuracy. Strong leading ket-tangent convergence
does not imply convergence of these unbounded stress moments or entropy.
All batch jobs exited; reviewer closed. Internal review is not external
specialist validation or a novelty claim.

## Next physical gate

Move to the complete cap-source quantum boundary variation. Do not repeat
finished moment grids as a substitute for that work. The needed quantity
is not only the canonical stress but the variation of the actual prepared
source and subtraction under the same geometry change:

1. Fix the held scalar profiles J, chi, heat length, slice, normal momentum
   and reference contraction. Distinguish a fixed-background normal-order
   reference from a geometry-following subtraction; the latter previously
   canceled the intended force and is not innocuous normalization.
2. Derive both heat-leg derivatives, measure and normal-momentum/contact
   terms, with explicit filter/slice transport for tangential, normal and
   replica changes. A fixed scalar filter still has a diffeomorphism source
   force; a proper-distance filter has additional metric variation.
3. Compare the resulting conjugate boundary response with the nonradial
   Einstein constraint solution and physical regularity conditions. Do not
   impose zero total boundary momentum as an extra Dirichlet condition.
4. Only with that state/response identification attempt the actual selected
   modular graviton contribution and its vertical QES surface term. Keep
   matter, state, local counterterm and gravitational entropy accounting
   separate until the complete same-order sum and unfitted replica check.

No full physical metric, modular contribution, entropy coefficient,
interacting state map or new-physics result has been completed this turn.
