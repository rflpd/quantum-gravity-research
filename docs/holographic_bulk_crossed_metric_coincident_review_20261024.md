**Independent coincident-source analytic review — 2026-10-24**

**Accept the displayed expansion, homogeneous coefficient, same-point stress,
and finite gauge relation, with their stated coefficients and signs.** The
expansion holds in every fixed finite derivative norm on compact subsets
of the open bulk. Both finite representatives solve the full sourced
Einstein equation. This identifies the subtraction required to obtain a
finite local limit of this particular separated metric family. **It does
not identify the physical composite-operator subtraction, an admissible
global gauge transformation, or a common regulated covariance.** The
parent's qualification on physical identification is correct.

The required inputs were read in full: the
[coincident argument](holographic_bulk_crossed_metric_coincident_argument_20261024.md),
[full metric argument](holographic_bulk_crossed_metric_argument_20261024.md),
and [crossed-trace exchange review](holographic_bulk_crossed_trace_exchange_review_20261024.md).
The completed [full metric review](holographic_bulk_crossed_metric_review_20261024.md),
[modular gate](holographic_bulk_crossed_metric_modular_gate_20261024.md),
canonical two-stress review, compact-source protocol, radial action audit,
and fixed-regulator TT-domain review provide the relevant existing limits
of physical acceptance. Only this review is written. The checks below are
analytic derivations. No parent code was run, and no new numerical
production, source quadrature, literature search, external contact, or
goal change was performed.

**1. An exact rearrangement proves the expansion and its remainder.**

Use G=1, unit-radius H3, g=z^(-2)(dz^2+dx^2+dy^2), R>0, and endpoints
b=(-R/2,0), c=(R/2,0). A squared one-form means its symmetric tensor
square; differentials act on the bulk coordinates at fixed R. Set

```text
D=z^2+x^2+y^2,
P_R=D_b D_c=(D+R^2/4)^2-R^2 x^2,
p_R=z/sqrt(P_R),
eta_R=atanh[R x/(D+R^2/4)],
f=z/D,                         q=x/D.
```

Then A=(R p_R)^(-2), dA=-2A dlog p_R, and C=1/(2 pi R^3).
Substitution into the exact separated Poincare metric gives

```text
h_R = (6/R) [(dp_R)^2/(1+R p_R) - (d(eta_R/R))^2].
```

In particular the square root in the original radial coefficient uses
R>0. With a signed separation parameter the corresponding Laurent terms
involve its absolute value; the metric is invariant under exchanging b,c.

The two elementary even expansions are

```text
p_R = f+R^2 p_2+O(R^4),      p_2=f[q^2/2-1/(4D)],
eta_R/R = q+R^2 e_2+O(R^4),  e_2=q^3/3-q/(4D).
```

They immediately give

```text
h_R = K/R+h_fin+O(R),
K = 6[(df)^2-(dq)^2],
h_fin = -6 f (df)^2 = -6 f^3(dlog f)^2.
```

The eta term has no constant term: it is -6(dq)^2/R+O(R).
The constant -6 f(df)^2 comes entirely from expanding (1+R p_R)^(-1)
in the radial term. Thus neither its sign nor its normalization is fitted.
For additional precision, with alpha odot beta denoting the symmetrized
tensor product, the next coefficient is

```text
h_R = K/R+h_fin
      +6R[f^2(df)^2+2 df odot dp_2-2 dq odot de_2]+O(R^2).
```

Here is the requisite uniformity statement. For any compact U contained
in {z>0} and any fixed nonnegative integer m, the denominators above stay
bounded away from zero on a neighborhood of U for sufficiently small R.
The atanh argument stays uniformly away from +/-1. Both p_R and eta_R/R
extend smoothly, indeed analytically in R, through R=0 there. Taylor
remainders and their bulk derivatives are therefore bounded uniformly:

```text
||h_R-K/R-h_fin||_(C^m(U)) <= C_(U,m) R.
```

Coordinate and geometric derivative norms are equivalent on U. This is
stronger than a pointwise component limit and permits applying the local
second-order Einstein operator. It supplies no boundary-weighted or global
integrable bound. The constants depend on U and need not remain bounded
as U approaches the insertion.

The canonical stress is also smooth and even in R on these compacts:

```text
F_R=B_b B_c=p_R^3/(2 pi),
S_bc=S_bb+O_(C^m(U))(R^2),
tau_bc=(9/4)R^2 p_R^2 F_R=9R^2 p_R^5/(8 pi).
```

