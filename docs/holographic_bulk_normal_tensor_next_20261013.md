# Nonuniform normal tensor: next linear completion

The [uniform finite conversion](holographic_bulk_normal_finite_argument_20261013.md)
does not fix all tangential-derivative terms. The trace-free probe below
provides a genuinely independent constraint, not a pure-AdS covariance
identity. It preserves the fixed minimal scalar action.

For delta gbar_ij=2a(s)E_ij*cos(px), E=diag(1,-1), a=s*exp(-beta*s),
the volume and radial kinetic variations vanish. Therefore

    delta I=-integral a*E_ij*partial_i psi*partial_j psi,
    delta DN_kl=-2*k.E.l/(|k|+|l|+beta)^2.

With k=u+P/2,l=u-P/2, the leading angular harmonic has zero mean.
At large u the first nonzero mean is 3*p^2/(32*u^2), so the plane trace
has log coefficient 3*p^2/(64pi) per J_cos. This is positive.

At the wall delta R=0, delta(n.R)=2zeta^3*p^2*cos(px), and
D_gamma^i delta Rni=zeta^3*p^2*cos(px). The uniform log representative
[2(R+6)+n.R]/(64pi*zeta^3) supplies only p^2/(32pi). The extra term
D_gamma^i Rni/(64pi*zeta^3) supplies the missing p^2/(64pi).
An integral of this divergence with constant weight can vanish; the
actual source-weighted integral need not. J_cos normalization matters.
Reviewer Euclid confirmed these signs and coefficients. This is a
constraint on a completion, not proof of its uniqueness.

## Candidate basis to challenge next

An analytic extension, not yet a complete new production result, is to
take delta gbar_ij=2A_ij(s,P), with A_ij(0,P)=0, in fixed radial gauge.
Let Tj=tr partial_s^j A|0 and L1=P_i P_j partial_s A_ij|0. The Born kernel is

    delta DN_kl=integral ds exp[-(|k|+|l|)s] * [
      tr(A)*(|k||l|+k.l)-2k_i A_ij l_j-tr(A')/(2(zeta+s))].

Angular large-momentum expansion predicts

    c0=T1/4,
    c1=T2/8-T1/(4zeta),
    c2=T3/16-T2/(8zeta)+T1/(8zeta^2)
         -5*p^2*T1/64+3*L1/32.

The heat divergence is c0/(4pi ell^2)+c1/(4sqrt(pi)ell)
+c2*log[1/(mu ell)]/(2pi). The external paired-heat factor
exp(-ell^2*p^2/4) also generates a FINITE contribution from the leading
power term; it must be retained in finite scheme comparisons.

For the fixed-induced-metric sector, these coefficients suggest augmenting
the previous geometric divergence by

    -(R+6)/(64sqrt(pi)*zeta^2*ell)
    +[2(R+6)+n.R+D_gamma^i Rni]/(64pi*zeta^3)*log[1/(mu ell)],

while retaining the old -(K-2)/(16pi*zeta*ell^2) and
Delta_g0(K-2)*log[1/(mu ell)]/(128pi*zeta) terms.
The predicted c2 agrees algebraically for uniform trace and nonuniform
trace-free probes. The generic tensor formula and finite completion are
not yet independently verified as a whole. No lapse/shift or arbitrary
regulator-transport equivalence is asserted by using this radial gauge.

## Finite nonuniform contact conjecture to test

A local Mellin expansion at order p^2 suggests the additional finite
heat-versus-radial conversion

    B_P=(7-10L)*p^2*T1/(256pi)+(6L-5)*L1/(128pi),
    L=log2+EulerGamma/2.

This is a derived working prediction, NOT a verified report result or an
independently reviewed completion. The log residues before radial IBP are
(-p^2*T1/16+L1/8) from an m1 Laplace term and
-(p^2*T1/64+L1/32) from an m2 term. Their conversion factors are L-H1
and L-H2. Include the additional paired-heat finite contribution
-p^2*T1/(64pi). In the trace-free test this predicts
B_P=(6L-5)*p^2/(128pi).

There is a direct independent test available: for a=s*exp(-beta*s),
the radial-cutoff canonical trace replaces 1/q^2 in the DN kernel by
exp(-q*epsilon)*(epsilon/q+1/q^2), q=rplus+rminus+beta. Integrate this
without the heat factor and subtract its known logarithm, then compare
with the fully heat-subtracted limit. Do not infer a finite conversion
merely from the divergent coefficients or fit it from an entropy value.

Next verify a nonuniform trace probe and the independent tensor components,
then derive their finite heat-versus-canonical pairing conversion with all
tangential source derivatives. Check the total action's boundary variation
in a single declared scheme. This is a bounded linear completion problem,
not an invitation to solve an arbitrary nonlinear action first. Physical
metric selection and the original modular/QES objective remain open.
