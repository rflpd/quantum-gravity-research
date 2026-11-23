# Unrestricted-plane response as a distribution

This extends fixed-momentum asymptotics to smooth test functions on the
plane, then controls the smooth cap by an explicit heat-kernel estimate.
It does not establish the physical gravitational inverse or joint limits.

Let J and sigma be Schwartz functions on R^2. Pair momentum multipliers
against m(P)=J_hat(-P)*sigma_hat(P), with the usual (2pi)^-2 measure.
Use radius p=|P| and the H,C,B plane functions of the frozen nonuniform
UV argument. The transverse geometric response minus its divergence is
identical to the subtracted graph response, since the extra -aF_cos is
exactly its own area divergence on the plane. Set mu>0 and fixed zeta.

For q=ell*p<=1, the exact Bessel/Gaussian expressions imply uniform
remainder bounds of the form

    |H+C-1/(4sqrt(pi)*ell^3)-p^2/(32sqrt(pi)*ell)| <= C*ell*p^4,
    |B-p^2/(16pi*ell^2)
        -p^4/(256pi)*(log(16/(p^2*ell^2))-EulerGamma-3)|
      <= C*ell^2*p^6*(1+|log q|).

These are bounded small-argument series remainders on q in (0,1], not
an expansion at fixed p used without a uniformity argument. Multiplying
by m and integrating this region gives errors bounded by O(ell) and
O(zeta*ell^2*(1+|log ell|)), with finite Schwartz weighted moments.
p^6*|log p| is locally integrable at zero in two dimensions.

For the complementary tail, the heat divided difference satisfies

    E(r^2,s^2) <= (ell^2/4)*(exp(-ell^2*r^2/2)+exp(-ell^2*s^2/2)).

This follows by integrating the convex exponential under its endpoint
chord. With s<=r+p it bounds |H| by C*(ell^-3+ell^-1*p^2).
The centered conformal integral has bound
C*(ell^-3+p*ell^-2)*exp(-ell^2*p^2/4). For B, the exact identity

    |k||l|-k.l=(p^2-(|k|-|l|)^2)/2

gives 0<=B<=p^2*exp(-ell^2*p^2/4)/(8pi*ell^2).
The subtractions and proposed finite limit have only polynomial/logarithmic
growth. On p>1/ell every inverse power of ell is dominated by a power of
p. Arbitrarily rapid decay of m therefore makes this entire tail tend
to zero. These estimates exclude a missed contact distribution concentrated
at p=0 and justify the heat limit under the test-function integral.

Consequently the renormalized unrestricted-plane mixed response, before
sqrt(2)*pi, tends distributionally to

    -zeta/(256pi) integral m(P)*p^4
       *[log(16mu^2/p^2)-EulerGamma-3] d^2P/(2pi)^2.

Define p^4 log p=0 at p=0 by continuity. Taking zeta to zero afterwards
gives zero in this declared local subtraction scheme. This is not a
statement that an arbitrary finite counterterm has zero variation.

## Uniform cap estimate on the plane

There is an explicit position-space route, independent of inferring
uniformity from the finite samples. Set a=ell^2/2, u=x-b, v=tau/a,
h_a(u)=(4pi*a)^-1 exp(-|u|^2/(4a)). For a unit complex Weyl mode exp(iP.x),
the exact Duhamel kernel is

    delta H_P(x,b)=integral_0^a d tau (-Delta_x-Delta_b)
      [h_a(u)*exp(-a*v*(1-v)*p^2)*exp(iP.((1-v)*x+v*b))].

Both Laplacians act on the complete bracket. Evaluating them gives
h_a times the v integral of the same exponential times

    2-|u|^2/(2a)+i*(1-2v)*P.u+a*((1-v)^2+v^2)*p^2.

The crucial damping factor has absolute value at most one for every p.
There is no exp(+ell^2*p^2) loss. One x derivative adds at most one
power of p and Gaussian-coordinate factors. This exact formula is
implemented separately in `scripts/holographic_bulk_heat_mode.py` and
checked against a direct two-dimensional Fourier integral, translation
phase, and uniform Weyl limit in three focused tests.

For each cap, all jets of chi-1 vanish at every source point b, including
the plateau edge. Taylor's theorem and globally bounded derivatives give
|partial^j(chi-1)(x)|<=C_N,j*|x-b|^N for arbitrary N, uniformly on the
compact source support. Gaussian moments then give, for j=0,1,

    ||(chi-1)H_b||_(H^j) <= C_N*ell^(N-1-j),
    ||(chi-1)delta H_P,b||_(H^j)
       <= C_N*ell^(N-1-j)*(1+ell*p)^(2+j),  0<ell<=1.

Multiplication-derivative terms obey the same form after increasing N.
Constants depend on finitely many cap derivatives and the fixed source
support, not p or ell. Expanding the heat-trace difference with
A=(chi-1)H_b and B=(chi-1)delta H_b reduces it to pairings such as
<A,D delta H_b>, <H_b,D B>, and <A,D B>. The estimate
|<f,Dg>|<=||f||_2*||grad g||_2 controls all of them. The graph DN
variation is also controlled directly by its quadratic form

    -integral sigma*f*Df-zeta*integral sigma*((Df)^2-|grad f|^2).

Since |sigma|=1 for a complex mode, this adds no momentum-derivative
loss. Choosing the Taylor order large enough compensates every inverse
power of ell in the other factor. The cap-minus-plane graph response is
therefore bounded by C_N*ell^N*(1+p)^3 for every N at fixed zeta.

For a tangential vector not parallel to the cap, [T,chi] is nonzero.
The identity then includes the compulsory extra term

    delta_t F=-F[t.partial J]
              -2 Re integral J(b)<chi H_b,D[(t.partial chi)H_b]> db

for real probes. It must not be dropped at finite heat length. Every
jet of partial chi vanishes on the source plateau, so this additional
term has the same arbitrary-power suppression. A constant translation
can be subtracted from the mode vector without changing the metric;
choose t(P,x)=i*a_geom*P*(exp(iP.x)-1)/p^2,
a_geom=1+zeta^2*p^2/2. Then |t|<=a_geom*|x| and |partial t|<=a_geom,
removing an artificial p=0 singularity in the estimates. Gaussian moments
and compact source support control the extra |x|. The source-force
term is treated with t.partial J, supported on the same plateau.

Integration against the Schwartz metric probe in momentum now transfers
the plane distributional heat limit to the cap source, for this complete
transported prescription. Both reflected caps obey the same estimates.
This is an analytic full-plane estimate; it does not turn a finite-cylinder
sample into a precision continuum result or remove the need to order the
radial, heat, infrared and wall limits explicitly.

## Remaining action/domain identification

Reconstructing a new normal smear in the new coordinate chart would
change the prescription, rather than furnish another proof of this result.

A stationary-action argument is a possible bridge: for a differentiable
renormalized fixed-boundary saddle, its source-linear on-shell functional
is the explicit matter insertion evaluated on the source-free saddle.
The implicit saddle variation then drops out. Applying this to the
irrelevant composite requires verifying the permitted source-dependent
asymptotic domain and its boundary variations, not merely invoking the
bulk Einstein equation. Neither this lemma nor the finite matrix Ward
test proves that requirement or the intended primary composite scheme.

The distinction follows the framework of
[de Haro, Skenderis and Solodukhin](https://arxiv.org/abs/hep-th/0002230)
and the perturbative irrelevant-source cautions of
[van Rees](https://arxiv.org/abs/1102.2239), consulted October13.
Those papers motivate the required checks; they do not establish this
specific heat/cap prescription. No full boundary-target or entropy
completion is claimed here.
