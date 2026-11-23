# Actual Probe Initial Constraint Commutator

October 4, 2026. Prospective physical matching test after the independently
verified scalar-pair prepared metric. That turn was progress. The new
observable is i<[C[T](0,r),Q(j_P)]> in the angular/parity-even sector,
with the actual compact probe retained. This is an input to the physical
cut audit, not the selected diagram or an entropy coefficient.

## Source and Sign

Keep the existing plane probe j_P(s,b), the product of unit-height smooth
bumps centered at s=1,b=2 with width .3. On its support set

    T=atan(s+b)+atan(s-b), Phi=atan(s+b)-atan(s-b),
    Omega=sqrt((1+(s+b)^2)(1+(s-b)^2))/2,
    B_E=integral ds db j_P(s,b) Omega^-3 exp(i E T).

The weight follows from Q_plane=Omega^-3 Q_cylinder and the PLANE source
measure. If using the cylinder measure instead, include its Jacobian;
do not multiply by a second one in the displayed plane integral.

For each shell k use E=3+2k and
R_k=(-1)^k (k+1)(k+2)/2 A^-3/2 P_k^(0,2)((1-r^2)/A), A=1+r^2.
The scalar causal response is q=-2 Im sum_k B_E R_k exp(-i E t),
consistent with the existing advanced -2 Im K_P convention. The actual
canonical stress response is i<[T,Q(j_P)]>=3 H[q]/(16pi sqrt(2)).
The constrained metric is C applied to this stress, with the previously
derived regular-center/fixed-clock integrals. Its TT coefficient is
+3/sqrt(2), not the negative sign of Euclidean source differentiation.

Verify the shell identity independently at k=0,1,3,8 using all ordered
scalar pairs and the canonical stress; it is not licensed merely by the
scalar KG equation. The initial time derivative must be checked along
with the value. Use the actual probe, not an arbitrary source filter.

## Numerical Strategy and Gates

Use a smooth global-time source density and its Fourier coefficients to
avoid evaluating every two-particle pair at very high shell cutoff.
For fixed b invert T(s,b) to s and include ds/dT explicitly. Compare
selected low/intermediate frequencies with direct plane quadrature.
Independently refine time sampling and b integration; do not infer
high-frequency accuracy from a low-frequency match.

Record shell cutoffs128,256,512,1024. Start with uniform time grids32768
and65536 and b quadratures256/512. At initial global time evaluate radii
.2,.8,2,5. Compare scalar, initial time derivative and ALL angularly
averaged H components with the independently transformed exact advanced
plane response. Refine angular256/512 and source256/512 separately.
Require normalized differences below1e-5, with denominator max(1e-10,
norm(target)); exact-support zeros additionally require absolute1e-8.
Source and angular refinements must be below1e-5 on nonzero responses.
Require shell512-to1024 change below1e-5 for the qualified output. These
are finite numerical qualifications, not proofs of continuum entropy.

Evaluate the areal metric with I=.5 integral_0^(1/A) q(w)dw. Use
Gauss-Jacobi weight w^(3/2); order513 integrates each polynomial shell
through1024 exactly up to numerical roundoff. Check513/769 separately.
Record C_tt,C_rr and initial derivatives. Do not impose a vanishing lapse
in a spacelike interior merely because its local stress vanishes: the
constraint integrates over a spatial region. Whether the lapse actually
vanishes is a result to compute, not an assumption.

Preserve every failed gate and the input version that produced it. A
source-density or spectral failure may justify a separately documented
refinement, not a tolerance change or fitted normalization. Use at most
28 independent parent workers with BLAS1; reviewer stays separate.

## Physical Scope

The map is reflection-even and angularly averaged. It is not the complete
unprojected causal field and does not by itself justify the paper's wedge
restriction or supply its finite QES charge. Compare the result with the
reviewed initial constraint term, locating rather than double-counting it
in the original inverse/contour. A nonzero constrained response with zero
free global single-graviton projection is not a contradiction of the
published interacting correlator or evidence of new physics.
