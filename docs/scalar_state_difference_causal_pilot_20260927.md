# Restricted State Change With Causal Partners

## Result

Combined the retained occupation change with the causal radial propagator,
including unoccupied partner frequencies and partner ell=3. All 32 settings
pass the pre-run convergence tolerance. Three focused tests pass.

At the finest settings the projected separated commutator difference is

```
delta<[T_tA(x),T_tA(y)]> = -3.848851665651e-9 i
chi_difference = +3.848851665651e-9   (H_int=-J*Q convention)
```

These are M=1 numbers for the stated restricted occupation change, not a
full Unruh-minus-Boulware response, gravitational frequency, detector signal
or discovery. No gravitational coupling has been applied.

| Causal partner ell | Imaginary commutator contribution |
| --- | --- |
| 1 | -1.192714390462e-10 |
| 2 | -3.280213365908e-9 |
| 3 | -4.493668606968e-10 |

The ell3 partner accounts for about 11.7 percent of this total. Its presence
is a known angular-coupling effect, not evidence of novel physics.

## What Changed

The occupation change remains confined to horizon-origin scalar modes,
mM=.4, internal ell1/2, omegaM=.12-.32, with occupation increment
1/expm1(8*pi*omega). Both endpoints remain r/M=3,4, t/M=3, external
axial L=2,M=0. This specifies a restricted change of state of the full
field, not a claim to represent the complete Unruh state.

Unlike the old calculation, the second Wick factor is not restricted to
the occupied frequency band. The causal propagator supplies it at all
frequencies within its time-domain numerical accuracy. The exact angular
selection rule limits contributing partner angular momenta to 1,2,3 for
THIS state change and projection. This is not a general angular truncation
rule for arbitrary states or components.

The earlier doubly filtered response difference was about 1.14e-12 in
chi units. It is a different observable and is not required to agree with
the present value. Their difference must not be reported as an enhancement
of GR, a quantum-gravity detection, or an effect of all Hawking modes.

## Reconstruction And Signs

Let A_l=sum_m Y_lm(Omega)*conj(Y_lm(Omega')). The scalar commutator
for positive time is E=-sum_l Gret_l*A_l/(r*r'). Define B_l=partial_phi A_l
and D_l=partial_phi partial_phi' A_l. The four entries used are

```
E_tt'       = +Gret_tt*A_l/(r*r')
E_phiphi'  = -Gret*D_l/(r*r')
E_tphi'    = +Gret_t*B_l/(r*r')
E_phit'    = +Gret_t*B_l/(r*r').
```

The radial propagator table has spatial endpoints reversed from the
occupation data; its previously checked reciprocity permits this exchange.
No radial derivatives are used here. deltaS entries are built directly
from the KG-normalized occupation samples. The exact linear Wick identity
is integrated over both endpoint spheres, retaining all m in each sector.

## Controls

Replacing the causal E by the old band-limited E reproduces the saved
state difference across eight closure settings within 1.293e-26 absolute.
This specifically checks Wick coefficients, derivative signs, sphere
weights and continuum measure against the earlier observable. It does not
independently certify the causal propagator's physical normalization.

The 32 causal settings span occupation quadrature 8/12, radial boundary
variants 0/1, causal grids 256/512, derivative steps .02/.01, and angular
polar quadrature 6/10 with 12 azimuthal points. Maximum change from the
finest value is 3.313e-14, below the fixed tolerance
1e-14+2e-4*abs(reference)=7.798e-13. All partner contributions are retained.
Convergence differences are not certified error bounds or statistical errors.

Tests cover zero occupation change, linearity and the angular monopole's
vanishing azimuthal derivatives. No full-suite claim. No new radial or
causal solve was needed; pinned reports supplied both sets of input data.

## Scope And Next Decision

This is the first calculation in this branch to include causal partners
beyond the populated band. It remains a controlled known-QFT diagnostic.
Contacts, retarded light-cone distributions, state transport under metric
variation and backreaction are not supplied by this number.

Before extending occupation support, audit the angular reduction and
normalization by a second route using analytic harmonic matrix elements
and the same scalar causal coefficients. This must reproduce the current
result without pointwise double-sphere multiplication. Then make a scope
decision about a physically specified, smoothly smeared state-response
observable; do not keep extending point grids or optimize the arbitrary
occupation window for a larger effect. An ultimate theory-discovery claim
requires much more than this successful calculation.

## Reproduction

```
OPENBLAS_NUM_THREADS=1 python3 scripts/scalar_state_difference_causal_pilot.py
OPENBLAS_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_scalar_state_difference_causal_pilot.py -v
```

Output: `data/derived/scalar-state-difference-causal-v1/report.json`.
Frozen radial input SHA256:
`caddee067c5cce05905b30b6a1a97c64fb303f2dfeb806a206dc17725be86ddd`.
Frozen causal derivative input SHA256:
`77c246a2c6cb5906fa0b4e8afc1f400fb1bbc12df0a59204338e30b7502b4d38`.
Reports include script hash, every setting, component contributions and
closure comparisons. No downloads, installations, observations or QNM solve.
