# Heavy Curvature Matching And Vacuum Ringing

Date: 2026-09-18. The user's approval of the methods shortlist was followed
by a standing instruction to continue until stopped or a genuinely significant
finding is established. This bounded batch is complete; the research goal is
not. No new theory, observed signal or remarkable discovery is claimed.

## Result

We matched a previously omitted, known one-loop pure-curvature contribution
to published vacuum black-hole ringing responses. For the Schwarzschild
ell=2 fundamental and the declared heavy-mass/gravity-scale screens, its
largest positive normalized lifetime-shift envelope is **1.053066e-11**.
This is a conditional bound on this contribution, not on the complete theory.
The independent UV coefficient, massless loops and total remainder are unknown.

The constructive result is a reproducible bridge from a heat-kernel coefficient
to a definite complex mode shift, with a second published coefficient check,
an exact algebraic curvature-identity check and a thermal normalization check.
Do not restart a scan of this small single-species effect as a discovery hunt.

## Sources And Scope

[Goon, 1611.02705v2](https://arxiv.org/abs/1611.02705v2), Eqs. (1.2), (2.3),
(3.9)-(3.13), (3.22), (4.2), supplies the coefficient and conventions. The
[published erratum](https://doi.org/10.1007/JHEP03(2017)161) concerns the
curvature-squared beta functions, not the finite cubic coefficient used here.
The local PDF table was visually checked; no correction was guessed.

[Matyjasek, gr-qc/9912020v2](https://arxiv.org/abs/gr-qc/9912020v2), Eq. (23)
and Table I, provides a proper-time basis cross-check. Its full displayed
spinor coefficient matches Goon's Dirac field; a separately mentioned half-
spinor prescription must not be applied merely because a Dirac field is
electrically neutral. Its unused alpha6 denominator discrepancy is retained
as printed, not silently repaired. This is agreement of published calculations,
not a fresh independent loop calculation.

[Cano et al., 2409.04517v2](https://arxiv.org/abs/2409.04517v2), Eqs. (3),
(9), (47), supplies the vacuum operator and frequency conventions. We reuse
only two chi=0 rows of its previously pinned numerical tables. No fit,
high-spin extrapolation, new mode solver or author program was run.

## Matching

Let kappa4^2=8*pi*G, with Einstein term R/(2*kappa4^2). Define
`I3=R_ab^cd R_cd^ef R_ef^ab`. Goon's coefficient multiplies I3/m^2.
In units where hbar=c=1, M below is the geometrical black-hole mass, not
the mass in kilograms; r_s=2M. At Q=0 and chi=0, field redefinitions reduce
the on-shell vacuum gravitational-mode calculation to this parity-even
operator at six derivatives. Removing Ricci terms is not the same operation
as setting them to zero before varying an action.

| Loop field | c1 * pi^2 | Relative to one real scalar |
| --- | --- | --- |
| Real scalar | 1/483840 | 1 |
| Complex scalar | 1/241920 | 2 |
| Full Dirac | -1/120960 | -4 |

The proper-time cross-check gives
`c1*pi^2 = copies*(alpha9 + alpha10/2)/192`, with
`(alpha9,alpha10)=(17/7560,-1/270)` for a real scalar and
`(29/3780,-1/54)` for the full spinor table. Fraction arithmetic agrees exactly.
These are the finite heavy-field contributions, not every possible UV term.

The basis reduction uses the four-dimensional vacuum identity `I10=I9/2`.
We checked it over the complete ten-dimensional space of algebraic Weyl
tensors, represented by symmetric trace-free electric and magnetic 3x3
matrices. Integer contractions verify antisymmetry, pair exchange, first
Bianchi and Ricci flatness. The homogeneous cubic difference is fixed by
220 exact evaluations: ten basis directions, two combinations for each pair,
and one for every distinct triple. Vanishing on those vectors forces every
cubic polynomial coefficient to vanish; this is not random sampling.
74 evaluations have nonzero I9. The Schwarzschild control gives K=48,
I9=96 and I10=48 in units with M/r^3=1.
This algebraic check does not prove any claim about field-redefinition
boundary conditions or the physical accuracy of a QNM solver.

## Response And Reach

Restore Cano's coupling and dimensionless frequency using

```text
u=mM, v=kappa4/M, kappa4*m=u*v
lambda_dim=2*kappa4^2*c1/m^2
alpha_ev=lambda_dim/M^4=2*c1*v^2/u^2
Omega=M*omega=Omega0+alpha_ev*deltaOmega+O(alpha_ev^2)
rho=Re(Omega0)*Im(alpha_ev*deltaOmega)/Im(Omega0)^2.
```

rho is |Re(omega0)|delta_tau, NOT delta_tau/tau0. The saved independent
Schwarzschild continued-fraction reference is
`Omega0=0.37367168441804155-0.08896231568893610i`.
The two published response rows are

```text
minus: deltaOmega =  0.2460610731330508  -0.13213393827730824i
plus:  deltaOmega = -0.14409069357396181 +0.16156994413046688i.
```

Selected screens: u>=10, v<=0.1, and kappa4*m<=0.1. Their maximum coupling
occurs at u=10 and v=min(0.1,0.1/u)=0.01. Taking v=0.1 simultaneously with
u=10 would violate the last screen, overstating the effect by a factor 100.
Both functions v_max(u)^2/u^2 decrease with u, so no numerical optimization
is needed. These screens do not constitute a complete uniform EFT certificate.

At this joint envelope:

| Field | alpha_ev | rho minus | rho plus |
| --- | --- | --- | --- |
| Real scalar | 4.1882103e-13 | -2.6128886e-12 | 3.1949722e-12 |
| Complex scalar | 8.3764206e-13 | -5.2257772e-12 | 6.3899445e-12 |
| Dirac | -1.6752841e-12 | 1.0451554e-11 | -1.2779889e-11 |

The largest central relative complex frequency change is 1.218117e-12.
The outward response-component sensitivity allowance 0.001 increases the
largest positive rho envelope to 1.053066e-11. This allowance is not a proven
numerical enclosure. The tables' signed spin-order differences are zero at
chi=0; that does NOT mean zero numerical error. The paper separately estimates
a numerical tolerance around 1e-7, also not a rigorous bound.

Goon's flat-background temperature formula becomes
`deltaTH/TH0=weight*kappa4^2/(120960*pi^2*m^2*r_s^4)=alpha_ev/8`.
This second observable reproduces the normalization and multiplicity exactly.
It is a same-source physical cross-check, not independent experimental evidence.

## What This Does Not Establish

The new numbers are for an uncharged, nonrotating vacuum control, not the
previous RN settings. A Maxwell background changes the Ricci operator
reduction and the coupled response problem. No number from this calculation
has been substituted into the RN tables or used to fill their unknowns.

Other UV contributions to the cubic operator, massless nonlocal loops,
higher-order operators, state-dependent effects and complete error bounds
remain unspecified. Curvature-squared terms' vacuum redundancy does not make
their charged-background coefficients known. A small result here is neither
a universal detector limit nor proof that all quantum-gravity signatures are
small. No novel-result claim or complete phenomenological detectability
forecast follows. This route supplies a calibration and rules against an
order-one effect in the specified single-heavy-field contribution/domain.

## Reproducibility

- Frozen manifest: `config/discovery_heavy_curvature_v1.json`, SHA256
  `c56a6e91fcf76103a3c8bccb7f44572853a0aee27233cb5753ae3439a881629f`.
- Contract SHA256: `41c54195b24114c7bf9828c1e3f1d734891090d1a8f15302e80e88c7dd9d81b8`.
- Manual matching: `data/index/heavy_curvature_matching_v1.json`, SHA256
  `6c399d904efa2fb3519ef8dc15ed2578505ceacac266206bcecd6b967479219d`.
- Source acquisition ledger:
  `data/derived/heavy-curvature-v1/sources_20260918T165024121516Z.json`.
- Offline source ledger:
  `data/derived/heavy-curvature-v1/sources_20260918T165646826722Z.json`.
- Calculation: `data/derived/heavy-curvature-v1/reach_20260918T165643078214Z.json`,
  SHA256 `dca8057335debff589a9eacb62f570b37af2e18422b1de5ed91d671b3a2798e1`.
- Calculation script SHA256:
  `243818fbcb633c719e7ddf24d1083e22a07f47384343ce4c560a01785f70159f`.
- Three primary PDFs and receipts add **967,974 bytes**. Cumulative counted
  source acquisition is **2,170,455,133 bytes**. Downloads were serial and
  completed in 2.015174 s; offline verification took 0.003418 s.
- Six species/parity combinations and 220 exact tensor evaluations; one
  worker, 0.113411 s arithmetic/verification excluding imports, 60,342-byte
  result. Integer tensor arithmetic plus mpmath 1.3.0 at 60 digits and NumPy
  2.5.3. No new packages, modes, astronomy acquisitions, fits, holdouts, MCMC,
  paid work, outreach or deletion. All tests passed on their first run.
- **218 main tests pass in 1.358 s**, including 12 new checks. Separate
  ringdown/native suites not rerun. Saved arithmetic and hashes reproduce
  with the same implementation; no independent response solver was run.
- Logs: `data/verification/discovery_heavy_curvature_*20260918.log`.
  Old frozen results, inputs, parent protocol and validation register unchanged.

```bash
.venv/bin/python scripts/audit_heavy_curvature_sources.py
.venv/bin/python scripts/heavy_curvature_reach.py --run
.venv/bin/python -m unittest discover -s tests -v
```

Under the standing instruction, the next bounded task is to test whether
many heavy species can evade this suppression without losing a declared
collective perturbativity condition. That is an algebraic reach test, not
permission to reinterpret more species as an established physical spectrum.
