# Rough original source and actual multi-seam sewing

2026-10-30. Sole new file; no agents. Started10:32:43UTC,49%.
Deadline10:45UTC. FINAL mathematical acceptance at the scope below.
Question: extension of the FULL quadratic inverse identity, not positivity
of the original metric observable or identification of its physical state.

## RS1. The actual trace domain must be a quotient

Use the actual smooth n=2 cover, full symmetric tensor bundle, common
geometric frames and the inherited proper H1 domain V. Let Sigma be the
union of the ORIGINAL sewn faces, with the actual cell matching. Define
V_D as the closed subspace with zero traces on those faces and B=V/V_D.
Use the quotient H1 norm, equivalently the quotient norm of the coercive
P0 form a. This automatically retains RT/corner compatibility. It is not
an unrestricted product of H1/2 face spaces, nor an assumed bounded
discontinuous partial permutation. The smooth-cover form-domain theorem
identifies the sewn V only for the correct original cells and frames.

The a-orthogonal minimizer E:B->V is bounded, E y is P0-harmonic inside
each open cell, and Lambda:B->B* defined by a(Ey,Ez) is a coercive
isomorphism. V_D is coercive by restriction of the COMPLETE form. No
individual side DtN positivity or independent RT boundary parameter is
needed. For sources in V*, the familiar variational identity holds on
these spaces: G=G_D+E Lambda^-1 E^t, G=P0^-1.

## RS2. Compact separated singular sources induce a bounded face dual

Assume the geometric review proves dist(C,Sigma)>0 for the entire compact
critical image. Choose compact A containing the singular source support,
strictly inside the cells. For 1<s<2 let f_s in H^-s be supported in A;
let f_r in V*. Local interior elliptic estimates and E:B->H1 give
 ||chi E y||_Hs <= C ||E y||_H1 <= C ||y||_B,
where chi=1 near A and is supported away from Sigma. In fact any finite
interior Sobolev order is available. Consequently
 |<f_s,E y>| <= C ||f_s||_H^-s ||y||_B,
and E^t f_s belongs to B*. Together with the ordinary E^t f_r this
defines b=E^t(f_s+f_r), with no classical trace of a rough bulk sample.

If f_s,m have support in one fixed separated compact set and converge
in H^-s, and f_r,m converge in V*, then b_m->b strongly in B*. Hence
<b_m,Lambda^-1 b_m> converges as a COMPLEX BILINEAR form. The estimate
controls the complete noncompact seam through its quotient norm; local
smoothness alone without E's global bound would not suffice.

## RS3. A proper Dirichlet response without assuming the source is H^-1

For f_s as above, G f_s lies in H^(2-s), hence L2, by the admitted
complete resolvent scale. Choose chi=1 near supp f_s, compactly supported
strictly inside the cells. Off that support, interior elliptic estimates
make G f_s smooth with local norms bounded by ||f_s||_H^-s. Set
 c=[P0,chi]G f_s in L2, supported in a regular compact annulus,
 u_D=chi G f_s-G_D c.
Here G_D c is the ordinary coercive zero-trace variational inverse.
Then P0 u_D=f_s inside the cells. This constructs an L2 Dirichlet response
independently of the desired quadratic identity; its singular part is
strictly interior and its remaining part lies in V_D. No global H1
membership of u_D or G f_s is claimed.

For smooth f_s,m supported in the same separated compact set, this formula
agrees with the usual G_D f_s,m by coercive uniqueness. The commutators
converge in L2 when f_s,m->f_s in H^-s, so u_D,m->u_D in L2 and strongly
in H1 off a fixed compact neighborhood of the singular support.
The smooth variational identity therefore passes to
 G f_s=u_D+E Lambda^-1 E^t f_s.
Adding f_r in V* uses its ordinary variational inverse. In this statement
the restriction of f_r to V_D is taken as a functional: a possible seam
distribution is not silently discarded by restricting only to open cells.

