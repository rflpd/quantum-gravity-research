# Metric Boundary Response and Quantum Contacts

October9,2026. This evaluates particular-metric boundary data and a
specified quantum wall-trace prescription. It is not the complete
renormalized boundary variation or physical metric identification.

## Conventions Fixed by the Action

Use outward n=-z partial_z, K_ij=Lie_n gamma_ij/2 and radius one:

```text
I_g= -int sqrt(g)(R+2)/(16piG)
     -int sqrt(gamma)K/(8piG)+int sqrt(gamma)/(8piG),
delta I_g|boundary=(1/2)int sqrt(gamma)B^ij delta gamma_ij,
B_ij=(K_ij-K gamma_ij+gamma_ij)/(8piG).
```

This canonical boundary response uses +2 times the covariant metric
derivative. Do not combine it with a -2 convention for added counterterms.
For ds^2=dr^2+exp(2A)dx^2, radial reduction gives
I_red=-int exp(2A)(A'^2+1)/(8piG)+I_ct. The surface variation is
exp(2A)(1-A')delta A/(4piG), independently fixing the sign above.
An initial analytic counterterm sign mismatch was corrected before
production; frozen results all use this common convention.

## Particular Metric and Flux

For h_ab=-k H_ab F, k=3G/sqrt(2), fixed-surface differentiation gives

```text
delta K_ij= -z partial_z h_ij/2
            +z(partial_i h_zj+partial_j h_zi)/2 - delta_ij h_zz/2,
delta B_ij= k/(16piG) [-z partial_i partial_j F_z
             +delta_ij(z Delta F_z+F/z^2+F_z/z)].
```

An independent finite-amplitude metric/connection calculation checks
this linear formula. With the canonical matter variation
delta T_ab=-k H_ab F/(16piG), its exact Codazzi identity is

```text
D^i delta B_ij = k/(16piG) partial_j(F+zF_z)=delta T_nj,
D^i=z^2 delta^il partial_l on the cutoff plane.
```

This is nonzero cutoff matter flux, not failure of conservation in the
completed renormalized system. For the actual source expansion
F=pi J/(2z)+pi z Delta J/8+O(z^3 log z),

```text
delta B_ij = A0/z (partial_i partial_j J-delta_ij Delta J/2)
             +O(z log z),       A0=3/(32sqrt(2)).
```

The induced-metric flux D^iB_ij is O(z), while the reference-metric
components B_ij scale as1/z. In boundary dimension two these lower
components also give the response to g0=z^2 gamma; divergences must be
compared using the correct metric. No surviving renormalized Ward
violation follows from these bare components.

## An Intrinsic Counterterm Is Not the Whole Answer

Consider the diagnostic intrinsic term
I_c=(c/zeta)int sqrt(g0)J R[g0]. In the SAME +2 convention it gives
B_ct=2c/zeta(Hess J-delta Delta J). Canceling the tracefree divergence
requires c=-3/(64sqrt(2)), fixed by the local divergence, not an entropy
fit. The remainder is A0 delta_ij Delta J/(2zeta), not zero.
The intrinsic term has zero flat divergence and cannot cancel the
finite-cutoff matter flux by itself. This calculation does not select
the complete physical counterterm scheme or infer the missing matter
term by subtraction. A divergent1/zeta term is not the finite
scale-dependent contact excluded by the earlier conformal argument.

## Classical Local Boundary Ward Completion

For the local scalar wall prescription write a=lambda*sqrt(2)*pi/zeta,
pi=pi_ren=n.dphi+phi/2. Retaining induced-measure variations gives

```text
B_total=B_g+gamma(phi^2/4-phi*pi+a J pi^2),
D^i B_g,ij=(pi-phi/2)partial_j phi,
D^i B_total,ij=(-phi+2aJpi)partial_j pi+a pi^2 partial_j J.
```

On the classical mixed condition phi=2aJpi this is the expected local
source-force Ward identity. Omitting the scalar counterterm leaves
-phi partial_j phi/2. Two separate postproduction symbolic tests verify
these identities. B_total here collects the explicit measure terms;
off shell the full variation also includes a coefficient proportional
to (-phi+2aJpi) multiplying delta pi. Dropping that term is justified
on the mixed condition, not as an unrestricted off-shell stress formula.
The wall and a are tangentially constant: this is neither the normal
displacement nor Weyl-variation identity. The zero classical scalar
solution does not generate the quantum response being sought.
This local classical expression does not yet vary
the finite bilocal kernel, reference subtraction or coincident quantum
products. Substituting the classical condition inside those products
needs the additional contact prescription below.

## Quantum Robin Wall Traces

For constant boundary coefficient a and tangential momentum k, take
the known half-line Robin Green function with R=-(1+ak)/(1-ak).
Differentiate at separated radial points, THEN take one-sided wall
limits. The OFF-DIAGONAL/FINITE-PART traces are

```text
G_bb=-a/(1-ak), G_dd=-k/(1-ak), G_bb-a^2 G_dd=-a.
```

The full differentiated bulk distribution also contains delta(s-s').
Its coefficient1 is checked from the derivative jump. There is no
unrestricted pullback of that radial delta to the wall in this
calculation. The displayed G_dd is the specified finite part, not the
full distribution with its radial contact silently erased.

For a symmetric boundary operator A and K=|p|, on a controlled resolvent
domain or as a formal perturbative identity, M=(I-AK)^-1 gives

```text
G_bb=-M A, G_dd=-K M,
G_bb-A G_dd A=(-I+AK)M A=-A.
```

No commutation assumption is used. The finite-dimensional noncommuting
tests check this algebra, not the existence of the continuum inverse.
These are boundary finite-part distributions, not positive Gaussian
covariance matrices. The finite-coupling pole cautions remain in force.

For the actual midpoint split, A=g A_epsilon[J], g=2sqrt(2)pi lambda.
Thus -A is a negative coupling-weighted ring kernel, tending to
-gJ(y)delta^2(y-y') in the coincidence limit. Smearing this kernel with
the actual J and two specified smooth probes gives a nonzero saved
number. Those probes are not the physical metric variation or entropy.

This shows why classical boundary substitution on BOTH coincident
traces is invalid without a contact prescription. It does not prove
an additional contact survives the full physical renormalization.
In particular, do not identify this ring contact with the Brown-York
trace remainder merely because both need accounting.

## Next Calculation and Source

Derive the combined regulated expectation of the metric boundary
variation, with the scalar counterterm, Legendre term, bilocal source,
normal/reference subtraction, radial contact and gravity terms in one
prescription. Establish its finite Ward identity before taking boundary
limits. Then determine whether the physical metric difference lies in
the prior uniqueness domain. The matter/QES/state ledger stays open.

The canonical boundary-action approach is standard; see
[Balasubramanian and Kraus, sections2-3](https://arxiv.org/html/hep-th/9902121),
read October9,2026, HTML version5. Their extrinsic-curvature conventions
must be translated, not copied across signs. The local identities here
are checked from the declared action; no novelty or full renormalization
claim follows from this narrow primary-source check.
