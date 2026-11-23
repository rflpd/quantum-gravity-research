# Finite-Regulator TT Domain: Independent Bounded Review

2026-10-15. Only this document is written. No amplitude refinement,
exterior trace-response calculation, production job, or goal change was
performed. The six requested argument/review documents were read, together
with the definitions of the preparation moments, Dirichlet cross-kernel,
and compact collar weight. Calculations below are analytic deductions,
not an unperformed tensor convolution or a numerical convergence result.

Inputs: [inverse argument](holographic_bulk_inverse_argument_20261004.md),
[bounded inverse review](holographic_bulk_inverse_projector_review_20261004.md),
[preparation tail](holographic_bulk_preparation_tail_argument_20261015.md),
[trace domain](holographic_bulk_trace_domain_argument_20261015.md),
[independent trace review](holographic_bulk_trace_domain_independent_review_20261015.md),
and [interior normal variation](holographic_bulk_interior_normal_results_20261015.md).

## Verdict

**ACCEPT the continuous fixed-regulator source as input to the regular
fastest complete-H3 TT inverse, within the prescribed geodesic source
model and the Hilbert realization specified below.** The subtraction must
use the complete physical trace solution, including psi_extra. This
acceptance follows from global source estimates AND a positive TT gap;
pointwise TT identities or L2 source membership alone would not suffice.

**CONDITIONAL for physical identification:** retain the fixed boundary
representative, fixed heat/cap/radial data, normalizable scalar variation,
and absence of additional finite metric-source vertices in the declared
model. The interior-normal derivation and its independent supplemental
review justify that model; they do not select a unique renormalization.

**REJECT** transferring this conclusion directly to periodically repeated
FFT fields, to regulator removal, or to arbitrary pointwise TT solutions.
No full entropy, state mapping, novelty, Lorentzian boundary-mode exclusion,
or evaluated tensor response is approved.

## Source Space and the Missing Exterior Estimate

Use radius-one complete H3, g=z^-2(dz^2+dX^2), Ric=-2g. All tensor norms
are geometric norms. A covariant component is multiplied by z^2 to obtain
its orthonormal-frame component; dvol=z^-3 dz d^2X. Fix positive heat and
radial widths, finite R, and a finite signed source measure of compact
support in the centers b. Constants below may depend on all these data.
The heat-smoothed capped f_b are uniformly Schwartz in X. No finite
Fourier bandlimit or torus is used in this proof.

Write q_b=P(z,D)f_b and L_b=sqrt(z)q_b. The actual Dirichlet kernel gives

    g_p(z,s) = [exp(-p|z-s|)-exp(-p(z+s))]/(2p),
    g_0(z,s) = min(z,s),
    P(z,p) = -N integral_0^R g_p(z,s) w'(s) ds.

Uniformly in p>=0, |P|<=Cz and |P_z|<=C. Thus q_b=O(z), q_b,z=O(1)
in every required spatial Sobolev norm. Sobolev embedding also supplies
the corresponding supremum bounds. Near zero, L_b and its orthonormal
first derivatives have both L2_X and supremum bounds O(z^(3/2)). Hence

    ||Tbulk(z)||_(L2_X,orth) = O(z^3),
    ||Tprep(z)||_(L2_X,orth) = O(z^2).

The latter uses Tprep_zz=O(1), Tprep_zi=O(z), Tprep_ij=0 and the moment
bounds established in the independent trace review. Their norm-squared
radial densities are respectively O(z^3) and O(z). The preparation source
is therefore integrable even though its support reaches z=0.

Crucially, Tbulk does NOT vanish above R. To control that missing endpoint,
use the exact exterior identity

    qhat_b(z,k)=exp(-|k|(z-R)) a_b(k),
    a_b(k)=P(R,|k|) fhat_b(k),                  z>=R.

The a_b are uniformly bounded and have arbitrarily many integrable
polynomial moments. For z>=2R, Fourier integration and Plancherel give

    ||partial^m q_b||_infinity <= C_m z^(-2-m),
    ||partial^m q_b||_2        <= C_m z^(-1-m),