## RS4. The full bilinear source identity and its convergence class

Use J=Pi_tf+i sqrt(2)Pi_tr and f=sqrt(kappa)J^t K. The original half
vertex is <K,h>/2=<f,psi>; D_H=4kappa J G J^t. The maps J commute with
the form, geometric restriction and the actual tensor frame transports.
For smooth source approximants the exact identity is
 <f,G f>=<f,G_D f>+<E^t f,Lambda^-1 E^t f>.
Use the already admitted coherent FULL-source approximation class for K,
with compact singular supports kept inside the cells, and H^-1 convergence
of its exterior. RS2 proves convergence of the face term in the actual
trace dual; the established global full pairing proves convergence of
the left side. Hence the ACTUAL Dirichlet terms converge to their
difference, independently within this class. This is a limit of the
original Dirichlet Green pairings, not a replacement boundary subtraction.

Equivalently G-G_D=E Lambda^-1 E^t is smoothing on compact interior
singular supports: both Poisson factors gain arbitrary interior regularity.
It changes none of the local full trace/tensor cancellation. The result
does not assert convergence of independently regulated positive sectors.

## RS5. The SAME whole-source heat regulator does pass

Put f_e=exp(-e^2 P0/2)f, using the full complete-cover tensor operator.
It is L2 for fixed e>0, and
 <f_e,G f_e>=<f,G exp(-e^2 P0)f>.
This is exactly the previously admitted common full heat cutoff, not
two independently regulated trace/tensor or cell kernels.

For f_s choose chi=1 on a neighborhood of its support and supported
strictly inside the cells. Then chi exp(-tP0)f_s->f_s in H^-s.
The complementary piece obeys, for suitable finite N and c>0,
 ||(1-chi)exp(-tP0)f_s||_H^-1
 <=C t^-N exp(-c/t)||f_s||_H^-s ->0.
To justify this global estimate, pair the compact distribution with the
short-time Laplace-type kernel and enough source derivatives to control
H^s. On the separated target support all these derivatives have Gaussian
bounds. Their squared target integral is finite; hyperbolic volume growth
is dominated by the Gaussian. This gives an L2 bound, hence H^-1.
For f_r, heat smoothing converges directly in H^-1. RS2 now proves
E^t f_e->b strongly in B*. Applying the ordinary inverse identity at
each e and taking the known full pairing limit yields the same Dirichlet
limit as RS4 and the face value <b,Lambda^-1 b>.

No assertion about an independently chosen cell Dirichlet heat cutoff
is needed or licensed. With Q=<K,D_H K>=4<f,Gf>, the quadratic identity
gives the normalized fixed LINEAR-vertex exponent Q/8. A finite value
of this complex bilinear exponent does not construct a positive Gaussian
observable for the complete K, which need not be H^-1.

## RS6. Canonical contact and the precise RT trace limitation

The inherited phase completion is still required:
 Z[j,l]=exp{(j+iS^t l)^t D(j+iS^t l)/2+l^t A l/2}.
It supplies A delta-S D S^t exactly once; configuration differentiation
does not supply the first term. Keep matched full-face generator phases
paired with opposite outward signs before limits. On a partial face keep
CM7's edge one-form and the original joint/reference. The present theorem
does not evaluate or discard them, or add an independent edge field.

B alone has no continuous RT line trace. On a compact RT segment choose
a smooth tangential cutoff and a normal radial function equal1 for
r<=e^2, log(e/r)/|log e| for e^2<r<e, and0 for r>=e, smoothing joins.
Its global H1 norm tends to zero (normal gradient energy O(1/|log e|)),
but its RT value is the fixed cutoff. Its matched traces belong to B and
their quotient norms tend to zero. Thus an isolated CM7 edge evaluation
cannot be extended using B alone. A combined regulated edge/joint limit
or smoother actual observation may still exist; this is not a no-go for
that combination or for a smoother source-induced mean.

## RS7. Parent candidate receipts and exact application

