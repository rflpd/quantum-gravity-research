# Sourced trace-free action and its surviving Green endpoint

Use the finite-wall heat source and decaying radial tail R from the outer
metric argument. G=1, C=16*pi^2/sqrt(2), P=(p,0),
Q=|u+P/2|+|u-P/2|, N=-2*(u^2*cos(2theta)-p^2/4),
E=exp[-ell^2*(u^2+p^2/4)], s=z-zeta. Loop measure is d2u/(2pi)^2.
The source weight Jhat(P) is suppressed in single-mode formulas.

## Metric-derivative action, not a definition using scalar stress

For v=2a(s)diag(1,-1), a=s*exp(-beta*s), the independently derived
gravitational Hessian is G=integral a'*(R_LL'-R_TT')/(16*pi*z) dz.
The decaying metric remainder gives

    Delta R=-C*E*N*exp(-Q*s)*(2z/Q^2+2/Q^3),
    Delta R'=2C*E*N*z*exp(-Q*s)/Q.

Hence, writing Gbar=G/(sqrt(2)*pi), q=Q+beta,

    Gbar_heat=integral_loop E*N/Q * integral_0^infinity a'*exp(-Q*s)ds
             =integral_loop E*N/q^2.

This is the independently calculated scalar DN response in the same
normalization. The source equation predicts the equality; its verification
checks normalization and boundary bookkeeping, not physical state selection.
At finite heat width the full radial solution's z^2*C2 contribution to
this action is proportional to integral a'=0; C0 has zero derivative.
The full gauge patch has the previously reviewed zero Dirichlet pairing.
These statements are not authorization to discard gauge pieces on a
truncated domain where the probe no longer vanishes at its lower endpoint.

## Canonical radial cutoff retains a finite endpoint

Remove heat and integrate the REMAINDER derivative pairing over s>=epsilon:

    Gbar_raw=integral_loop N*exp(-q*epsilon)*
               [1/q^2-beta*epsilon/(Q*q)],
    DN_radial=integral_loop N*exp(-q*epsilon)*[epsilon/q+1/q^2],
    H_epsilon=DN_radial-Gbar_raw
             =epsilon*integral_loop N*exp(-q*epsilon)/Q.

This sign also follows from the gravitational Green boundary term. It is
not a new freely chosen counterterm. The earlier scalar trace-free formula
has no scalar radial-IBP endpoint; that does not remove this gravitational
endpoint. Nor is Gbar_raw the full physical action at a newly imposed
Dirichlet wall epsilon: it is the specified truncated remainder pairing.

At large u,

    Q=2u+p^2*sin(theta)^2/(4u)+O(u^-3),
    angular_mean[(N/Q)*exp(-epsilon*(Q-2u))]
      =7*p^2/(32u)-epsilon*p^2/16+remainder.

The second term comes from the angular dependence of the exponential.
Ignoring it gives the wrong finite coefficient. UV scaling and integration
give

    lim H_epsilon = epsilon/(2pi)*integral_0^infinity exp(-2epsilon*u)*
                     [7p^2/32-epsilon*u*p^2/16]du
                  =3p^2/(64pi).

For fixed p,beta, splitting away a fixed bounded loop region and expanding
the remaining region with u>=R>p controls the displayed remainder; the
bounded region's contribution vanishes with epsilon. This is the same
logarithmic coefficient as the heat and radial scalar responses. With
the same subtraction scale and L=log(2)+EulerGamma/2,

    Gbar_heat^ren-Gbar_raw^ren -> (6L+1)*p^2/(128pi),
    Gbar_heat^ren-(Gbar_raw+H)^ren -> (6L-5)*p^2/(128pi)=B_TF.

Do not add H again to the scalar ledger: it converts the derivative
pairing into the scalar prescription, whose B_TF already includes its
own complete cutoff definition.

## Actual-source endpoint: a uniform bound

This paragraph concerns ONLY H_epsilon, not the entire renormalized
gravitational pairing. Let beta>0 be fixed. There is an epsilon- and
p-independent constant with |H_epsilon(p)|<=constant*p^2:

For u<=p, Q>=p and |N|<=constant*p^2, so the absolute contribution is
bounded by constant*epsilon*p^3*exp(-epsilon*p)<=constant*p^2.
For u>=p, 2u<=Q<=sqrt(4u^2+p^2), so 0<=Q-2u<=p^2/(4u). Set
f(t)=exp(-epsilon*t)/t. Subtract the angular-zero term
-2u^2*cos(2theta)*f(2u) BEFORE taking absolute values. The mean-value
bound gives

    |f(Q)-f(2u)| <= constant*p^2*exp(-2epsilon*u)*
                    [epsilon/u^2+1/u^3].

The resulting angular mean has absolute bound
constant*p^2*exp(-2epsilon*u)*(epsilon+1/u). Multiplying by
epsilon*u and integrating gives constant*p^2. The omitted beta factor
exp(-beta*epsilon) is <=1. At p=0 the exact angular mean is zero.

For the declared smooth compact source J, Jhat is Schwartz. Dominated
convergence therefore gives H_epsilon*Jhat ->3*p^2*Jhat/(64pi) in
every polynomially weighted L1 and L2. This proves convergence of this
endpoint density in each C^k and H^k norm, not merely a finite mode grid.
This is for the exact compact preparation in
`holographic_bulk_source_compact_protocol_20261001.md`, whose flat bump
and smooth compact coordinate image give J in C_c^infinity. A fixed
finite quadrature approximation to Jhat does not have Schwartz decay
and is not a substitute in this proof.

The displayed p^2 applies to the mode-aligned polarization
E_ij(P)=2P_i P_j/p^2-delta_ij. For a FIXED symmetric trace-free E,
rotation covariance and odd transverse reflection instead give multiplier
H_epsilon(p)*(P_i P_j E_ij/p^2). This bounded angular factor retains
the domination above and yields the normalized real-space endpoint

    -3/(64pi)*E_ij*partial_i partial_j J.

The physical gravity normalization multiplies this by sqrt(2)*pi,
giving -3sqrt(2)/64*E_ij*partial_i partial_j J. For mode-aligned E(P)
the corresponding scalar density is proportional to -Delta J instead.
Do not confuse these two polarization choices.
The directional polarization factor need not have a limit at P=0;
its product with H_epsilon is continuous there with value zero.

## Domain and remaining work

The intrinsic two-dimensional Einstein term drops only from the integrated
unweighted action with appropriate tangential support/periodicity. The
source weight here arises through the metric's Fourier amplitude; no extra
pointwise J weight has been appended to the action density. Source-weighted
local counterterm functionals need their own variation and cannot use this
argument to drop intrinsic terms.

This establishes a trace-free endpoint mechanism and a mode-level
finite-part comparison at fixed zeta. It is not the full trace/lapse/shift
weak limit, a proof for every radial test profile, an interchange of heat
and wall limits, global physical gauge selection, interacting state
matching, or the published modular/QES contribution. Next extend the
sourced calculation to the trace sector and complete its endpoint and
normal-jet terms in one declared regulator order before the QES comparison.

Internal analytic reviewer Mill checked the mode normalization, Green
endpoint sign and finite coefficient. Internal reviewer Parfit checked
the uniform bound, exact-source regularity and fixed-polarization
extension. Both completed without edits or numerical reruns. These are
internal AI reviews, not external expert validation or a novelty check.
