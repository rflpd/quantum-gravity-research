# Closing the retained lifts and assembling the cap tail

2026-10-28. New continuation of the October26 pause; earlier documents
remain unchanged. This derivation is undergoing independent internal
review. It concerns the specified tail norm, not the compact physical
quantum interaction, entropy value, empirical evidence or unification.

## 1. Inherited setup and a finite spectral boundary estimate

Use the fixed Friedrichs Fourier/Hankel realization of
K_nu=-partial_x^2-partial_z^2+(nu^2-1/4)/z^2, B_nu=1+K_nu,
H_nu^s=D(B_nu^(s/2)), nu=sqrt(5), Delta=1+nu.
Let u(T)=cos(T sqrt(K_nu))u0, with zero ordinary initial velocity.
For nonnegative integers j,l,m and a fixed upper observation radius Z,

```text
sup_T ||(z partial_z)^j partial_T^l u(T,.,z)||_(H_x^m)
 <= C z^(nu+1/2) ||u0||_(H_nu^S), 0<z<=Z,
                         S>nu+j+l+m+1.                 (LC1)
```

The supremum can cover any finite slab (indeed all real T for this
zero-velocity spectral solution). The proof uses the unitary kernel
h_nu(r)=sqrt(r)J_nu(r). For each fixed j,

```text
|(r partial_r)^j h_nu(r)| <= C_j r^(nu+1/2)(1+r)^j.
```