Read parent RS1--RS5 completely, SHA256
1d7bb6c69996d65d294a5ecef7d76f66bc97e1dc8fac3556a2cfedd51e111c05.
ACCEPT the trace quotient, induced B* functional, independent Dirichlet
construction and extended inverse/bilinear identity, including its WHOLE
source heat regulator. Its multiple chi_i must vanish near the other
cell sources, as their cell supports ensure. The singular response is
L2; its off-support cutoff is globally H2 by the compact commutator and
complete elliptic domain. Thus the stated global H1 off-support control
and cutoff independence do not assume an unavailable H1 singular response.
Interpret Q/8 as the limit of the normalized regulated quadratic
exponents, not a newly established unregulated Gaussian observable.
RS5's contact/joint/physical limitations are essential and accepted.

Read the complete SG1--SG5 geometric argument, including SG3a. Its
common-target seams and explicit critical gap supply RS2's premise;
SG4 retains all cutoff terms and the actual complete source. Its quotient
identification supplies RS1's domain. The finite partition therefore
extends the ORIGINAL n=2 source identity, not a replacement source or state.

Read CR1--CR4 completely, SHA256
45671e8442ecdb324e5e64067c233a6f55ae137b60dc8b4ccf817b5fa97a90ec.
ACCEPT conditional on SG3a's whole-path bound, which the read geometry
proves. The commutator is globally L2, despite the noncompact collar,
because its geometric coefficients are bounded and L is globally H1.
Nested cutoffs give each finite Sobolev order. High-order multiplication
then controls stress in a smaller collar. The separated-singular plus
H^-1 response decomposition starts the metric bootstrap in H1 there.
The equation P0 M=2kappa S3^-1 K and stated codimension trace exponents
are correct. Interpret the seam traces on EACH smooth complete plane,
with their inherited matching at the intersection, not as a smooth
manifold structure on the crossing union. The RT trace is on its smooth
complete axis. These are unweighted deterministic auxiliary mean traces;
they do not contradict RS6's generic trace-quotient obstruction or prove
weighted endpoint actions, Gaussian sample traces, BRST or entropy.

No determinant, original nonlinear prepared-state identification, ordered
continuation or full canonical edge/joint limit was established here.

## RS8. Frozen provenance and operational record

Final SG geometry receipt, SHA256
0a8a8d90c977bb39729d15cd74aba89cdaf5325b0f9d7b2e20a00d83f66d04cd:
ACCEPT SG1--SG5, explicitly including SG3a's uniform WHOLE-path gap.
Read its final geometry/domain scope and shutdown record. Its separate
exact-control script was not independently audited in this review.
Other complete read inputs:
elliptic gluing review94a1161a57c02b7e08b6830c30523e838f55281360518ea24379b36e2b4313a6;
replica form results aa7a8b6c04fcaf5330cb47f16cc96b09171298e8b603d735cb3899d9ea2c9dc4;
smooth-cover candidate03d99414b0c227dce9f224441e2979776933880fb9582d18440ffa16c06cb035.
CM6--CM9 and SP2--SP4 were reread for contact/edge scope; no new complete
canonical phase-space or physical-state theorem is attributed to them.

Direct guards UTC:10:32:43.885730,10:33:13.120676,10:35:35.465829,
10:36:20.776731,10:36:53.816522,10:38:27.943456,10:40:25.907610,
10:41:33.482145,10:42:39.179410,10:43:53.157360.
The10:33:13--10:35:35 gap142.345153s violated120s. The live45s watcher
does not cure this lapse; all other listed intervals are below120s.
No agents, source quadratures, numerical tests or frozen-file edits.
The only write was this owned review. Final guard/terminal receipt follows.
Final direct10:44:32.689297UTC:48%, decision continue. Research stopped
10:44:32, before10:45. Own watcher8752 inspected through10:44:15.975067
and terminated with confirmed exit130 at10:44:32. No owned process remains.
