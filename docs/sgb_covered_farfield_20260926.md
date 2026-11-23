# Far-Field Scaling and Infinity Defects

## Batch

Previous batch found that the largest original-training residuals persist under
HP evaluation and occur in the far field. This batch audits retained covered
radial22/26/30 fits at infinity and at x=.03,.01,.003,.001,.0003, for angles
u=.319,.9346353082573287,.997. No fitting or coefficient changes occur.

Scripts: `sgb_covered_radial_boundary.py` delegates the existing infinity audit;
`sgb_covered_farfield.py` reroutes the corrected exterior audit. Outputs are
`sgb-covered-radial-boundary-v1/` and `sgb-covered-farfield-v1/` under data/derived.

## Boundary Defects

High-precision sums of saved coefficients show nonzero leading boundary defects
despite the coefficient-row formulation. For degree30, sampled boundary-value
errors range from8.482e-16 to3.109e-12 across the seven conditions. Angular
second-derivative maxima include9.365e-8 for p*H1_x+H3 and7.596e-8 for
p*H4_x+H3. H1's own infinity-value second derivative reaches7.923e-11.
These are not outward-rounded interval bounds or physical residual estimates.
Small value defects do not imply accurate angular derivatives.

## Far-Field Scan

Corrected frame_r4-scaled residual maximum at u=.9346353082573287:

| x | Degree22 | Degree26 | Degree30 |
|---|---:|---:|---:|
| .03 | 2.150829e-8 | 2.493825e-8 | 1.099268e-7 |
| .01 | 1.302923e-7 | 1.131351e-7 | 3.981821e-7 |
| .003 | 3.702707e-6 | 9.287043e-6 | 5.529088e-5 |
| .001 | 3.667509e-5 | 1.014483e-4 | 6.325114e-4 |
| .0003 | 4.154270e-4 | 1.157144e-3 | 7.265423e-3 |

At the most distant points, scaling is approximately x^-2 (or r^2) in this
frame-scaled diagnostic. It is not a claim that the unscaled physical residual
grows with distance. A leading asymptotic angular defect can yield this sort
of scaled growth, but the scan alone does not establish that cause.

## Verification

Infinity coefficient/derivative90/110digit variants agree at reported precision;
the numerical replay and wrapper manifest verify. All three90digit far-field
scans and numerical replays pass, including inherited correction identities,
derivative and linearity checks. Far-field scans themselves have not yet been
repeated with a different evaluation precision. Fit replay failures remain.

## Next Causal Control

Construct an analytic diagnostic correction that removes only measured infinity
value and first-x-derivative defects, preserving the existing constant H3
Legendre mode. Let x_H=rp/r_H using the exact Kerr horizon root, and use profiles
f0=1-3*(x/x_H)^2+2*(x/x_H)^3 and f1=x*(1-x/x_H)^2. Their infinity data are
(value,dx)=(1,0) and(0,1), while both value and radial derivative vanish at the
true horizon. Verify these identities before using them.

Choose corrections to impose H1_inf=0, H3_inf=H4_inf=c, H2_inf=-c/2 and
H1_x=H3_x=H4_x=-c/rp; leave H2_x unconstrained. These reproduce the existing
seven leading conditions rather than introducing a new theory. Audit angular
derivatives and any impact on axis conditions. Compare far-field growth before
and after at higher precision; also check interior and horizon residuals because
enforcing boundary data does not solve the global equations. Do not refit or
replace original artifacts for this causal test. No metric qualification or
new physics established.
