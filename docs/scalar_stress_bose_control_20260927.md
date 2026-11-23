# Bose Weights And Hermitian Stress Vertices

## Checked Result

The previous turn made progress by fixing KG normalization and the axial
angular vertex. This batch derives and checks the remaining two-mode Bose
algebra. Twenty-four finite-matrix fixtures cover four occupation choices,
three signed time separations and oscillator cutoffs 12/20. Maximum errors
against infinite-oscillator algebra are 4.132e-7 and 5.527e-12 respectively,
below pre-run thresholds 1e-5 and 1e-10. Hermiticity and combined endpoint/
time reversal pass. Five focused tests pass; no full-suite claim.

This is a mathematical control, not a computed black-hole stress response,
new physics or evidence of an observable quantum-gravity effect.

## Derivation

For two distinct modes i,j, define A=a_i*a_j and B=a_i^dagger*a_j.
In a diagonal independent Gaussian state with occupations ni,nj,

```
<[A,A^dagger]> = 1+ni+nj
<[B,B^dagger]> = ni-nj
```

All cross expectations between the pair and scattering sectors vanish.
Let sigma=wi+wj, delta=wi-wj. A Hermitian projected observable is

```
Q_x(t) = P_x*A*exp(-i*sigma*t) + conjugate term
       + S_x*B*exp(+i*delta*t) + conjugate term
```

The exact two-mode commutator is

```
< [Q_x(t),Q_y(0)] > =
  2i*(1+ni+nj)*Im[P_x*conj(P_y)*exp(-i*sigma*t)]
 +2i*(ni-nj)*Im[S_x*conj(S_y)*exp(+i*delta*t)]
```

For a source coupled as H_int=-J*Q, the Kubo susceptibility convention is
chi_xy(t)=i*theta(t)*<[Q_x(t),Q_y(0)]>. Metric-source normalization and
contact terms have NOT been inferred from this convention. Other choices
for the sign of H_int change the response convention, not the commutator.

The numerical fixtures use arbitrary complex P,S and arbitrary occupations;
they test oscillator algebra rather than assign a physical black-hole state.
Finite-dimensional ladder matrices do not obey canonical commutation at
their top state. The observed cutoff dependence is retained, not discarded.

## Conjugated Angular Vertex

Using the previous unit-sphere axial L=2,M=0 convention,

```
D_ij = integral dOmega X^A* conj(Y_i)*D_A Y_j
     = (-1)^mi * C_(li,-mi;lj,mj)
```

The scattering term needs mi=mj, unlike the pair term's mi=-mj.
For the time-angular stress component with R_i=N_i*u_i/r,

```
P_ij = -i*(wi-wj)*C_ij*R_i*R_j
S_ij = +i*(wi+wj)*D_ij*conj(R_i)*R_j
```

The second formula follows by adding the two ordered field products and
using integration by parts on the divergence-free axial vector. Its radial
counterpart is D_ij*(conj(R_i')*R_j-conj(R_i)*R_j'). Only distinct pairs
are covered here. Adjacent angular momenta guarantee distinct labels for
this chosen channel. Enumerate each pair once and add its Hermitian
conjugate; summing both unordered orientations again would double count.

## What The Controls Exclude

The vacuum pair commutator is nonzero, while scattering vanishes at equal
occupations. Replacing the entire response by its vacuum value fails a
retained fixture by 0.1557. At one location the equal-time self-commutator
vanishes. With arbitrary vertices at different locations, equal-time
vanishing is not expected from a truncated oscillator model. A finite
angular/frequency filter is nonlocal and cannot establish microcausality
of the full local stress tensor.

## Frozen Next Pilot

Define a band-filtered, two-angular-sector observable, not the full stress:
minimal massive scalar with mM=0.4; horizon-origin submass modes only;
omegaM in [0.12,0.32]; internal ell=1,2; external L=2,M=0;
radial endpoints r/M=3 and 4; time separation t/M=3.

Use KG-normalized radial modes from the tested ODE. Enumerate ell_i=1,
ell_j=2 once with mi=+/-1. The pair partner has mj=-mi; the scattering
partner has mj=mi. Integrate wi,wj independently over the fixed band.
Use n(omega)=1/(exp(8*pi*M*omega)-1) for the selected Unruh horizon
sector and retain the vacuum value as a comparison. This does not include
the full Unruh field or its infinity-origin modes.

Check quadrature refinement (8 then 12 nodes per frequency), two radial
boundary settings and endpoint/time reversal. Report the complex
commutator and convention-defined real susceptibility separately. Require
absolute plus relative convergence tolerances fixed before the run. Do not
call a finite band sufficient for a local observable, gravitational pole,
or detector prediction. The physical novelty/reach decision remains open.

## Reproduction

```
python3 scripts/scalar_stress_bose_control.py
python3 -m unittest discover -s tests -p test_scalar_stress_bose_control.py -v
```

Report: `data/derived/scalar-stress-bose-v1/report.json`. All matrix fixtures,
vertices, frequencies, tolerances and code hashes are retained. No source
downloads, package installations, observations or gravitational QNM solves.