where derivatives are any m ordinary radial or spatial derivatives.
For example the radial integrals controlling these estimates are
integrals of p^(m+1) exp(-p(z-R)) and p^(2m+1) exp(-2p(z-R)).
The continuum value at k=0 is not a discrete constant mode.

Consequently L_b and its orthonormal first derivatives have supremum
bounds O(z^(-3/2)) and L2_X bounds O(z^(-1/2)). The bilinear stress then
has L2_X norm O(z^-2), so its exterior norm-squared density is O(z^-7).
The finite middle interval is controlled by the same multiplier bounds.
These integrated estimates cover simultaneous large z and large |X|;
they do not silently omit the Poincare point at infinity. At each finite
z, spatial Sobolev bounds suffice for Tbulk, even though q_b itself need
not have Gaussian spatial tails. Tprep has an explicit Schwartz factor.
Thus Ttotal=Tbulk+Tprep belongs to L2(Sym^2 T*H3).

The same estimates, through two derivatives, show
S=-sqrt(2) sum_b weight_b L_b^2 belongs to H2(H3). In the collar use
q_zz=-Delta_X q+Nw'f to bound the second radial derivative. The C2 cutoff
is sufficient; infinite differentiability at R is neither assumed nor
needed. The finite-measure assumption permits all these bounds to pass
through the sum/integral over b.

## Physical Trace Subtraction in L2

Let F=C/2+z^2 Tprep_zz and A=-Box+3. The trace review establishes F in L2,
with compact upper radial support and F=z^2 B(X)+O(z^4) near zero. Define

    psi_extra=-4 pi G A^-1 F,
    psi_metric=-pi G S+psi_extra,
    E[2 psi g]=-nabla nabla psi+g Box psi-2g psi.

The scalar Friedrichs bound A>=3 gives psi_extra in D(A). The integrated
Bochner identity on complete H3 is

    ||Hess u||_2^2 = ||Box u||_2^2 + 2 ||grad u||_2^2.

It extends from compact smooth functions by the scalar graph norm.
Accordingly psi_metric has an L2 Hessian, and E[2 psi_metric g] is L2.
This is the extra argument required beyond scalar L2 solvability: two
derivatives of an arbitrary L2 scalar cannot simply be assumed L2.

Set

    Q=Ttotal-E[2 psi_metric g]/(8 pi G).

The corrected trace equation gives tr Q=0. Conservation of the declared
total stress and the linearized Bianchi identity give div Q=0 in the
distributional sense. Thus Q lies in the CLOSED L2 TT subspace, not merely
in the class of pointwise TT fields. The local Ward cancellation extends
across R: the preparation moments vanish there, and q,q_z are continuous;
there is no jump creating an interface delta stress. The conformal
subtraction obeys Bianchi distributionally as well. Omitting C/2 or the
preparation trace invalidates this conclusion.

## TT Gap, Operator Domain, and Uniqueness

Let H_TT be the L2 symmetric tensors with distributional zero trace and
divergence, and let V=H1 intersection H_TT. Use the closed form

    q_TT[h]=||nabla h||_2^2-2||h||_2^2.

Here is an independent gap derivation. For smooth tracefree h the
constant-curvature commutator, with boundary terms absent, gives

    I = integral (nabla_a h_bc)(nabla^b h^ac)
      = ||div h||_2^2+3||h||_2^2.

In particular, for TT h, I=3||h||_2^2. One can check the sign by writing
I=-integral h_bc nabla_a nabla^b h^ac: on TT tensors the contracted
commutator is -3 h^bc. Expanding the square of
D_abc=nabla_a h_bc-nabla_b h_ac then gives

    (1/2)||D||_2^2=||nabla h||_2^2-3||h||_2^2,
    q_TT[h]=||h||_2^2+(1/2)||D||_2^2 >= ||h||_2^2.

This identity applies to ALL of V, not only to compactly supported TT
tensors. Indeed choose smooth exhaustion cutoffs on complete H3 with
bounded gradients. Apply integration by parts with cutoffs to h; the
error is bounded by tail integrals of |h||nabla h| and |h|^2, which vanish
for H1 tensors. Smoothing and trace removal justify the intermediate
calculation. The cutoff need not itself preserve the TT condition. This
avoids assuming density of compact TT tensors without proving it.

