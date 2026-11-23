# Coupled Full-Plane Pilot

The preceding turn removed the spatial wall at finite T. This turn
implements continuous q and q' with full off-diagonal source/probe
coupling. No y Dirichlet wall is imposed. Momentum cutoffs remain.

Base response: 3.5433924167046294e-5.
At Q64 with higher q order: 3.543512969136905e-5.
The old finite-T8 response differs by0.975749% relative to the base.
No controlled full-plane coefficient is yet accepted: the q-tail bound
must be made quantitatively useful before that claim.

| Numerical change | Relative response change |
| --- | ---: |
| q half-order128 to160 | 8.48738e-8 |
| Q48 to64 and half-order128 to192 | 3.40218e-5 |
| k order96 to128 | 1.58414e-7 |
| radial order192 to256 | 3.44358e-12 |
| source order64 to80 | 7.00662e-13 |
| projection768 to1024 | 1.82432e-12 |

All six empirical gates pass at0.001. The Q comparison changes both
cutoff and quadrature, so it is not an isolated measured tail.

## Verification

Production and full replay exit0; all23 provenance entries match.
Nineteen focused DN tests pass. The new complex-field test independently
checks the coupled kernel against real-space z,y quadrature, including
the q*q' gradient sign. Source reflection/positivity and momentum measure
tests pass. Supplement tests verify the regular origin and Gaussian-tail
identity. No full-suite claim.

Independent Peirce review found no implementation error in the measures,
q*q' sign, reflection, or source weights and confirmed the source-window
proof and bounded-form q-tail route. All jobs terminal; reviewer closed.
The persisted covariance test would not catch an overall multiplicative
normalization error; review additionally compared explicit reflected
sources. The fixed eta-transform quadrature192 lacks a production
refinement gate, and the small-q field test alone does not certify it
over the full momentum range. Add that check before accepting a value.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_join_dn_plane.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_join_dn*.py'
```

Report: data/derived/holographic-bulk-cap-join-dn-plane-v1/report.json
SHA256: a2417bff9bf0489c9937d682d3416a4141db56228e345145d7956449af325518

## Source Window and Origin

The true ket center satisfies |by|<=B=coth(.25)=4.082988165073597.
Let N^2=1/(2*sqrt(pi)*ell) be the full one-dimensional Gaussian norm
squared. Omission of y<-8 has L2 error at most

    delta <= N sqrt[erfc((8-B)/ell)/2].

The full radial weighted form has uniform bilinear bound Cstar from
the Fourier argument. Thus the error for one source is at most
2*Cstar*N*delta. Integrate x momentum (sqrt(pi)/ell) and use both-cap
mass<261 to obtain the absolute response bound

    261*Cstar/ell^2 * sqrt[erfc((8-B)/ell)/2]
      = 6.161159137746276e-128.

The same bound holds after exact orthogonal q cutoff because projection
is contractive. It is not a numerical quadrature error bound. The sharply
truncated datum has a tiny jump at-8 and must NOT be assumed H1. Apply
derivative-based momentum-tail estimates to the original smooth datum
and control the window difference separately with the bound above.

At k=q=q'=0 the kernel equals

    -sqrt(pi)/8 * integral eta(y)dy.

There is no inverse-energy pole at the origin. Square-root cusps still
warrant independent near-origin quadrature checks; finite kernel value
does not prove a global numerical error estimate.

## Next Required Control

For smooth capped h and orthogonal momentum projection P_Q, the bounded
form gives |a(h,h)-a(P_Q h,P_Q h)|<=2*Cstar*||h||*||(1-P_Q)h||.
Plancherel bounds the final norm by ||h^(r)||/Q^r. Derive or rigorously
bound the cap-filter derivative norms, including their source integral,
and test a useful Q. Do not replace the capped spectrum by a Gaussian.

The reviewer supplied the concrete sufficient derivative estimate

    ||h_b^(r)||_2 <= sum_{j=0}^r binom(r,j) ||chi_minus^(j)||_infinity
                    * sqrt[Gamma(r-j+1/2)/(2*pi*ell^(2(r-j)+1))].

The transition derivatives carry factors(2/GAP)^j. Their suprema must
be certified, not inferred from samples. Uniform suprema may be too
loose to certify the current Q, in which case use a justified sharper
source-weighted estimate or retain the obstruction rather than fit it.

The larger objective is unchanged: this covariance-response probe is
not full gravitational join data, entropy, state selection, a selected
modular surface term, QES or the missing matter contribution. Goal ACTIVE.
