# Local Quartic Master-Equation Transformation

## Scope And Source

This implements a missing solver component, not a spectrum or discovery.
Input: Cardoso et al. [1808.08962v3](https://arxiv.org/abs/1808.08962v3),
metric Eqs. (5)-(6), Appendix A master equations (A1)-(A5).
The retained source and extraction hashes are checked by
`quartic_sign_audit.load_matching`. Online Appendix A was also inspected.
No new PDF was acquired.

The source's dimensionless coupling is called `b1` here, distinct from the
canonical dimensionful coefficient: `epsilon1=-M^6*b1`. This is the local
quartic EFT sector only, not the complete massive-scalar action. The
previously established cubic contribution remains required.

## Derived Transformation

For `Psi_xx + [omega^2*w(x)-U(x)]*Psi=0`, with positive w, set
`dy/dx=sqrt(w)` and `Psi=w^(-1/4)*phi`. Exact chain-rule substitution gives

```
phi_yy + [omega^2-Ueff]*phi = 0
Ueff = U/w + w_xx/(4*w^2) - 5*w_x^2/(16*w^3).
```

The first-derivative and zeroth-derivative residuals vanish symbolically.
Dropping the amplitude rescaling leaves a nonzero first derivative.

For the retained axial source, let `f=1-2M/r`,
`dr/dx=f+b1*s1`, `s1=(delta_ft+delta_fr)/2`, and
`w=1+b1*w1`, `w1=16128*f*M^8/r^8`. To first order at fixed r:

```
U0 = f*V_GR
delta_Ueff = s1*V_GR + f*V1(omega=0) - w1*U0
             + f*d_r(f*d_r(w1))/4
dr/dy = f + b1*(s1-f*w1/2).
```

Thus both the potential and coordinate change. The nine rational exterior
controls retain four potential contributions separately. At M=1, ell=2,
r=3, the total derivative with respect to b1 is `-15872/177147`;
discarding the frequency weight misses `-3584/59049`. These are potential
coefficients, not frequency shifts or invariant observables.

The fixed-r expansion is nonuniform near the displaced horizon. Its
vanishing w1 at the GR horizon does not validate boundary conditions at the
perturbed horizon. A horizon-adapted formulation and global boundary solve
are still required. Neither stability for the scalar-matched sign nor full
heavy-field matching follows from this calculation.

## Reproduction

```
python3 scripts/quartic_liouville_control.py
python3 -m unittest discover -s tests -p 'test_quartic_liouville_control.py' -v
```

Four tests pass with system Python and SymPy 1.12. Initial runs with `.venv`
failed at import because that environment lacks SymPy; no science was
produced by those failed runs and no package was installed. The successful
report records interpreter/library versions and code/source hashes at
`data/derived/quartic-liouville-control-v1/report.json`.
The full repository test suite was not rerun.

Next: implement horizon-adapted boundary expansions for this local sector
before solving its modes, retaining its status as a quartic-only benchmark.
The complete heavy-field prediction still requires the cubic sector and
consistent operator matching. No observational inference was made.
