# Nonuniform finite parts and the geometric ledger

This is a linear fixed-induced-metric calculation for the minimally
coupled real scalar. It completes the two nonuniform scalar polarizations
tested here, not a complete coupled gravitational boundary-value problem.

## Independent cutoff definitions

For the trace-free normal probe a=s exp(-beta*s), E=diag(1,-1),
k=u+P/2,l=u-P/2, q=|k|+|l|+beta, the heat calculation integrates

    N/q^2 * exp[-ell^2*(u^2+p^2/4)], N=-2*(u^2*cos(2theta)-p^2/4).

The independent canonical radial cutoff replaces 1/q^2 by
exp(-q*epsilon)*(epsilon/q+1/q^2). It does not impose a heat cutoff.
Each subtracts 3p^2*log[1/(mu*cutoff)]/(64pi) at the same mu.
There is no a' term, hence no omitted radial-IBP endpoint for this probe.

The angular-dependent radial damping must be retained before averaging.
In its UV scaling region x=2u*epsilon, the effective damping of the
logarithmic term is W(x)=exp(-x)*(1+x-x^2/6). Its integral dx/x has
constant -EulerGamma+5/6 after removing -log(lower cutoff).
The heat constant is -EulerGamma/2, and the factor2 in the radial variable
supplies -log2. Therefore, with L=log2+EulerGamma/2,

    B_tracefree=(6L-5)*p^2/(128pi).

This constant is derived, not fitted. Beta changes the finite bulk
response but not this difference. Reviewer Popper independently derived
the full-cutoff damping and the equivalent Mellin coefficient.

For the trace polarization E=I, compute F_p-F_0 to remove uniform power
divergences inside the integral. Its log coefficient is -p^2/(32pi).
The p-dependent radial-IBP endpoint difference vanishes in the limit,
although the separate full traces have nonzero endpoint terms.
Retaining (exp(-ell^2*p^2/4)-1)*F_0 is compulsory in the heat calculation;
it contributes the finite -p^2/(32pi). The prediction is

    B_trace=(1-2L)*p^2/(64pi).

Both predictions are tested against separately computed finite-cutoff
responses, not defined by their difference. The sample values remain
finite-cutoff comparisons, not rigorous extrapolated certificates.

## General fixed-metric tensor bookkeeping

For delta gbar_ij=2A_ij(s,P), A(0)=0, define Tj=tr A^(j)(0),
L1=P_i P_j A'_ij(0). Rotational covariance and linearity organize the
normal-jet divergence as

    c0=T1/4, c1=T2/8-T1/(4zeta),
    c2=T3/16-T2/(8zeta)+T1/(8zeta^2)-5p^2*T1/64+3L1/32.

The finite conversion is the uniform jet expression with aj=Tj/2, plus

    B_P=(7-10L)*p^2*T1/(256pi)+(6L-5)*L1/(128pi).

The off-diagonal component relative to P has zero scalar pairing by
reflection parity in the unrestricted plane. This does not establish
arbitrary finite-cap, lapse/shift or operator-transport identities.
Reviewer Popper independently recovered the generic UV coefficients.

## Do not add the same term twice

The earlier geometric representative was

    B_U=[5(Rnn+2)+(3L-7)(R+6)]/(96pi*zeta^3)
           +(L-11/6)*(n.partial R)/(64pi*zeta^3).

For a nonuniform fixed-metric variation it ALREADY contributes
(L-11/6)*(L1-p^2*T1)/(32pi). Thus B_P is additional to the uniform
jet formula, not additional in full to B_U. One representative with the
correct complete linear fixed-metric variation is instead

    B_full=B_U+(6L+7)*D_gamma^i Rni/(384pi*zeta^3)
                 +(2L-3)*Delta_g0(K-2)/(256pi*zeta).

The two separate symbolic geometric tests verify its coefficient matching
and the logarithmic geometric ledger. They test the algebra of declared
curvature variations, not a general off-shell metric solver.

On the currently tested fixed-metric domain, replacing K-2 in the last
term by K-2-zeta^2*R[g0]/2 leaves the result unchanged. That replacement
also cancels its added first variation along the previously tested AdS
graph branch. This illustrates the remaining extension ambiguity; do not
claim uniqueness or silently adopt either representative as the full
joint gravity/matter action. Source-weighted divergence terms cannot
generally be dropped by integration by parts.

## Next physical gate

The next useful comparison is a renormalized weak Einstein/action pairing
for the candidate sourced metric, retaining its boundary terms, rather
than another covariance or subtraction grid. Pointwise satisfaction of
E^(1)h=8piG*T does not prove that comparison. First declare the boundary
domain: fixing induced metric at finite wall and fixing the leading
asymptotic boundary metric are different for the source-supported metric.
The candidate must be mapped to the same source, regulator and reference
before its boundary data or homogeneous corrections can be judged.

No scalar-pairing cancellation by fiat, inferred missing matter term,
or full entropy claim follows. The original state, physical propagator,
modular integral and QES surface-charge requirements remain intact.
