# Scalar Normalization And Axial Quadrupole Vertex

## Result And Scope

Derived the submass horizon-channel Klein-Gordon (KG) normalization and
the minimal-scalar pair vertex for the unit-sphere axial vector L=2,M=0.
All 256 pairs with scalar angular momenta 0 through 3 agree between the
analytic recurrence and direct spherical integration at two quadrature
orders. Maximum difference is 6.662e-16; exchange antisymmetry is exact
in the numerical formula. Four focused tests pass.

This is known harmonic algebra and quantum-mode normalization, not a new
stress kernel, gravitational frequency correction or discovery. No mode
occupations, frequency integrals or renormalization have been evaluated.

## KG Normalization

Use time dependence exp(-i*omega*t), unit-normalized spherical harmonics,
and the previous unit-incident radial solution u. Set

```
Phi_omega,l,m = N_omega * u_omega,l(r)/r * Y_lm * exp(-i*omega*t)
N_omega = 1/sqrt(4*pi*omega)
```

The positive KG product on a constant-t exterior slice reduces to
(omega+omega')*N_omega*N_omega' times the radial drstar overlap.
For a submass reflecting channel, each of the two unit-modulus travelling
waves on the horizon half-line contributes pi*delta(omega-omega').
The diagonal overlap coefficient is therefore 2*pi; multiplying by
2*omega*N_omega^2 gives one. Cross terms have sum frequencies and do not
add a positive-frequency delta on the diagonal. This establishes the
continuum delta coefficient, not a numerical proof of full distributional
orthogonality or finite-interval normalization.

Independent convention check: the archived source gr-qc/0211053v1 Eq. 3
uses sqrt(omega/pi)*psi/r, and below Eq. 13 gives incident psi amplitude
1/(2*omega). Their product equals N_omega exactly. Source hash and receipt
are inherited from the channel gate. Frequencies zero and at the mass
threshold remain outside the pilot.

## Angular Derivation

Conventions follow [DLMF spherical harmonics](https://dlmf.nist.gov/14.30),
with its complex phase convention and unit-sphere orthogonality. The
[associated-Legendre recurrence](https://dlmf.nist.gov/14.10) gives the
cos(theta) multiplication rule. Choose epsilon^(theta,phi)=1/sin(theta)
and X^A=epsilon^AB*D_B Y_20/sqrt(6). Then

```
X^theta = 0
X^phi = sqrt(15/(8*pi))*cos(theta)
C_ij = integral dOmega X^A* Y_i D_A Y_j
cos(theta)*Y_lm = a_(l+1,m)*Y_(l+1,m) + a_(l,m)*Y_(l-1,m)
a_(l,m) = sqrt((l^2-m^2)/((2*l-1)*(2*l+1)))
```

There is no conjugation on either scalar harmonic in C_ij. Integration
requires mi+mj=0, and only li=lj+1 or li=lj-1 can survive. The coefficient
is i*mj*(-1)^mi*sqrt(15/(8*pi)) times the corresponding a. Hence m=0
pairs, equal angular momenta and every scalar-monopole pair vanish in
this external channel. The first allowed pair is li=1,lj=2 with nonzero
opposite azimuthal indices. In particular C_(11,2-1)=i*sqrt(3/(8*pi)).
Integration by parts with D_A X^A=0 also gives C_ji=-C_ij.

These formulas concern the axisymmetric external harmonic. They are not
a substitute for a general-M implementation or the angular tensor vertex.

## Stress Vertex And Cancellation

For minimal coupling on a diagonal background, T_aA=(partial_a Phi)*
(partial_A Phi), a=t,r. For a distinct pair of positive-frequency modes,
write R_i=N_i*u_i/r. Adding the two ordered terms in the field product gives

```
V_t,ij = -i*(omega_i-omega_j)*C_ij*R_i*R_j
V_r,ij = C_ij*(R_i'*R_j - R_j'*R_i)
```

The shared time factor is exp[-i*(omega_i+omega_j)*t]. Thus the external
pair frequency is the SUM although the time-angular vertex contains the
DIFFERENCE. Equal frequencies cancel V_t but need not cancel V_r. An
incorrect plus sign in V_t is detected by the retained unequal-frequency
negative control (difference 0.2073 with radial factors set to one).
Conjugated scattering vertices and their thermal weights require a separate
derivation; this pair vertex alone is not a retarded stress commutator.

## Next Bounded Task

Derive all pair/scattering terms with consistent conjugation and Bose
weights, then define a finite, separated-point stress observable with
explicit radial samples and a fixed frequency window. First verify a
Hermitian observable and the commutator's state dependence; do not equate
the scalar field's state-independent commutator with a state-independent
quadratic stress commutator. Only after these checks should radial coverage
expand. A complete observable still needs convergence beyond a finite
window, and a gravitational pole needs contact terms, Ward identities,
background response and causal continuation.

## Reproduction

```
python3 scripts/axial_scalar_projection_control.py
python3 -m unittest discover -s tests -p test_axial_scalar_projection_control.py -v
```

Report: `data/derived/axial-scalar-projection-v1/report.json`.
The report stores all harmonic pairs, source receipt and script hash.
Numerical quadrature uses 20/32 polar nodes and 32 azimuthal samples;
the predeclared absolute tolerance is 1e-12. No full-suite claim,
additional source download, observation or gravitational QNM solve.