The form norm is equivalent to the H1 norm on V. V is dense in H_TT:
the connection heat semigroup, with its constant curvature zeroth-order
shifts, preserves the zero trace and zero divergence constraints and
smooths L2 data into H1. This follows by commuting trace/divergence with
the rough Laplacian on constant curvature; their evolution equations
are homogeneous when both constraints vanish. It also makes the TT
subspace reducing for the complete-manifold rough operator. Equivalently
one can construct its restriction by this invariant semigroup.
Explicitly, for tracefree symmetric h,
div(-Box h)=(-Box+4)div h, with the right-hand rough Laplacian acting on
covectors. Trace commutes with Box. These identities supply the stated
constraint preservation, rather than assuming the TT restriction exists.

The associated self-adjoint operator is the TT realization of
L=-Box-2, with the complete-manifold Friedrichs domain. The form estimate
proves spectral inclusion spec(L_TT) subset [1,infinity), hence

    ker L_TT={0},       ||L_TT^-1||_(2->2)<=1.

No assertion that 1 is the exact bottom of the spectrum is needed.
For the actual Q there is a unique h_TT in D(L_TT) satisfying
L h_TT=16 pi G Q, with ||h_TT||_2<=16 pi |G| ||Q||_2. Constant-curvature
constraint preservation identifies the variational equation with the
distributional TT differential equation; it is not an equation only
after an unspecified extra projection. Elliptic regularity supplies H2
regularity. A globally L2 homogeneous distributional solution also lies
in the form domain by cutoff elliptic/energy estimates and is zero by
the gap. There is no hidden regular L2 zero mode.

Uniqueness is within this Euclidean domain. It does not eliminate non-L2
solutions, changes of boundary metric or filling, or Lorentzian boundary
gravitons. The full gravitational gauge problem is not being replaced
by a claim of uniqueness in every gauge.

## Identification With the Specified Fastest Kernel

Use the trace-reconstructed complete kernel accepted in the bounded
20261004 review, including its contact normalization and transverse
projector. The literal printed trace-violating branch remains rejected.
For fixed interior X that review gives, in source orthonormal frames,

    G2(X,Y)=O(d^-1) near Y=X,
    G2(X,Y)=O((1+d) exp(-2d)) as d(X,Y)->infinity.

The second estimate includes the faster radial/mixed components. Both
ends imply G2(X,.) in L2: the radial volume is O(d^2 dd) near zero and
O(exp(2d) dd) at infinity. Thus the integral of |G2(X,Y) Q(Y)| is finite
by Cauchy-Schwarz. No unjustified pure z^3 source falloff is required.

On smooth compact source data the specified kernel realizes the regular
fastest TT Green operator with L G2=P2. Its complete-manifold Hilbert
extension is the inverse just constructed: constraint preservation,
normalization, and the gap exclude a different L2 homogeneous addition.
Density and the bounded inverse extend this identification to Q. On
H_TT, P2 Q=Q by Hilbert projection, not by the bare local TT equations.
This is an existence/domain identification and an absolutely convergent
representation, NOT a calculation of the tensor convolution's value.

Source terms reaching the conformal boundary can force slower response
terms than a homogeneous fastest branch. For example psi_extra has the
accepted forced z^2 term. H2/finite-action membership and weak boundary
forms are established here; arbitrary pointwise expansions at every
compactified boundary point, or every classical geodesic-anchoring
integral for every H1 test tensor, are not. Such stronger conditions must
be separately proved if an observable requires them.

## Boundary and Contact Audit

For the specified source, the operator-variation endpoint is
N[w delta psi]_0^R. Although w(R)=0, w(0) is nonzero. The normalizable
scalar variation and the anchoring conditions in the interior-normal
review are essential to kill the lower endpoint. Fixed leading g0 alone
is not a substitute. Compact interior metric tests give the displayed
stress without ambiguity; its L2 pairing extends continuously to the
Hilbert form domain. This does not exclude an independently declared
boundary functional on a larger variation space.

No finite-z interface term is missing for the stated C2 profile. Cutting
off the preparation tail below epsilon, changing w or its normalization
under variation, or moving integration limits would change that result.
Spatial integration by parts is justified with decaying/compact tests;
global weak energy identities use exhaustion cutoffs, not an unproved
pointwise flux limit on every coordinate sphere.

