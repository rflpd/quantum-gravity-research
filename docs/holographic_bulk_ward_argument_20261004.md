# Source Ward Pairing and Bare Surface Charge

October 4, 2026. This extends the actual causal-projector falsifier with a
source-contracted calculation and an evaluated bare EH surface charge.
The [protocol](holographic_bulk_ward_protocol_20261004.md) was frozen in
stages before each comparison. The [independent review](holographic_bulk_ward_review_20261004.md)
derives the current, descendant and charge identities. The unchanged
[bulk-reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md)
is not complete: canonical/SK identification and the interacting ledger
remain necessary.

## Actual Contracted Kernel

Let C2=i Disc G2 be the continued complete fastest Landau TT inverse,
with Lorentzian tensor indices continued along with its invariant.
For any smooth scalar f, product differentiation gives

```text
U^{ab} H[f]_ab = div(U grad f) - (div U).grad f - (tr U)f,
H[f]=nabla nabla f-g f.
```

For a TT integration leg U this is a boundary divergence. It does not
assume L U=0 and therefore remains usable for the actual covariant
kernel that failed the homogeneous-mode test. The scalar equation
(Box-3)f=0 makes H[f] itself TT, but is unnecessary for this integration
by parts. At finite smooth complex regulators no singular products or
coincidence excisions are hidden.

The code uses the actual invariant

```text
Z=r_X r cosh(Y_X-Y)-sqrt(r_X^2-1)sqrt(r^2-1) cosh(t_X-t-i epsilon_g),
n=dZ/sqrt(Z^2-1),
parallel=-d_X d_y Z+(d_X Z)(d_y Z)/(1+Z),
x=(1+Z)/2.
```

All five reconstructed tensor structures are included. The source leg
is the actual regulated boundary scalar
[2r cosh(Y-Ys)-2sqrt(r^2-1)cosh(t-s-i epsilon_f)]^-3. The two physical
discontinuities are formed separately before multiplication. One fixed
external tensor component is integrated; additional local components
check the full implementation and second-leg transversality.

For the finite Rindler slab, sqrt(-g)=r and the contracted integral equals
the sum of all six coordinate-directed fluxes. Both time faces matter.
For the declared Q=:OO: normalization and half-vertex the formal causal
fold is -3G times this boundary flux. Neither that coefficient nor the
Ward identity proves equality with the continued external 3G H[c_f].
The spatial domain is still finite and the regulators have not been removed.

The source leg here is a point-source building block, not a new state
preparation. Linear smooth source integration preserves this finite-domain
identity when justified by the regulator; it does not establish the
unregulated quantum-state dictionary or the canonical join.

## Numerical Evaluation Failure Preserved

Direct SciPy evaluation of the hypergeometric functions at x=5 failed
the Euclidean coefficient comparison: relative error 1.78226e-8 versus
the frozen 1e-9 tolerance. Applying the exact Pfaff transformation where
it maps the argument inside the unit disk reduces that error to
2.31775e-13. The original branch remains executable and recorded.
No physical coefficient, kernel branch or comparison threshold changed.

The continued tensor is also compared with 50-digit evaluation using
numerically differentiated geodesic invariants and the complete radial g.
Trace, finite-difference divergence and the source scalar equation are
separate checks. The source and face integrals are independent quadratures,
not two evaluations of a shared integrated formula.

## Current Convention and Improvement

Use the bulk EH action (R+2)/(16piG), its standard potential
theta^a=(nabla_b h^{ab}-nabla^a tr h)/(16piG), and explicitly define

```text
omega_P(A,B)=delta_B theta(A)-delta_A theta(B),
16piG omega_P^a=P^{abcdef}(A_bc nabla_d B_ef-B_bc nabla_d A_ef).
```

