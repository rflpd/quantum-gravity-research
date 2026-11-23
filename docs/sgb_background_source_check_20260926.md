# Scalar Background Source Implementation

Previous goal turn: progress (high-spin solver feasibility/source inventory).
This batch closes the specific publisher lead and implements a prerequisite
directly from open equations. No new physics or QNM prediction.

## Publisher Lead

Crossref title lookup resolves the article to DOI10.1103/txxb-z8bx, not the
guessed legacy-format DOI10.1103/PhysRevD.113.024030. The verified publisher page
https://journals.aps.org/prd/abstract/10.1103/txxb-z8bx identifies PRD113,024030,
15January2026 and labels Supplemental Material subscription-required.
No notebook acquired, access control bypassed, purchase or author email sent.
This is not proof that an author copy is unavailable. Do not repeat the same
generic search; acquisition needs a new specific public lead or authorized access.

## Implemented Equations

The archived open2510.05208v2 Eqs20,27--29 define a scalar source without needing
the unavailable fitted-coefficient notebook. In M=1 units, let x=cos(theta),
Sigma=r^2+a^2*x^2 and Delta=r^2-2*r+a^2. The radial equation is

    d_r(Delta d_r theta_l) - l(l+1) theta_l = s_l(r),
    s_l = -(2*l+1)/2 integral[-1,1] Sigma Q_sGB P_l(x) dx.

`scripts/sgb_background_source_check.py` implements Q_sGB from Eq20 and
Gauss-Legendre integration of Eq28, separately from the hypergeometric Eq29.
These are source coefficients of a stationary scalar field on Kerr, NOT
test-scalar quasinormal frequencies or gravitational perturbation coefficients.
Parity forces odd-l sources to vanish. No finite-coupling normalization is
inferred from these M=1 source values.

## Executed Checks

504cases: spins0,.5,.85,.9423976337094839,.97,.99; radii r_plus times1,1.1,2,5;
ell0through20. Compared128and256point quadrature with the closed expression.
Max absolute quadrature-versus-expression difference4.80414e-12;
max128versus256difference7.69277e-13. Every case passes
abs difference <1e-10+1e-7*abs(closed expression). Absolute tolerance matters
for parity-forbidden/tiny coefficients; this is not uniform relative accuracy.
The horizon source is regular for the spins tested. This does not by itself
prove regularity or convergence of the yet-unsolved scalar field.

Source hash and all results stored in
`data/derived/sgb-background-source-check-v1/report.json`.

    .venv/bin/python scripts/sgb_background_source_check.py --verify

## Next Concrete Computation

Use the checked source in a radial boundary-value solve with horizon regularity
and decay at infinity. Verify the a=0 analytic solution, then independently
refine radial resolution, outer boundary treatment and angular truncation at
the high spins of interest. This is a necessary background prerequisite, not
a substitute for the still-missing metric backreaction and gravitational
perturbation operator. No observational inference resumes on this basis alone.
No more source-identity variants needed unless that solve exposes a discrepancy.
Broad goal incomplete; prior heavy-field falsifications remain closed.