At Green coincidence the full O(1/d) kernel is locally integrable.
Applying L must retain its projector delta and nonlocal projector terms.
Separating the auxiliary scalar/vector pieces into independent ordinary
integrals can expose higher derivative singularities whose contacts
cancel only in the complete kernel. No such separation is used here.
The physical psi_extra must not be counted again as an auxiliary scalar
projector response. No new compulsory contact term is found under these
hypotheses; additional finite source vertices remain a prescription issue.

## Separate Numerical Domain Failure: Periodic Zero Mode

The user flagged that LocalContraction uses two periodic FFT directions.
This is a distinct obstruction to using its fields unchanged throughout
the complete bulk. For normalized w, integration by parts gives exactly

    P(z,0)=-N integral_0^R s w'(s) ds=N,       z>R.

Let a_b=N mean(f_b) on the numerical torus. The zero-mode scalar leg is
L_b=a_b sqrt(z), not a decaying continuum Poisson tail. With
c=-sqrt(2), M=c sum_b weight_b a_b^2, its leading stress is

    Tbulk_zz=M/(2z),   Tbulk_ij=M delta_ij/(4z),   Tbulk_zi=0.

Unless M cancels, its orthonormal norm grows like z and its norm-squared
radial integral per torus cell diverges logarithmically, integral dz/z.
Also S=M z is not L2. Nonzero periodic modes are exponentially suppressed
at large z and do not remove this leading tail. Periodic repetition is
already non-L2 in the two planar directions on actual H3. A finite window
or a nonperiodic Green function does not by itself repair either issue.

There is an important cancellation: it is incorrect to infer automatically
that this same deep-bulk zero mode survives trace subtraction. For
psi=-pi G M z, the displayed conformal Einstein formula gives

    E[2 psi g]/(8 pi G)
       = (M/z) diag(1/2,1/4,1/4) = Tbulk_zero_mode.

Thus that pure leading zero mode cancels exactly in Q. This does not
validate the periodic algorithm: S and Ttotal individually fail the
proved spaces, nonzero Fourier modes still repeat over the plane, and
truncating them in X can introduce a divergence at the window edge.
Mixing a periodic bulk source with a nonperiodic compact-source trace
solve needs its own consistent domain and error analysis. The compact
radial F used for the parent's extra scalar trace convolution avoids the
specific deep-bulk scalar-leg tail; finite-window/image errors remain.

No zero-mode diagnostic was run here; the parent owns that numerical
check. The formulas above are an analytic warning and cancellation test.
A small in-memory SymPy check returned exactly zero for both independent
components of E[2 psi g]/(8 pi G)-Tbulk_zero_mode. Bytecode writing was
disabled and numerical libraries restricted to one thread. This was an
algebra check, not a source amplitude or zero-mode magnitude measurement.

## Limits of Acceptance

All estimates are for strictly positive fixed widths and the continuous
nonperiodic source. Their constants need not remain bounded as widths
vanish; neither convergence of sources in L2 nor convergence of their
resolvents follows from this review. The earlier non-L2 primary H[F_J]
required its separate boundary extension and is not retroactively covered
by this Hilbert argument. Renormalization and regulator removal may retain
boundary/contact terms invisible to fixed-regulator compact tests.

The finite-regulator analytic gate is passed for the declared model.
Numerical approximation of that source, an actual tensor evaluation, and
all subsequent physical identifications remain separate gates. No parent
amplitude or exterior-response result was rerun or certified here.

## Bounded Corollary: Project Total Stress Without a Nested Trace Hessian

Appended 2026-10-15. **ACCEPT this corollary in the continuous,
fixed-regulator Hilbert domains proved above.** The prior verdict and
qualifications are unchanged. This is an operator identity that can
simplify a future calculation, not a completed metric calculation.

Let T=Ttotal, psi=psi_metric, and Econf=E[2 psi g]. Retain precisely

    Econf=-Hess psi+g(Box psi-2 psi),
    psi=-pi G S+psi_extra,
    Q=T-Econf/(8 pi G).