At r<=1 this follows by differentiating the convergent defining series;
at r>=1 the Bessel derivative recurrence and fixed-order large-argument
bound give O(r^j), which is stronger. Primary references are
[DLMF 10.2.2](https://dlmf.nist.gov/10.2.E2),
[10.6.2](https://dlmf.nist.gov/10.6.E2), and
[10.17.3](https://dlmf.nist.gov/10.17.E3). These standard identities are
inputs; LC1 is the present derived estimate, not a theorem quoted from
DLMF. All orders and nu are fixed; no order-uniform asymptotic is needed.

On a finite Fourier/Hankel spectral truncation, time differentiation
costs at most (k^2+rho^2)^(l/2) and x regularity costs (1+k^2)^(m/2).
For each k use Cauchy--Schwarz in rho with weight (1+k^2+rho^2)^s,
where s=S-l-m. The scalar comparison integral is

```text
integral_0^infinity rho^(2nu+1)(1+rho)^(2j)
                         (1+rho^2)^(-s) d rho < infinity
                                  iff s>nu+j+1.
```

It is integrable at zero, and its large-rho exponent is less than -1
under the displayed strict inequality. Integration in k proves LC1.
Apply the same bound to differences of spectral truncations to pass to
the closed graph solution, uniformly in T,z after division by the
stated radial power. This justifies differentiated boundary values;
it does not differentiate a merely formal asymptotic series.

## 2. Scalar-Hessian lift, including its original-kernel identification

Let u0=chi(z) z^(nu+1/2) gamma(x), where chi is smooth, equals one
on the needed collar and has a fixed smooth upper cutoff. The
[saved review](holographic_bulk_remaining_lifts_review_20261026.md)
proves u0 belongs to every required finite graph domain: the radial
fast root is annihilated by L_nu near zero, and all repeated radial
images are supported in the upper transition. In particular
||u0||_(H_nu^8)<=C||gamma||_(H_x^8). No shrinking lower cutoff is
asserted to converge in these high graph norms.

Set tau_gamma=z^(1/2)u and
t_gamma=Hess_g(tau_gamma)/4-g tau_gamma/3. Its frame q_gamma=z^2 t_gamma
is tracefree and solves the original homogeneous tracefree tensor
operator by the scalar-Hessian intertwiner. The six saved component
checks support the explicit formulas in the
[working lift argument](holographic_bulk_remaining_lifts_argument_20261026.md).
They do not replace the following boundary argument.

Since 8>nu+5, LC1 covers j+l+m<=4. Every Hessian frame entry uses at
most two scalar derivatives with the corresponding z factors; its
first radial derivative uses at most three. Therefore on the finite slab

```text
||q_gamma(T,.,z)||_(H_x^1) <= C z^Delta ||gamma||_(H_x^8),
||partial_z q_gamma(T,.,z)||_(L_x^2)
                      <= C z^(Delta-1)||gamma||_(H_x^8). (LC2)
```

For instance z^2 tau_zz, z tau_z, tau are all O(z^Delta);
mixed z^2 partial_i tau_z+z partial_i tau and tangential z^2
partial_i partial_j tau have higher powers or the same bound on z<=Z.
Time-slice derivatives needed for the Cauchy functional obey the same
finite-order estimate. H_x^1 embeds into L_x^6. Thus q_gamma belongs
to L6(z^-3 dT dx dz) on any fixed finite slab/radial observation:
the radial integral is bounded by integral_0^Z z^(6Delta-3)dz.
The same bound holds for differences of gamma coefficients.

For identification, use the original reflecting advanced solution phi
on a compact smooth interior tensor test. The inherited kernel theorem
and [boundary-completion domain review, section4](holographic_bulk_boundary_completion_domain_review_20261026.md)
give phi=O(z^2 log^M z), phi_z=O(z log^M z) in the required finite
boundary test norms. The radial concomitant is

```text
z^-1[<q_gamma,phi_z>-<q_gamma,z,phi>].
```

By LC2 its time/x integral is O(z^Delta log^M z), uniformly down to
T=0, and vanishes. Integrate Green's identity on z>epsilon and pass
epsilon to zero. Keep the ORIGINAL tensor Cauchy functional, including
B_T q/z and all its signs. There is no source term for this exact lift.
It follows on every such test that q_gamma equals the original tensor
kernel's Cauchy-transposition evolution of its actual two tensor jets.
This uses the admitted original reflecting kernel, not uniqueness in
the small value H^sigma space. Compact tensor-data cutoffs converge
in that initial test functional, not necessarily in high graph norms.
All differentiated scalar contacts are inherited from this same tensor.

The fractional initial match remains only through order4+eta:
the actual differences at Delta+1 and higher stay in BOTH remainder
jets, with 0<eta<nu-2. The auxiliary lift does not replace contact Z.

## 3. Chiral lift and full trace

For the a family use the exact chiral q_a=z^2(a_ch,b_ch,0,0,0)
from the [source ledger](holographic_bulk_boundary_completion_source_review_20261026.md).
Translations preserve H_x^1; q_a is L6 in the same volume since
integral_0^Z z^9 dz is finite. Its Green concomitant is O(z^2 log^M z).
Multiply by a fixed smooth upper radial cutoff equal to one throughout
the complete initial causal past of the observation. Retain R_a=L(chi q_a).
The Green identity gives chi q_a-D R_a=U_H(its actual initial jets).
The commutator is smooth and away from the lower boundary, and is
outside the observation's causal past; finite propagation of the
original local reflecting kernel makes D R_a zero there. This also
identifies the local formula with the original kernel without imposing
an inadmissible global condition at upper infinity. For the fixed wedge
|T|<=a,z<=a, a cutoff equal to one for z<=2a plus a margin suffices.
No lateral cutoff is needed for the global H_x^1 coefficients.

Retain separately the FULL trace m_trace=g tau/3, whose actual data are
tau0=gamma z^Delta+(4kappa/11)B z^5+r_tau, tau1=0,
r_tau in z^(5+eta)H_b^k H_x^m, with a fixed radial localization.
The normalized u_tau0=z^-1/2 tau0 belongs to H_nu^(9/2).
For gamma this is the fast-root domain argument. For the B term its
power is9/2; an annulus z~h contributes h^(9/2+1/2-9/2)=h^(1/2)
to this graph norm. Integer graph estimates through order6 and spectral
interpolation justify the annular bound; the conormal remainder has
the strictly better factor h^(1/2+eta). Enough finite x derivatives,
and the smooth upper transition, are included. No arbitrary unpeeled
tensor is assigned this scalar graph norm.

Since9/2>nu+2, LC1 gives tau=O(z^Delta) in H_x^1 and
tau_z=O(z^(Delta-1)) in L_x^2, uniformly on the slab. Thus its frame
q_trace=eta tau/3 is L6 and has vanishing tensor Green flux. The
identity P(g tau/3)=g(-Box+4)tau/3 identifies it with the original
full tensor kernel by the same Cauchy transposition argument. The B
coefficient and r_tau are evolved, not dropped because they are higher
order. This is a trace contribution, not another tracefree gamma lift.

## 4. Assembly in the actual source-preserving topology

Choose0<sigma<eta<nu-2, fixed finite descendant number N=10, and fixed
cutoffs outside the entire observation's initial causal past. Decompose
the ACTUAL two tracefree initial jets into a, gamma, the complete U+c
integer family, and the leftover r0,r1. Their sum is exactly the
localized actual data, equal to the actual data on the complete initial
causal past of the observation. All upper-localization differences and
commutators are retained; their influence is excluded there by the same
finite-propagation argument. The r0,r1 retain all differences and belong
to z^(4+eta) conormal
classes with the finite ordinary time/x derivatives already proved.
The U+c family includes c. Do not add the old complete Proca c peel.

Evolve each using the same original kernel. The integer family equals
Q_app-D(LQ_app) by the frozen boundary-completion theorem and has the
specified tail continuity. The fully peeled homogeneous remainder is
controlled by the frozen fractional-multiplier/cascade theorem. LC2
and section3 control the remaining a/gamma and full-trace tails via
the already established L6-to-tail bound. Linearity of Cauchy
transposition now identifies the assembled sum with the actual cap on
the observation, and the triangle inequality bounds its tail norm.

For continuity use the paired finite center quadratures of the SAME
completed source K_E,c, with the original radial/heat/cap profiles
unchanged. RD9/RD10 section7 supplies convergence in the weighted
inverse norm, finite extracted coefficient/jet norms and the conormal
remainder norms. Increase that fixed finite collection to include
gamma H_x^8, a H_x^1, the trace H_nu^(9/2) estimate and the inherited
integer/remainder norms. Gaussian center derivatives give continuity
for each such finite collection. Each summand then converges in its
proved tail norm; their finite sum does too. This proves the TD8 tail
condition for THIS source-preserving approximation and topology.

The negative fold uses its prescribed signed time pullback; no equality
of fold values is claimed. Conservation, preparation subtraction P
exactly once, normal Ward root and scalar-Hessian contact Z are kept
in the same actual tensor data. No independent scalar data are reset.

This does not prove compact physical quantum-interaction continuity,
full cap membership in a topology requiring that additional compact
pairing, the physical E/L fold value, the selected surface term, the
complete entropy correction, novelty, or a new physical prediction.