The vanishing compact-interior trace is explicitly nonuniform. At the
moving point (z,x,y)=(R/2,0,0), p_R=1/R and
tau_bc=9/(8 pi R^3), while Rf=2. The small-R expansion on a fixed U does
not apply to that boundary layer. No singular integral or source limit
may be interchanged on the basis of the compact estimate alone.

**2. K is homogeneous, with the stated radial gauge and boundary stress.**

The inversion (z',x',y')=(z,x,y)/D is an isometry of the open H3 metric.
In these coordinates f=z', q=x', and

```text
K=6(dz'^2-dx'^2),
xi=(3/2)z'^3 partial_z',
Lie_xi g=6 dz'^2-3 dx'^2-3 dy'^2,
t=3(dy'^2-dx'^2),
K=Lie_xi g+t.
```

All signs in the proposed identity are correct. Diffeomorphism invariance
of the background equation implies E[Lie_xi g]=0. Independently, t is
traceless and divergence-free, and direct covariant differentiation gives
Box t=-2t. With the present Einstein convention,
E[t]=-(Box+2)t/2=0 on TT tensors. Hence E[K]=0 as a full interior tensor
equation. K itself need not be TT: in primed coordinates tr K=0 but
div K=-6z' dz'. Homogeneity is not a claim that it belongs to the old TT
inverse's Hilbert domain.

With the active convention h -> h+Lie_v g, applying v=-xi to K leaves
t. This t is already in linear FG gauge, with constant traceless
g_(2)=diag(-3,3) in the x',y' directions. It carries a nonzero separated
boundary stress in the fixed boundary frame. The local gauge character of
three-dimensional vacuum perturbations does not make that stress an
admissible zero mode of the boundary problem.

There is a direct check against the already accepted Ward normalization.
For w=x+i y away from the insertion, the separated response gives

```text
T(w)[h_R] = (3/(8R)) / (w^2-R^2/4)^2
          = 3/(8R w^4)+O(R).
```

Thus the homogeneous 1/R sector has a nonzero boundary response. For a
unit splitting direction n, q is replaced by q_n=(n dot (x,y))/D and
K_n=6[(df)^2-(dq_n)^2]. Its FG stress rotates as a spin-two tensor.
The finite coefficient h_fin is independent of n for these centered,
straight splittings. Neither fact chooses how a physical composite is
to be defined. In particular subtracting K/R at finite R adds midpoint
boundary data to a solution originally defined with insertions at b,c;
it is not a change preserving the original separated boundary problem.

**3. The same-point source and both finite Einstein equations follow exactly.**

Let F=B_0^2=f^3/(2 pi) and l=dlog f. Since f becomes z' under the
isometry, or directly using the Poincare connection,

```text
|l|_g^2=1,                 Hess log f=-g+l^2,
Hess F=12F l^2-3Fg,        Box F=3F,
H[F]=Hess F-gF=12F l^2-4Fg.
```

For B_0=f^(3/2)/sqrt(2 pi), dB_0=(3/2)B_0 l and
|grad B_0|^2=(9/4)F. The minimally coupled stress, including m^2=-3/4,
therefore is

```text
S_bb=(9/4)F l^2-(3/4)Fg=(3/16)H[F].
```

H[F] is TT: its trace is Box F-3F=0, and Ric=-2g gives
div Hess F=d Box F-2dF=dF, so div H[F]=0. This is a local tensor
statement, not a global domain theorem for this singular Poisson source.

For the full Einstein operator, the conformal identity and gauge identity
give an especially short independent check:

```text
E[2 psi g]=-Hess psi+g(Box psi-2psi),
E[Hess F]=0,
E[Fg]=-(1/2)H[F],
E[H[F]]=(1/2)H[F].
```

Consequently

```text
h_TT=3 pi H[F],
E[h_TT]=(3 pi/2)H[F]=8 pi S_bb,
h_fin-h_TT=-4 pi Hess F=Lie_chi g,
chi_a=-2 pi partial_a F,    chi=-2 pi grad F,
E[h_fin]=8 pi S_bb.
```

These are identities of the full Einstein equation, not only its trace.
For a simple component check in primed coordinates,

```text
h_fin=-6z' dz'^2,
h_TT=12z' dz'^2-6z'(dx'^2+dy'^2),
chi=-3z'^4 partial_z',
Lie_chi g=-18z' dz'^2+6z'(dx'^2+dy'^2).
```

There is no coefficient correction. One sign convention must stay explicit:
because h_fin-h_TT=Lie_chi g, the active gauge conversion from h_fin to
h_TT uses **-chi**, not chi. Similarly removing the radial part of K uses
-xi. The frozen identities themselves already have the correct signs.

**4. Neither displayed gauge vector is an admissible global small gauge
transformation for the unmodified source problem.**

The original insertion is mapped to infinity by inversion. The invariant
norms and the original-coordinate axial components make the obstruction
explicit:

```text
|xi|_g=(3/2)f^2,             |chi|_g=3f^3,
at x=y=0:
  xi^z=-3/(2z),             chi^z=3/z^2.
```

Both diverge at the insertion. Away from that point, as z tends to zero
with (x,y) fixed and nonzero, the vectors vanish; that patchwise behavior
does not establish a globally allowed source-preserving gauge. They are
smooth gauge generators on the open bulk, but neither extends as the
required regular, source-preserving boundary gauge without additional
boundary/source prescriptions. A punctured-domain extension would have
to retain the resulting puncture fluxes explicitly.

In particular, conservation does not erase their effect on a finite
pairing. For any smooth finite region Omega contained in the open bulk,

```text
integral_Omega S_bb:Lie_chi g
  =2 integral_boundary n_a S_bb^ab chi_b.
```

There is a useful exact diagnostic in this example:

```text
S_bb:h_fin=-18 pi F^2,
S_bb:h_TT=54 pi F^2,
S_bb:(h_fin-h_TT)=-72 pi F^2.
```

Indeed S_bb^ab l_b=(3/2)F l^a, chi_b=-6 pi F l_b, and
div(F^2 l)=4F^2. Thus the difference integrates to the boundary form
-18 pi integral_boundary F^2 n.l=-72 pi integral_Omega F^2.
The locally gauge-related finite fields do not give equal bare stress
pairings. This is not a new physical sign or entropy claim; the completed
action, its source variations and its surface terms must determine the
appropriate gauge-invariant quantity.

The earlier complete-H3 L2 uniqueness theorem cannot remove this issue.
In primed coordinates F=z'^3/(2 pi), so F, H[F], and the homogeneous
sector fail the required global integrability. Their pointwise TT or
homogeneous identities do not imply membership in that operator domain.

**5. The scalar inverse warning survives, and the composite prescription
is still unselected.**

The separated scalar identity from the trace review is
G3 tau_bc=F_R/4. At fixed interior X it tends to F/4 as R tends to zero,
although tau_bc tends to zero on every compact. At exact coincidence,
tau_bb=0 and the specified inverse gives G3 tau_bb=0. This is an explicit
failure of interchanging the limit and the full-space inverse; the
separated bounds are not uniform at the boundary layer.

Also distinguish a homogeneous *scalar trace* solution from a vacuum
metric. Although (Box-3)F=0, the conformal field satisfies

```text
E[-2 pi Fg]=pi H[F],
```

which is nonzero. Keeping this scalar piece requires changing the tensor
piece as well to recover the same S_bb. The new full-metric limit does
precisely allow such tensor and gauge compensation. It does not authorize
adding -pi F to the old scalar inverse while leaving the old tensor
response unchanged.

The exact accomplishment is a metric-family statement:

```text
h_R-K/R -> h_fin in C^m on interior compacts,
h_fin is locally gauge-related to the known h_TT for S_bb.
```

For this family, removing K/R is necessary for such a finite limit and
its coefficient is fixed. But the interior equation does not select
finite homogeneous additions, a global gauge extension, or a
distributional boundary completion of the subtraction. A physical
definition of the interacting local Q must match those data using its
operator/source prescription. Generalized-free normal ordering alone
does not establish this matching. No quartic coupling or counterterm is
introduced by this review.

The original opposite-cap preparation also has a positive lower bound on
|b-c|. Coalescing these external labels is an auxiliary analytic test,
not a limit within that fixed source-pair support. Smearing, closing the
preparation gap, and defining coincident same-cap insertions require
their own common-regulator estimates. Pointwise S_bc -> S_bb does not
identify the crossed Wick topology with the single-Q mean diagram or
alter its combinatorial factors. In particular the correlated average
integral J_-(b)J_+(c) S_bc(X)S_bc(Y) cannot be replaced by a product of
independently averaged stresses.

**6. The remaining action, source and covariance gates are concrete.**

1. **Common inverse and boundary domain.** Derive this response, with its
   allowed homogeneous/gauge data at the insertions, from the same
   quadratic EH/GHY/counterterm action and canonical -h:S/2 vertex that
   define h[T]=(1/2)D_reg T. The existing radial Hessian fixes the local
   normalization; it does not supply this global extension. Demonstrate
   reciprocity on a common source/window/domain at both vertices or keep
   the compensating exterior and boundary forms. Pairing a full-H3
   response over z>=epsilon is not a symmetric two-vertex cutoff or a
   finite-wall inverse. The trace review already proves that such a
   regulator change can leave a finite difference; no sign or cancellation
   for the full tensor difference is inferred here.
2. **Composite and preparation-source matching.** Specify the interacting
   Q, its normalization and mixing, and the original capped/heat-regulated
   source functional. Derive whether its metric/source/operator
   variations select precisely K/R and the finite gauge representative.
   Include distributional Ward contacts at the insertion and the
   direction-dependent stress subtraction. Fixed leading boundary metric
   away from the insertion is insufficient. The metric dependence of
   normals, cap/reference data and source measure must be included where
   the chosen preparation requires it.
3. **A common weak limit and completed same-order action.** State and
   justify the order or joint scaling of R, the radial cutoff, and the
   preparation regulators. Control the bulk pairings and all EH/GHY,
   source/operator, boundary and corner terms under that prescription,
   including the xi/chi fluxes. Keep line/self-energy, seagull and
   composite contacts and the other same-order sectors until their
   completed cancellations are shown. Neither the 1/R local subtraction
   nor the earlier finite-pairing constant supplies these missing terms.
4. **Original modular volume and actual surface.** Retain the original
   contour placements, branch weights, source signs and normalization,
   same-cap terms, and causal tensor boundary values. Establish the
   selected mixed correlators and their gravitational symplectic volume
   together with the actual surface contribution. In a sourced gauge
   conversion the stress-volume term accompanies the surface charge and
   cannot be dropped. The new coincident identity does not perform the
   selected mean-channel diagram assignment, the SK continuation, or the
   full entropy sum established as open in the existing modular gate.

These are the remaining physical identifications, not a request to repeat
the already accepted local metric construction, finite-pairing analysis,
or fixed-regulator TT-domain work.

**7. Evidence and finite disposition.**

The parent [coincident receipt](../data/derived/holographic-bulk-crossed-metric-coincident-v1/report.json)
was read after completion, without running its scripts. It records all
seven gates passing, with

```text
maximum homogeneous residual             3.477098307784245e-14
maximum finite mean-equation error        7.119652323889158e-15
maximum finest finite-limit error         2.1306858835467613e-5
maximum 50/80-digit difference            2.475817643499468e-41
```

The finest comparison is at R=1e-5. These are three-point numerical
diagnostics and parent symbolic evidence. They support the formulas but
do not prove the derivative-uniform estimate, the boundary extension,
or any regulator interchange. The analytic derivations above supply the
compact-interior statements independently. The preceding full metric's
fourteen passing gates and independent finite-pairing acceptance concern
that separate problem; they are not a proof of this coincident limit.
The saved receipt correctly marks physical composite identification,
common-regulator removal, modular volume-and-surface completion and
independent bulk entropy completion as false. Its script/artifact hashes
were not independently replayed or exhaustively audited here.

Hashes of the required inputs and receipt actually read are

```text
coincident argument
  1e16b6c654ead6ea6cbb6cc4f1abe8114e575e8719dd552274e188fb18badb12
full metric argument
  ff4b62ccdcb49aca456cc037c0200e2ee870c60ba394c81e4e21c19b00c8fc71
crossed-trace exchange review
  2283e7098c3ea347c206e3c1dd18f752c0b6c6148831faaef28f763b3a3ce672
coincident report.json
  e4486d8719d6ef2d0257a9cdb784c175c88f8ee1b13878f5db8b00883c51faa2
```

The accepted claims are finite: the explicit C^m compact-interior Laurent
expansion; E[K]=0 with its nonzero boundary stress and stated gauge split;
the canonical S_bb=(3/16)H[F]; both full sourced Einstein equations; and
the exact local gauge difference. No displayed coefficient needs
correction. The necessary qualifications are the active-conversion sign
(-chi), singularity of both boundary gauge vectors, and the distinction
between a fixed metric-family subtraction and a physical composite
prescription. The bounded analytic gate passes with those qualifications;
the broader strategy and original physical observable remain outside
this acceptance.