The earlier argument gives T,Econf in L2, psi in H2=D(-Box+3), and Q in
H_TT. Let P2 be the orthogonal projection onto that closed TT subspace.
For any t in H_TT, including tensors without an H1 derivative, the pure
metric term pairs to zero by the L2 trace constraint. To handle the
Hessian, choose psi_n in C_c^infinity(H3) converging to psi in the scalar
operator graph norm. Such a core is available for the scalar Friedrichs
Laplacian on complete H3; equivalently, bounded-geometry cutoffs and
smoothing approximate H2 functions. This is a scalar core assertion,
not an assumption that compactly supported TT tensors are dense.

Graph convergence controls both Box(psi_n-psi) and psi_n-psi in L2.
The energy estimate controls their first derivatives, and the Bochner
identity above then controls their Hessians. For every n,

    <t,Hess psi_n>=-<div t,d psi_n>=0.

Here d psi_n is a compact smooth covector test, so distributional
transversality suffices. Passing to the limit by L2 Cauchy-Schwarz gives

    <t,Econf>=-<t,Hess psi>=0,
    P2 Econf=0,
    P2 T=P2 Q=Q.

This proof does not infer vanishing flux from a pointwise falloff or from
fixed leading boundary metric alone. The established scalar graph domain
is what removes a possible boundary pairing. Conservation of T and the
correct physical trace equation remain necessary to infer Q is TT;
orthogonality of Econf alone would not make the last equality hold for an
arbitrary nonconserved T or an incorrectly solved trace.

On the full L2 symmetric-tensor space, denote the complete TT Green
operator by

    G2=L_TT^-1 P2.

Its normalization is L G2=P2, not the unrestricted tensor identity.
The established bounded inverse and orthogonality imply

    G2 Econf=0,
    G2 T=G2 Q,
    h=2 psi_metric g+16 pi G G2 Ttotal.

Thus the proposed integral formula with the complete kernel is valid.
The normalization is checked directly: E=L/2 on TT tensors, so

    E[h]=Econf+8 pi G P2 T
        =Econf+8 pi G Q=8 pi G T.

The factor 16 pi G is not the covariance normalization 32 pi G; it is
the response factor after the canonical half-vertex, consistently with
the original inverse convention. There is no extra physical scalar
contribution to be supplied by the auxiliary scalar part of P2.

The identity initially holds as an equality of bounded Hilbert operators.
For the accepted full kernel it also has an absolutely convergent
fixed-interior-point representation: each tensor column G2(X,.) is L2
by the coincidence and large-distance estimates above, and T and Econf
are L2. Its source-index trace and divergence vanish distributionally.
One can therefore apply the same orthogonality proof to each such column,
without assuming that the singular column is H1. This gives zero for the
integral of G2(X,Y)Econf(Y) with all tensor contractions included.

No differentiated-kernel contact may be discarded in an alternative
integration-by-parts computation. In particular, an excision around X
or a decomposition into scalar/vector projector pieces must retain the
distributional terms of the complete transverse kernel. The graph-core
proof already accounts for them and requires no isolated Hessian-kernel
integral or exchange of nested differentiated convolutions. A literal
trace-violating kernel, a kernel missing projector contacts, or a changed
boundary extension would not be covered by this argument.

Computationally this removes the need to evaluate Hess psi_extra at every
source point merely to assemble the TT integral. One may integrate the
complete G2 directly against the conserved total stress. It does NOT
remove psi_extra itself: the full metric still contains
2(-pi G S+psi_extra)g, with psi_extra=-4 pi G(-Box+3)^-1 F. Only the TT
component can be obtained without evaluating that scalar response. Full
metric values still require it at the observation points; observables
involving metric derivatives may require its derivatives there as well.

Explicit exclusions: this proof does not apply to the non-L2 primary
limit H[F_J], whose boundary pairing was essential in the earlier inverse
review; nor does it apply to the periodically repeated FFT source or its
non-L2 S. The periodic leading-zero-mode cancellation above does not
restore the missing Hilbert assumptions. A finite spatial window also
does not automatically preserve conservation. No interchange with
regulator removal, numerical error certification, unique renormalization,
or unperformed metric/entropy result follows. This append used only the
analytic identities and established domains; no amplitude jobs, tensor
convolutions, or additional numerical diagnostics were run.
