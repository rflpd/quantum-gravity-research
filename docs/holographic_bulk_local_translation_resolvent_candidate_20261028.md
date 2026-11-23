# Local translation flows and replica coefficient secants

2026-10-28. Parent candidate under independent domain challenge. This
uses the FULL completed source and Euclidean inverse before localization.
The original radial joins, same-center weights, C0 and minimal action are
unchanged. It aims at the finite local RD9--10 coefficient topology, not
the physical E/L kernel or final entropy correction.

## LT1. A common local gap and smooth source coefficients

Fix a compact initial causal past containing the entire bounded physical
observation wedge, with positive horizontal/upper margin. The445 review
shows the actual common-cut source intersections escape to infinity as
n tends to1. On a fixed compact neighborhood of that past's lower boundary,
there is therefore a uniform smaller source-free strip/collar for nearby n.
Choose several nested horizontal patches and heights entirely inside it.
The actual preparation tensor vanishes there; it is still kept in the
FULL global source and inverse.

In the larger local strip L_n=C sqrt(U)G_D F_n after the actual isometry
transport has no local scalar source. Its original image representation
has observation/source separation uniformly for nearby n. Differentiating
the separated kernel to any FIXED finite order, with the normalized-source
Gaussian/slab secant and the smooth isometry on this compact patch, gives
strong parameter secants for all such local ordinary tangential and
conormal derivatives of L_n/U^(3/2). The boundary-odd flat potential
therefore has the harmonic series

```text
L_n=U^(3/2)[l_n-U^2 Delta_X l_n/6+O(U^4)],
```

with arbitrarily many specified finite tangential/conormal remainder
bounds and strong replica secants. The same statement follows by odd
reflection of the harmonic potential in this SOURCE-FREE lower collar;
it is not an odd smooth extension of the nonzero source through its bottom.
No infinite derivative of the radial source is used.

The local complete tensor K_E,n=-T_n equals the minimal stress, with frame
order U^3 and the trace cancellation at order U^3. Its source coefficients
A_n and B_n in IR2/RD2 have strong local secants in every prescribed finite
tangential norm. The actual trace source starts at U^5. These are statements
on nested COMPACT patches, not restoration of the failed whole-x gap.

## LT2. Test ordinary derivatives by a supported translation flow

For one boundary direction X_i choose V=chi(X)chi_U(U)partial_Xi,
with support in the larger local gap and V=partial_Xi on the smaller
patch/collar. chi_U is one near U=0, vanishes above the larger fixed
collar, and has its transition at positive U. The vector has NO normal
component. Let Phi_h be its flow for small h, extended by identity outside
that patch. It preserves U exactly, is a global boundary-preserving
diffeomorphism of H3, and has uniformly bounded geometric pullback/frame
coefficients and every required finite derivative. Its horizontal boundary
motion need not be an H3 isometry.

Use covariant tensors and the fixed weighted spaces

```text
X_w^1={J: J and wJ in H1(g1)},
Y_w^3={M: M and wM in H3(g1)}, w=U^-alpha, 0<=alpha<1.
```

Phi_h preserves w; its tensor pullbacks and inverses are uniformly bounded
on both spaces. This follows from bounded frame matrices, bounded finite
geometric derivatives and a bounded positive volume ratio. At the lower
boundary the frame matrix is simply DPhi_h because U is fixed; the
normal/horizontal mixing from the upper cutoff is away from U=0.

For the full fixed auxiliary operator P_0=-Box_tensor-2+2g tr define

```text
P_h=Phi_h^* P_0 (Phi_h^-1)^*,
R_h=Phi_h^* P_0^-1 (Phi_h^-1)^*.                       (LT1)
```

The complete-H3 domain is transported, not replaced by a new boundary
condition. The inherited weighted estimate implies R_h:X_w^1->Y_w^3
uniformly bounded. P_h:Y_w^3->X_w^1 is bounded, and its explicit
second-order coefficients depend smoothly on h in operator norm, to
every fixed finite order. Their derivatives require only finitely many
derivatives of the smooth flow. In an orthonormal frame they multiply
at most two geometric derivatives; multiplication bounds through one
further derivative give the stated operator norm. Weight conjugation
adds bounded drift/zeroth-order terms since d log w is bounded.

One does NOT differentiate the pullback as a bounded operator on H3.
Instead the resolvent identity and the bounded inverse give

```text
partial_h R_h=-R_h (partial_h P_h) R_h,               (LT2)
```

in L(X_w^1,Y_w^3), with higher h derivatives obtained by finite products.
This is why the possibly unbounded ordinary translation generator causes
no loss in the solution estimate. The fixed spaces/domains in LT1 must
be checked through the conjugation and norm equivalence, not assumed.

## LT3. Local source derivatives suffice for the global inverse argument

Let J_n=2kappa(K_E,n-g tr K_E,n), so P_0 M_n=J_n. The437 theorem gives
J_n's strong global secant in X_w^1 for every fixed alpha<1. Set
J_n,h=Phi_h^*J_n. The derivatives with respect to h are supported where
V or its derivatives are nonzero, which lies in the common local gap.
There LT1's scalar/stress estimates supply every needed finite ordinary
tangential derivative and its strong replica secant. The frame order U^3
is preserved by the tensor Lie terms and is integrable in X_w^1 for
alpha<1. The upper transition occurs at positive U and is smooth.

Thus h->J_n,h is smooth into X_w^1 and its mixed replica secants converge
in each fixed finite h-derivative norm. The globally rough source is
unchanged outside the flow support. Curved images of its radial joins
are never differentiated by V. This avoids requiring new smoothness of
the source-adapted global metric or of tau at those joins.