The paper's configuration-space wedge has a factor1/2, which converts
its printed1/(8piG) to this ordered bilinear coefficient. The opposite
ordered definition in [Hollands-Wald 1201.0463v4](https://arxiv.org/pdf/1201.0463v4)
has the opposite current sign; [Iyer-Wald gr-qc/9403028v1](https://arxiv.org/pdf/gr-qc/9403028v1)
uses the order above. These archived primary sources prevent an implicit
sign convention from being mistaken for a physical disagreement.

For TT tensors define

```text
J^a=A^{bc}nabla^a B_bc-B^{bc}nabla^a A_bc,
S^{da}=A^{df}B^a_f-B^{df}A^a_f,
16piG omega_P^a=nabla_d S^{da}-J^a/2.
```

S is antisymmetric. Its divergence improves the raw Green current;
although its net contribution over a closed slab boundary cancels, it
changes an individual slice's edge charges. The implementation compares
all five P-tensor terms against the improvement plus raw current on two
independently differentiated AdS scalar descendants, and checks that
omitting the improvement fails. Conformal fields are separately checked
using the full P tensor, not a TT formula applied outside its domain.

## Descendant Charge

For H[f] on constant-curvature AdS3, covariant differentiation is Codazzi:
nabla_a H_bc=nabla_b H_ac. On (Box-3)f=0 it is TT and L H=H,
not a homogeneous vacuum Einstein solution. For two such descendants,
Codazzi gives div S=J. Hence omega_P=J/(32piG) is an exact divergence.
This is a special source-class identity, not a representation of the
full covariant TT propagator by homogeneous modes.

For h=k H[F], V=-(k/2)grad F and q=Lie_xi F, the fixed-vector charge
`chi_[xi,V](h)=delta_h Q_[xi,V]-i_[xi,V] theta(h)` is

```text
chi_c = -k^2 epsilon_ab c S^{ab}(H[F],H[q])/(64piG),
omega_P(h,Lie_xi h)=d chi_[xi,V](h).
```

The independent review derives this directly from the variation of Q,
and from the improvement tensor. A field-dependent vector convention
must subtract Q_delta_vector to reproduce this fixed-vector result.

In the regular chart p=m=0, g_pm=1/2 and epsilon_pmY=+1/2, with
xi=2pi(p partial_p-m partial_m), the pullback is

```text
chi_Y/G=-(9/2)[F_pp F_mm + F_pY F_mY/4],  k=-3G/sqrt(2).
```

For the fixed real time-reflection-symmetric compact source,
F_mm=F_pp and F_mY=F_pY. These are not conjugate-norm replacements for
individual complex Wightman legs. The increasing-Y charge is negative;
the inner boundary of the oriented exterior slice carries -dY.
Here h is the first source variation in g(lambda)=g0+lambda h+... .
The quoted bilinear charge is O(G), with no lambda^2/2 inserted. It is
not by itself the second derivative or quadratic coefficient of entropy.

## Actual Compact Source Evaluation

With the unchanged compact preparation, weights w and ball radius
a=tan(pi/8) from the metric batch,

```text
F(p,m,Y)=2 Re integral w a^3/[sqrt(1+pm) A(Y)+p C+m conjugate(C)]^3,
A=cosh(Y)(a^2+b^2+eta^2)-2ab sinh(Y),
C=(b^2+eta^2-a^2)/2-i a eta.
```

Differentiating in regular coordinates gives
F_pp=24a^3 integral w Re(C^2)/A^5 and
F_pY=24a^3 integral w Re(C) A_Y/A^5. Direct high-precision differentiation
of the unsimplified source integral checks both, along with time reflection.
Source-grid refinement and separate Y-tail tests check the charge integral.

An independent finite-shell calculation differentiates the actual source
through fourth time order and third spatial order. At t=0 it constructs
H[F], Lie_xi H[F], and every covariant derivative needed by all five
P-tensor terms. Its volume integrand is not defined by differentiating
chi. The four oriented charge faces are integrated separately. The source
and its second time derivative each satisfy the scalar equation, checking
the fourth-time-order input. The numerical current also satisfies the
independently derived Codazzi reduction.

The smooth metric's inner limit agrees with the regular-chart charge.
At the source-free asymptotic boundary the gapped compact preparation
has F=O(r^-3), with bounded time/Y derivatives. Its field components
obey H_tt,H_YY=O(r^-1), H_rr=O(r^-5), H_rY=O(r^-4);
the time derivative has mixed components O(r^-4),O(r^-3).
Raising the indices in S gives chi_Y=O(r^-6). The compact source also
gives exponential Y falloff. Thus no asymptotic contribution remains
for this bare smooth descendant and the fixed bulk potential. The
regulated inner/outer tests check these limits numerically; they do not
justify removing singular causal regulators or adding no counterterms
in the interacting theory.

The review's final uniform-limit addendum makes this bare limit explicit.
Writing M=a^2+b^2+eta^2 and c=Re C, Cauchy-Schwarz gives

```text
D/(r cosh Y) >= M-sqrt(M^2-4a^2 eta^2) >= delta > 0.
```

The source is compact with |eta| bounded away from zero. This bound
controls all fixed-order derivatives used here. After including the
tensor metric factors, |chi_Y| is bounded by C r^-6 sech^6 Y and
|chi_r| by C r^-9 sech^6 Y for r>=2. In regular coordinates near X,
chi is smooth with a uniform sech^6 Y bound; the apparent conversion
factor r/sqrt(r^2-1) for chi_r is radially integrable. Dominated
convergence therefore controls the inner and outer integrals and both
Y edges, not only sampled points. For this smooth bare EH problem,

```text
Omega_P,full-bare = - integral_(X,+dY) chi,
Omega_P,full-bare/G = +1.3557037226122422e-5.
```

The equality is analytic; the decimal inherits the source-charge
quadrature, not an independent numerical integration of the full wedge.
The finite-shell P-current check remains the independent volume test.

## What This Does Not Settle

The bare current and charge are now calculable inputs, not unknown local
functionals. Do not identify their sum or difference with a selected
modular diagram merely by matching printed notation: the current order,
surface orientation, potential and fixed-vector prescription must all
be translated together, with the stress-volume term retained.

Next derive the canonical constraint/junction realization of the
source-contracted SK fold in the same inverse prescription. Use the
known six-face Ward reduction and bare charge as checks. The full
same-order matter/state/counterterm ledger and independent feasibility
decision before adapting the source state remain required. No new
physics, full order-G entropy or unification is claimed.

## Direct-Exchange Route Assessment

The review also challenges a proposed alternative: first evaluate the
Euclidean two-vertex scalar-annihilation exchange and then continue its
boundary answer. For disjoint smooth boundary source supports, the
radial-cutoff Ward pairing supports the off-diagonal distribution
integral H[f1].H[f2]=4pi/|b1-b2|^6. With both half-vertices and the fixed
K_Q, the corresponding conditional topology coefficient is 9G/8 for Q,
or 9G/16 for unit T2. This is not a fitted or numerically reproduced
diagram here. The iterated non-L2 inverse pairing still needs a common
cutoff/extension proof. A point-source integral is not absolutely
convergent: its leading shrinking-boundary profile has zero signed
moment but a logarithmically divergent absolute integral. Preserve
smearing and the integration prescription before taking point-source limits.

More importantly, continuing the complete unsplit Euclidean exchange
does NOT select Figure 4(a). The paper splits its vertex regions into
four pieces before continuation; its region-labelled T2 gives Figure
4(a), whereas other pieces give other contour placements. This T2
label is unrelated to the notation T2=Q/sqrt(2) for the unit operator.
The initial suggestion that the unsplit coefficient alone could settle
the selected diagram is rejected. A direct contour alternative must
retain these vertex-region labels, discontinuity signs and boundary
terms. A pure separated power would concern a topology's normalization,
not by itself the full composite anomalous dimension or an entropy.

Next qualify the disjoint-smeared exchange as a scheme-specific control,
then retain the actual selected contour region in its continuation,
using the six-face Ward calculation and bare current/charge as unfitted
checks. The canonical constraint/junction route remains another option,
not a gate already passed by the Euclidean shortcut.
