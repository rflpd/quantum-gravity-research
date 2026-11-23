# Superstring Probe and State Acceptance Gate

September 30, 2026. This follows the conditional bosonic packet calculation.
The previous goal turn made progress: an executed loss/noise/calibration
constraint with independently checked arithmetic. This batch checks whether
that probe and equilibrium state can be transferred to a superstring
background. It does not assume that they can.

## Primary Evidence

Archive two versioned sources, each below 5 MiB, and retain the existing
phase source. Read the following distinct claims with their original scope:

- Kutasov and Sahakyan, hep-th/0012258v2: exact near-extremal NS5 product
  background, levels and criticality, equations 2.7-2.11; coset weights,
  equation 4.4; high-energy one-loop entropy and negative specific heat,
  equations 1.4-1.5. The thermodynamic result is not an instability timescale.
- Sugawara, arXiv:1208.3534v2: thermal partition function, sections 2 and
  4.2-4.3. The no-winding asymptotic spectrum is GSO projected and has
  minimal conformal weight 1/2+1/(4k). The asymptotic free-string sector
  and the near-tip sector must not be conflated.
- Ben-Israel et al., arXiv:1512.01554v1, already archived: supersymmetric
  cigar reflection factors, equations 3.6-3.7. Its simplifying E=p in the
  later free-field discussion is not a construction of our GSO-allowed probe.

## Candidate Sector and Kinematics

Use the type-II near-extremal NS5 worldsheet product with supersymmetric
level k: cigar times SU(2) times five flat spatial superfields. The three
matter central charges are 3+6/k, 9/2-6/k, and 15/2; their sum is 15.
The compact bosonic SU(2) level k-2 is nonnegative for integer k>=2.
Worldsheet supersymmetry does not imply spacetime supersymmetry of the
nonextremal black-brane background.

Choose a no-winding NS-NS tensor polarization in two flat brane directions,
zero brane momentum and the sphere identity. The candidate (-1,-1)-picture
matter factor is psi^a*bar_psi^b*V_(j;m,mbar), with an off-diagonal
transverse traceless polarization. Each flat fermion supplies weight 1/2
and odd NS fermion parity, matching the asymptotic GSO-projected sector.
Positive-mode supercurrent transversality reduces to vanishing momentum
along its polarization directions. These are sector-level physical-state
checks, not a construction of the full global BRST cohomology.

With j=-1/2+iP, m^2=-E^2/4 after continuation, the physical-state condition is

```text
h_matter = 1/2 + [1/4+P^2-E^2/4]/k = 1/2
E^2 = 1+4P^2; p=2P=sqrt(E^2-1).
```

E and p are dimensionless. The proper asymptotic energy and radial momentum
are E/sqrt(alpha'*k) and p/sqrt(alpha'*k), respectively. Thus E>1 is required
for propagating asymptotic modes in this sector. E=p would leave a weight
excess 1/(4k). The old bands [0.1,0.5] and [0.3,1] are not open scattering
bands for this candidate. A localized modulus is not a replacement for
the missing asymptotic propagating states.

## Independent Geometric Check

For the free tensor-polarization reduction, use the string-frame dilaton
measure w(r)=sinh(r)*cosh(r). With time dependence exp(-iE*t), the radial
equation is

```text
(w*phi')'/w + E^2/tanh(r)^2*phi = 0.
x=log(sinh(r)), u=cosh(r)*phi, f=e^(2x)/(1+e^(2x)):
u_xx + [E^2 - (2f-f^2)]*u = 0.
```

The potential tends to zero at the horizon and one at infinity, reproducing
the worldsheet gap. This is the geometric quadratic probe equation, not a
derivation of the nonperturbative alpha' factor from a local target action.

Impose future-horizon ingoing u~exp(-iE*x), and at infinity fit
u=A_in*exp(-ip*x)+A_out*exp(ip*x). The hypergeometric solution gives

```text
A_in = Gamma(1-iE)*Gamma(-ip)/Gamma((1-iE-ip)/2)^2
A_out = Gamma(1-iE)*Gamma(ip)/Gamma((1-iE+ip)/2)^2
R_geo=A_out/A_in
eta=[cosh(pi*(E-p)/2)/cosh(pi*(E+p)/2)]^2
T=E/[p*|A_in|^2]; eta+T=1.
```

In the reflection source's formula this geometric phase corresponds to
ell=-iE, s=p/2 and nu=1 in this x-origin convention. The alternative branch
has the same reflected magnitude but a conjugated phase; magnitude alone
does not fix the time convention. Once this match is verified, use the
same branch in the exact factor Gamma(1+ip/k)/Gamma(1-ip/k). Do not reuse
the preceding bosonic amplitude's complex phase without this check.

## Frozen Execution

Use SymPy to check central charge, shell, potential transformation algebra,
and the negative-specific-heat implication of S=beta_H*U+alpha*log(U),
alpha<0. Here U is background energy, distinct from the probe E.
Numerically check k=2,4,8 and E=1.05,1.2,2,4. Solve the canonical ODE with
DOP853 on [-12,12], rtol=1e-10/atol=1e-12 and [-16,16],
rtol=3e-12/atol=3e-14. Match plane waves and require complex R discrepancy
<1e-8+1e-6*|R_geo|, flux error <1e-8 and refinement <1e-8 absolute.
This tests the k-independent dimensionless geometric equation once per
energy, not twelve redundant copies.

For a gapped probe, radial-origin uncertainty contributes a phase linear
in p(E), independent of a constant and E. Test the rank of (1,E,p) on
E=1.05,1.2,2 and show that those three nuisance functions can absorb any
three phase samples. On a four-energy fixture include E=4 and check that
the exact gamma phase has a residual. This is a calibration-identifiability
test, NOT another sensitivity forecast. Three independent references replace
the bosonic massless problem's two; finite bandwidth conditioning matters.

## Thermal Acceptance Rule

The free asymptotic string-gas Hagedorn inverse temperature is
2*pi*sqrt(alpha'*(2-1/k)), whereas beta_Hawking=2*pi*sqrt(alpha'*k).
For k>1 the asymptotic gas is below its Hagedorn temperature. This does
not establish stability of the full near-tip theory. The NS5/LST Hagedorn
scale equals beta_Hawking, a different density-of-states statement. The
sourced one-loop negative specific heat prevents asserting a generic stable,
infinite-duration canonical equilibrium experiment. It does not prove that
every finite scattering experiment is impossible or specify a growth rate.

No new Gaussian information forecast is authorized by passing only the
central-charge and shell checks. Report separately: allowed asymptotic
probe, geometric scattering check, exact phase input, global state/stability,
and interacting channel completion. No source, test or finite matrix is to
be described as new physics or evidence for many-worlds.