Now Phi_h^*M_n=R_h J_n,h. LT2 and the strong source secants give all
finite mixed h derivatives and replica secants in Y_w^3. On the smaller
patch Phi_h is literal translation with constant Jacobian, so these ARE
the ordinary partial_Xi derivatives of the actual tensor components.
For mixed tangential derivatives use a finite composition of such flows,
all literal translations on one still smaller patch, and the multivariate
resolvent identity. No claim about an infinite derivative series is made.

## LT4. From the local Sobolev secant to finite conormal derivatives

Use the COMPLETE source and its summed Euclidean inverse, as in the LC4
initial-data construction. The individual sharp banks do not acquire
unlimited ordinary derivatives across their interface from this argument.
For alpha=1-epsilon, 0<epsilon<1, the local result of LT3 gives, with
q_n=U^2 M_n in Poincare frame components,

```text
partial_X^beta q_n in U^(2-epsilon) H_b^3,
dmu_b=dU/U d2X,
```

and strong replica secants in the same norm, after an arbitrary FIXED
finite number of ordinary tangential derivatives. Frame covariant
derivatives control D_U=U partial_U; the bounded connection coefficients
and the factor U^2 only change fixed lower-order combinations. Thus this
is the needed initial conormal control, not ordinary unweighted H3 at U=0.

On the smaller source-free patch, the exact tensor equation has Euler
part -D_U^2+2D_U+C, first tangential couplings U B^i partial_i, and
second tangential terms U^2 Delta_X. Its source has LT1's arbitrary finite
conormal regularity and parameter secants. Solve that equation for D_U^2 q.
Differentiating it a finite number of times in D_U inductively supplies
every required finite conormal order, using higher finite ordinary
tangential orders already provided by LT3. Each coefficient is fixed and
the source-free local equation is valid before and after the secant limit.
Nested patch cutoffs carry their explicit lower-order commutators; they
do not invoke higher smoothness at the distant radial source joins.

## LT5. Bounded local Euler extraction and the actual coefficient tangent

Apply the existing RD4 Euler/Hardy operators on a fixed lower collar with
fixed upper endpoint U_*, and nested compact horizontal patches. All
initial weighted solution norms, forcing coefficients and their finite
derivatives now have strong parameter secants by LT1--4. The Hardy maps,
finite-U_* trace and extracted fast-root residues are bounded linear maps
on these fixed spaces. The finite bootstrap therefore gives the actual
local RD9 coefficients and their first replica derivatives, with

```text
r_n in U^(4+eta) H_b^k H_X^m,
r_tau,n in U^(5+eta) H_b^k H_X^m,
0<eta<sqrt(5)-2,
```

and strong secants in those norms, for every chosen finite k,m needed by
the later construction. The coefficient inputs A_n,B_n are nonlinear in
l_n, but already have their strong derivatives by the local product rule.
This does not treat them as adjustable independent coefficients.

The whole-space source is conserved in the fixed common geometry, so
the complete inverse obeys the same harmonic Ward identity. Extract it
only AFTER the justified expansion. It removes div(a)'s mixed logarithm
and gives the same relations between t,v,gamma as RD7, at finite n and
in its derivative. No reflection parity is needed for these local
equations. The actual generalized GL2--5 Wick ledger is therefore the
appropriate initial ledger on this patch, with BOTH ordinary first jets.

Taking the y=0 trace costs one additional ordinary y derivative, available
by the preceding finite-order argument. Multiply coefficient functions
and conormal remainders by fixed smooth horizontal and upper cutoffs
supported inside the larger local region and equal to one around the
entire initial causal past. Their compact x norms and strong secants give
the finite Sobolev/conormal data required by the scalar two-jet lifts.
The trace graph conditions H_nu^(9/2) x H_nu^(7/2) follow from the
fast-root/annular estimates already proved for those data, not from
unweighted Sobolev regularity alone.

## LT6. Local reconstruction and an essential cutoff qualification

Coefficient localization must be performed in a COMPATIBLE decomposition.
For example cutting actual chiral value/velocity separately by chi(x)
would change the relation (a1,b1)=(partial_x b0,partial_x a0) by terms
chi'(b0,a0) of order U^2. Those terms cannot be silently assigned to a
global U^(4+eta) remainder. Instead extend the local chiral VALUE
coefficients with fixed cutoffs, use the dependent velocities of that
extended chiral lift, and keep the resulting difference from the actual
data outside the observation's initial causal past. Apply the same
principle to constrained scalar-Hessian jets and the integer ledger.

Concretely, form auxiliary initial data as the sum of the extended exact
peel jets and the localized HIGH-ORDER residual jets extracted before
localization. It equals the actual pair on an open neighborhood of the
entire relevant causal past. All other data differences and all induced
equation/constraint commutators are retained outside that neighborhood.
Finite propagation of the SAME admitted complete reflecting tensor kernel
identifies its evolution with the actual cap on the observation. One must
not first project pieces by nonlocal constraints or truncate the Euclidean
source. This step relies on the admitted original local reflecting kernel;
it does not construct the physical constrained gravitational covariance.

If the unrestricted integer-profile audit supplies its required full
initial-data range, combine its retained forcing with the two chiral data,
the two-scalar-data gamma and trace lifts, and the matched peeled remainder.
Their fixed finite norm bounds then apply to parameter secants as well as
values. That would identify the actual local Lorentzian cap derivative in
the inherited value/tail pairing domain. The integer-family range and all
other cited domain hypotheses must be checked before making this conclusion.
Ordered quantum attachment, physical sewing, E/L and entropy remain open.
