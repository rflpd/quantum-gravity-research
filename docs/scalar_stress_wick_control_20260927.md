# Direct Wick Crosscheck Of The Filtered Response

## Result

The direct two-point-function contraction agrees with the previous
pair/scattering vertex sum in all eight comparisons. Maximum absolute
commutator difference is 9.710e-25, for responses of order 1.5e-11.
This is agreement between two algebraic implementations using the same
radial samples, not 25-digit physical precision or a discovery.

A one-frequency-per-angular-sector fixture agrees within 9.270e-30.
Two focused tests pass: modified input hashes are rejected, and a single
scalar angular sector gives a vanishing axial projection. No full-suite
claim is made.

## Different Calculation Route

Let f_k(x) be the retained KG-normalized mode including time and angular
dependence. With the existing frequency quadrature weights, form

```
W(x,y) = sum_k weight_k * [(1+n_k)*f_k(x)*conj(f_k(y))
                         +n_k*conj(f_k(x))*f_k(y)]
```

Time and azimuthal derivatives act on each mode, including its conjugate.
The connected Gaussian contraction for T_tphi is

```
<T_tphi(x) T_tphi(y)>_connected =
    W_(t,t')(x,y) * W_(phi,phi')(x,y)
  + W_(t,phi')(x,y) * W_(phi,t')(x,y).
```

Both endpoint spheres are integrated directly against the real axial
X^phi_20=sqrt(15/(8*pi))*cos(theta). This path does not call the analytic
angular coefficient, enforce adjacent-angular-momentum selection manually,
or insert pair/scattering occupation factors. It includes every azimuthal
mode for internal ell=1,2. Hermiticity gives the commutator as twice i
times the imaginary part of the integrated connected product.

The full-grid route compares to saved results without rerunning the old
vertex sum. Only the small discrete control calls the old implementation,
with all but one frequency node per angular sector zeroed.

## Controls

Both 8/12-node frequency grids and both occupation choices are checked at
6/10 polar nodes per endpoint with 12 azimuthal points. The pinned radial
data use the outer=120 boundary variant. Acceptance was set in code before
running: difference < 1e-22 + 1e-9*abs(reference), and for the smaller
discrete fixture < 1e-24 + 1e-9*abs(reference).

Dropping the second Wick term gives an error around 4.71e-10 to 4.72e-10,
over thirty times the retained net commutator. This retained negative
control demonstrates sensitivity to a missing contraction and the sizable
cancellation between terms. It is not an anomalous physical amplification.

Shared assumptions remain: scalar radial equation, KG normalization,
spherical harmonic convention, selected band and quantum occupations.
No independent radial solver or external reproduction was performed.

## Decision

Close the algebra/counting validation of this particular filtered T_tA
observable. Do not spend further runs refining the already matched number.
Its nonzero state difference follows within established quantum field
theory; neither it nor the near-horizon channel establishes novelty.

The next useful gate is the missing conservation structure: derive the
other separated stress components needed for the axial Ward identity,
including T_rA and the angular tensor projection. For a field filtered by
retaining exact KG modes, the full minimal stress still obeys its on-shell
conservation identity; projecting only T_tA cannot test that identity.
First establish an exact bilinear identity using two generic KG solutions
and angular harmonics, then test its numerical residual on the retained
radial data. Avoid a larger frequency or angular search until that test
exists. This does not remove coincident contact terms or supply a complete
renormalized gravitational susceptibility.

## Reproduction And Provenance

```
OPENBLAS_NUM_THREADS=1 python3 scripts/scalar_stress_wick_control.py
OPENBLAS_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_scalar_stress_wick_control.py -v
```

Frozen upstream input:
`data/derived/scalar-filtered-stress-v1/report.json`, SHA256
`caddee067c5cce05905b30b6a1a97c64fb303f2dfeb806a206dc17725be86ddd`.
Output: `data/derived/scalar-stress-wick-v1/report.json`.
Source code records its own hash; each numerical comparison and omitted-term
control is retained. No new radial solve, source download, installation,
observation, gravitational QNM or discovery claim.
