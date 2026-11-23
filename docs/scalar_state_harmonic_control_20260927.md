# Analytic Harmonic Crosscheck And Observable Decision

## Result

The independent angular reduction reproduces all 32 saved settings,
including each ell1/2/3 partner separately. Maximum component difference
is 7.445e-24 and total difference 8.272e-24, below the pre-run 1e-20
absolute threshold. Three focused tests pass. These tiny differences are
algebraic agreement on shared numerical inputs, not physical precision.

This closes refinement of the current pointwise restricted-state result.
It remains known scalar QFT, not an independently established discovery,
full Unruh response or gravitational observable.

## Reduction

For occupied angular sector l, write deltaS_l=s_l(t)*A_l(Omega,Omega'),
where A_l is the harmonic addition kernel and

```
s_l(t) = 2*Re integral_band dw delta_n(w)*R_lw(r)*conj(R_lw(r'))*exp(-i*w*t).
```

Its first and second derivatives insert -i*w and -w^2 respectively.
Let g_k be the radial retarded propagator for partner k. Angular integration
of each of A_l*D_k, D_l*A_k and B_l*B_k gives the same positive number

```
H_lk = sum_(m,n) |C_(lm,kn)|^2.
H_12 = H_21 = 3/(4*pi)
H_23 = 3/pi
```

All other entries needed for occupied l=1,2 and partner k=1,2,3 vanish.
The projected imaginary stress-commutator difference is therefore

```
Im deltaC = sum_lk H_lk/(r*r') * [s_l''*g_k + s_l*g_k'' - 2*s_l'*g_k'].
```

No double-sphere pointwise multiplication occurs in this implementation.
The explicit frequency and radial factors remain the ones checked earlier.
Tests verify H12, exchange symmetry and excluded angular partners.
No radial/causal grid was recomputed.

## Physical Observable Decision

Stop optimizing an arbitrary point value or occupation band for size.
The next object is a source-to-readout susceptibility for the projected
matter stress, with specified finite windows. This can be interpreted as
a response to an externally prescribed source H_int=-integral dx J(t,x)Q(t,x),
where x is tortoise radius and Q is the angular T_tA projection. It is
NOT yet a metric-source coupling or detector model.

Freeze the same mM=.4 and ell1/2 occupation change in omegaM=.12-.32.
Use normalized real compact bump windows

```
b_sigma(z) = N_sigma * exp[-1/(1-(z/sigma)^2)]  for |z|<sigma,
             0 otherwise; integral dz b_sigma(z)=1.
```

Source: t'=0, x'=rstar(4), temporal half-width .1, radial half-width .02.
Readout: t=3, x=rstar(3), same half-widths. Integrate with dt*dt'*dx*dx'
and the product of four normalized windows. Retain the covariant T_tA
definition and source convention explicitly; this is not an invariant
four-volume metric convolution.

Every pair satisfies t-t'>=2.8, while |x-x'|<=2.426295. Thus the radial
characteristic boundary is outside the integration support by more than
.3737. The selected finite angular projection admits the interior radial
kernel there. This does not license ignoring contacts for arbitrary
spacetime supports or for an unprojected local stress tensor.

## Avoid Differentiating A Noisy Table

For fixed source endpoint let a(t) be the compact readout time window.
Two integrations by parts, with zero boundary terms, give

```
integral dt a*(s''*g+s*g''-2*s'*g')
  = integral dt (a''*s+4*a'*s'+4*a*s'')*g.
```

This moves the time derivatives onto the known smooth window and the
frequency-integrated state change, so the alternative route needs only g.
It is an implementation option, not a new physical identity. Window
derivatives can produce large cancellations; test both sides numerically
on analytic constant-potential fixtures before a multi-dimensional solve.

## Next Bounded Batch

Normalize the bump windows and verify their endpoint behavior, derivative
formulas and the support margin. Test the integration-by-parts identity
against the directly differentiated Bessel kernel over the declared time
windows, with at least two quadrature orders. Freeze the full smearing
measure and tolerances before running any new black-hole grid. Only after
those controls pass should the radial/state coverage be extended to the
finite spatial windows. Retain cancellations and failed controls.

Novelty and observational relevance remain unestablished. A useful result
here would be a reproducible response for a clearly specified source/state,
not a theory of everything or evidence that GR fails.

## Reproduction

```
OPENBLAS_NUM_THREADS=1 python3 scripts/scalar_state_harmonic_control.py
python3 -m unittest discover -s tests -p test_scalar_state_harmonic_control.py -v
```

Report: `data/derived/scalar-state-harmonic-v1/report.json`.
Comparison input SHA256:
`0bdec7eff7064b558f4dd538a563cd6148c80f283f1ac54e588bcb937aae128d`.
Derivative input SHA256:
`77c246a2c6cb5906fa0b4e8afc1f400fb1bbc12df0a59204338e30b7502b4d38`.
Input guards, code hash, each contribution and comparison error are retained.
No full-suite claim, download, observation or gravitational QNM calculation.
