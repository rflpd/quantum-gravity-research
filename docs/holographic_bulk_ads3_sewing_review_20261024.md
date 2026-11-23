# AdS3 graviton sewing: a constraint contact and boundary completion test

2026-10-24. Bounded independent analytic review for the fixed single real
scalar. Only this document is new. No production, existing-artifact edits,
agent spawning, or external contact was performed. All sources are local.

**Result.** The single-graviton completeness relation can be meaningful in
AdS3 on the Brown–Henneaux vacuum solution space. It is not completeness
on the affine space of matter-sourced metric responses. There is a precise
way to distinguish these assertions without counting local polarizations:
for every compact interior symmetric test tensor \(a\), the full Euclidean
response must obey

\[
 J_a=\kappa^{-1}\mathcal E[a],\qquad
 \boxed{\ \langle J_a,R[T]\rangle=\langle a,T\rangle\ },
 \qquad \kappa=8\pi G.                                      \tag{1}
\]

A distributionally defined homogeneous Einstein-mode reconstruction with
no ordering/contact completion gives zero on the left. Taking

\[
 a=\chi T,\quad 0\leq\chi\in C_c^\infty(H^3),\qquad
 \langle a,T\rangle=\int\chi |T|_g^2\,dV>0                  \tag{2}
\]

gives an explicit witness for any real smooth source nonzero in that
patch. For weaker sources use a smooth compact test with nonzero pairing.
This applies to the admitted original finite-regulator source, including
its preparation stress, whenever it is nonzero; no new scalar state is
introduced. \(J_a\) is a metric test source, not another double-trace
preparation. Thus (1) disproves a universal identification of that full
response with bare homogeneous sewing. It does **not** prove that the
paper's particular two double-trace legs detect the difference.

The corresponding exact Euclidean contact, in physical metric variables,
is

\[
 \boxed{\ \mathcal E_X\mathcal E_Y D_E(X,Y)
       =2\kappa\,\mathcal E_X\delta_{\rm sym}(X,Y)\ }
 \quad\text{on compact interior tensor tests}.               \tag{3}
\]

This determines what remains after the previously established separated
TT/trace cancellation. It also makes the next physical test concrete:
locate (3)'s image in the actual contour's constraint/equal-time terms,
then check its contraction and finite boundary current in the selected
cap/fold placement. Its location cannot be inferred from the nonzero
Euclidean response alone.

**Sources and what is already established.** The primary paper is
[Bhattacharya–Parrikar, 2512.11754v2](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt),
§§4.2–4.4 and Appendix E. Equation (4.33) cuts a graviton line; (4.35)–
(4.38) make the additional mixed-field identification; §4.4 then needs
that identification, causal support, and the actual surface current.
The [crossed-metric modular gate](holographic_bulk_crossed_metric_modular_gate_20261024.md)
fixes the selected mean-source external-line pairing. A split-leg crossed
response is not a substitute for it.

The October 4 [physical-action review](holographic_bulk_physical_action_review_20261004.md)
already proves the canonical half vertex, Dyson cap cancellation for the
stated interaction contribution, and fixed/moving observation distinction.
Its **Final Analytic Eligibility**, especially (A16), accepts the specified
York inverse's local fixed-fold Cauchy data under its stated domain and
ordered limits. That is a completed result, not an outstanding estimate.
The [covariance review](holographic_bulk_covariance_review_20261004.md)
already distinguishes the TT inverse from the full Landau kernel and
proves their separated two-Einstein diagnostics. The
[constraint-operator](holographic_bulk_constraint_operator_review_20261004.md),
[initial-commutator](holographic_bulk_initial_commutator_review_20261004.md),
[unprojected-cut](holographic_bulk_unprojected_cut_review_20261004.md), and
[kernel-constraint](holographic_bulk_kernel_constraint_review_20261004.md)
reviews already construct the necessary initial constraint blocks and
the scalar wedge Poisson completion. They are reused, not rederived here.

The added derivation below is the compact-source witness (1), the full
distributional contact (3), and their use to separate the boundary and
constraint contributions to sewing. The current
[radial Hilbert proof](holographic_bulk_radial_hilbert_review_20261024.md),
[radial boundary proof](holographic_bulk_radial_boundary_review_20261024.md),
and [symmetric form](holographic_bulk_radial_symmetric_form_20261024.md)
supply the fixed-regulator domain and the explicit Euclidean boundary
functional. None of their accepted endpoint estimates is reopened.

**Three distinct kernels in \(d=2\).** Set the AdS radius to one,
\(\mathcal E=\delta(G_{ab}-g_{ab})\). A physical homogeneous graviton
kernel is built from solutions \(u_\lambda\) with
\(\mathcal E u_\lambda=0\), including their Cauchy jets:

\[
 W_{\rm BH}(X,Y)=\sum_\lambda u_\lambda(X)u_\lambda^*(Y),
 \qquad C_{\rm BH}=i(W_{\rm BH}-W_{\rm BH}^{\rm op}).          \tag{4}
\]

The normalization and symplectic orientation must be those of the
canonical action. In three bulk dimensions the local vacuum Einstein
solution is locally a diffeomorphism: the Riemann tensor is algebraically
determined by Ricci. This does not remove asymptotic charges. On global
AdS with a regular center, Brown–Henneaux modes include the states
\(L_{-n}|0\rangle\) and \(\bar L_{-n}|0\rangle\), \(n\geq2\),
with squared norm \(c n(n^2-1)/12\). They have nonzero boundary symplectic norm
although they are locally diffeomorphisms. The local primary discussion
in [1805.08782v3, “Gravitons and photons”](../data/derived/holographic-relative-entropy-v1/1805.08782v3.txt)
explicitly retains these boundary modes. The
[global-sector review](holographic_bulk_graviton_sector_review_20261004.md)
gives the corresponding regular-domain and rotation selection rules.

An instantaneous constraint response is a different map. For example,
the already derived Hamiltonian block on the initial \(H^2\) is

\[
 s^{\rm con}_{ij}(t,x)=2\kappa\,\gamma_{ij}(x)
    \int_{H^2}K(x,y)\,\tau_{nn}(t,y)\,d\Sigma_y,
 \quad K={Q_1(\cosh d)\over2\pi},\quad
 (-\Delta_{H^2}+2)K=\delta_{H^2}.                            \tag{5}
\]

Its response kernel with measure \(dt'\,d\Sigma_y\) contains
\(2\kappa\gamma_{ij}K\delta(t-t')\); with spacetime measure it also
contains \(1/N(y)\). This is not a free graviton Wightman function or
commutator. In a mixed matrix element it acts on
\(\tau_{nn}=i\langle[T_{nn},Q]\rangle\), which has matter spectral
content. The spatial inverse, momentum constraints, and boundary data
remain necessary even when there are no local vacuum oscillators.

Finally, gauge and boundary terms depend on the domain. A useful
response decomposition after fixing boundary data and a constraint
representative is

\[
 R=R_{\rm con}[\tau]+R_{\rm hom}^{\rm BH}
       +\mathcal L_{v_{\rm prop}}g+R_{\partial}.              \tag{6}
\]

Here \(R_\partial\) denotes specified boundary/join data not already in
the chosen BH modes or constraint representative. These terms must be
matched once, not added twice. A BH mode is locally
\(\mathcal L_vg\) with an **improper** boundary vector and is already
counted in \(R_{\rm hom}^{\rm BH}\). A further change of boundary
representative belongs to \(R_\partial\), not to the proper gauge
quotient. On a wedge, a vector proper at conformal infinity can still
carry an inner-boundary charge.

There is no gauge-independent requirement that the constraint part of a
covariant spacetime kernel be literally instantaneous. The York projector
can distribute it into nonlocal scalar/vector terms. Equation (5) is
its reduced initial-data realization. In particular the accepted causal
York result (A16) already supplies sourced local Cauchy data; it cannot
simultaneously be a sum solely of homogeneous physical Einstein modes.
This is an explicit distinction of representations, not a failure of
that result.

**Derivation of the contact and a boundary-free obstruction.** Work first
on complete Euclidean \(H^3\). Pairings use the background volume and
metric, conjugating the first entry when complex. The full linearized
Einstein operator is formally self-adjoint, and Bianchi gives

\[
 \nabla^a\mathcal E[a]_{ab}=0.
\]

For compact \(a\), integration by parts has no boundary term. Since the
qualified response solves \(\mathcal E R[T]=\kappa T\),

\[
 \langle J_a,R[T]\rangle
  ={1\over\kappa}\langle\mathcal E[a],R[T]\rangle
  ={1\over\kappa}\langle a,\mathcal E R[T]\rangle
  =\langle a,T\rangle.                                     \tag{7}
\]

The same integration gives \(\langle J_a,u_\lambda\rangle=0\)
for every homogeneous mode, including every BH mode and every smooth
proper or improper pure diffeomorphism on the support of \(a\). A weakly
convergent bare mode sum therefore fails (7) whenever its right side is
nonzero. No asymptotic charge can repair this interior test by being
added as another homogeneous mode. Boundary data can supply a sourced
field only through a nonhomogeneous constraint/contact map, or by
changing the premise of the proposed representation. This self-adjoint
test is dimension-independent; the explicit three-dimensional constraint
inverse and its trace completion below specialize it to the present
AdS3 domain. Absence of local modes is not a premise of (7).

For an entirely explicit control choose any nonzero real compact smooth
scalar \(f\), and set

\[
 a_f=f g,\qquad
 T_f={1\over2\kappa}
    (-\nabla_a\nabla_b f+g_{ab}\Box f-2g_{ab}f).
                                                               \tag{8}
\]

Then \(T_f=\mathcal E[f g]/\kappa\) is conserved and compact. With
\(A_3=-\Box+3\), its trace is \(-A_3 f/\kappa\), and
\(P_2T_f=0\): compact integration against any spacetime TT test kills
both its Hessian and trace terms. The accepted inverse

\[
 R[T]=-\kappa g A_3^{-1}\operatorname{tr}T
           +2\kappa L_{\rm TT}^{-1}P_2T,\qquad
 L_{\rm TT}=-\Box-2                                      \tag{9}
\]

therefore gives **exactly** \(R[T_f]=fg\) in this representative. Its
nonzero pairing is

\[
 B(T_f,T_f)=-{1\over\kappa}
       \int_{H^3}(|\nabla f|^2+3f^2)\,dV<0.                 \tag{10}
\]

For example take \(f(\rho)=\exp[-1/(1-\rho^2)]\) in a geodesic ball
\(\rho<1\), zero outside. The integral is
\(-4\pi\kappa^{-1}\int_0^1\sinh^2\rho[(f')^2+3f^2]d\rho\).
There are no boundary charges or unknown tails. Its negative sign is
the Euclidean conformal sector, not a negative-norm physical graviton.
This is a diagnostic source, not a replacement for the actual scalar
stress. Equation (7), unlike this special trace example, also detects a
nonzero traceless original source.

To fix the contact coefficient, write the canonical covariance as
\(R[T]=D_ET/2\). For compact tensor tests \(a,b\),
\(\mathcal E[b]\) is conserved and lies in the accepted source domain.
The same self-adjoint identity gives

\[
 \langle\mathcal E[a],D_E\mathcal E[b]\rangle
      =2\kappa\langle a,\mathcal E[b]\rangle.                \tag{11}
\]

This is exactly the distributional statement (3), with
\(\delta_{\rm sym}\) the tensor identity delta. The factor is fixed by
the half vertex; it is not a new normalization choice.

For the specific local inverse, let \(U=L_{\rm TT}^{-1}P_2\) and
\(G_3=A_3^{-1}\). Equation (9) means

\[
 D_E=4\kappa\bigl(U-\tfrac12 g_Xg_YG_3\bigr).              \tag{12}
\]

The [archived D'Hoker et al. paper](../data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt),
§5, separates these sectors. The October 4 covariance review proves
that their double-Einstein residuals cancel at separated points.
Equation (11) now specifies their remaining distribution on the
diagonal: it is **not zero**. Ordinary pure-gauge additions in either
leg are annihilated by the two Einstein operators and cannot change it.

This contact is a property of the Euclidean ordered gravitational
inverse. One must not append it arbitrarily to a Wightman commutator.
Ordering derivatives and canonical equal-time/constraint brackets must
produce its Lorentzian image in the chosen action and contour. Nor is it
the matter second-metric-variation \(C_2\) seagull; those are different
terms in the original ledger.

**Why the contact does not decide Figure 4(a).** A scalar time-ordered
Green function can be constructed from homogeneous modes: derivatives of
its ordering functions create its delta source. There is no general
argument against that mechanism. What fails in (7) is the same claim
with its ordering/join distributions omitted. A nonzero sourced
Euclidean \(R\) can be described using mode functions plus such terms;
it cannot be wholly a fixed-coefficient homogeneous Einstein solution
where its source is nonzero.

For Figure 4(a), the cap and open real fold have distinct contour
parameters. An instantaneous contour delta contributes neither to an
arbitrary separated cap/fold pair nor automatically to that whole
diagram. Its possible contributions are at identified time joins,
coincidence/ordering limits, or through the constrained initial metric
insertion. Some of the full Euclidean contact can instead belong to
the E/E or L/L placements. The regular/excess split of §4.3 is therefore
essential. Conversely a contact at coincident **bulk vertices** need
not vanish because the external boundary labels \(b,c\) are separated.

With the physical-action review's convention, define

\[
 M_0={1\over2}\int_E D_W(\sigma,X)K_E(X;b),\qquad
 R_0=-{1\over2}\int_0^s C_D(\sigma,Y)K_C(Y;c_s),
\]
\[
 D_{EL}=-{1\over4}\int_E\!dX\int_0^s\!dY\,
             K_E(X;b)D_W(X,Y)K_C(Y;c_s).                    \tag{13}
\]

Here \(K_E=\langle TQ\rangle\), \(K_C=i\langle[T,Q]\rangle\),
and \(C_D=i\langle[h,h]\rangle\). Negative \(s\) uses the oriented
fold. These factors are inherited from the established action dictionary.
The homogeneous identity (4.33), if valid for those kernels and their
boundary realization, gives \(D_{EL}=\Omega_\Sigma(M_0,R_0)\).
That is distinct from the necessary **physical leg equalities**

\[
 M_{\rm phys}=M_0,\qquad R_{\rm phys}=R_0.                   \tag{14}
\]

For a candidate kernel/field map define

\[
 \delta M=M_{\rm phys}-M_0,\quad
 \delta R=R_{\rm phys}-R_0,\quad
 \Delta_{\rm ker}=D_{EL}-\Omega_\Sigma(M_0,R_0).
\]

Then the exact remainder in the claimed physical sewing is

\[
 \boxed{\begin{split}
 D_{EL}-\Omega_\Sigma(M_{\rm phys},R_{\rm phys})
 ={}&\Delta_{\rm ker}
   -\Omega_\Sigma(\delta M,R_0)-\Omega_\Sigma(M_0,\delta R)\\
   &-\Omega_\Sigma(\delta M,\delta R).
 \end{split}}                                               \tag{15}
\]

All objects must use the same finite domain, action current, and contour
prescription before limits. This is the missing equality: show that the
right side is zero for the actual mean-source legs, or compute the
additional selected-placement contact/boundary contribution that cancels
it. Equation (7) rules out setting every correction to zero for the
full conserved-source domain. It does not evaluate (15) on the two
specific scalar legs. In particular no nonzero answer is inferred from
the existence of the particular metric.

**Boundary terms that the completion must preserve.** The complete-H3
Hilbert theorem says a homogeneous \(H^1\) Euclidean difference is proper
gauge. It does not eliminate Lorentzian BH modes or allow discarding a
boundary-changing vector outside that gauge domain.

For the actual radial representative write \(A_{ij}=T_{ij}\) for the
two tangential Euclidean components, \(P A=\delta\operatorname{tr}A-A\),
and \(Q=\kappa\int_0^\infty z P A(z)dz\). Here \(Q_{ij}\) is a radial
moment, not the double-trace operator. The accepted pairing is

\[
\begin{split}
 B(T_1,T_2)={}&-\kappa\int d^2X\,dz\,dt\,
 {\min(z,t)\over\max(z,t)}\,\overline{A_1(z)}:P A_2(t)\\
 &+{1\over2\kappa}\int {d^2p\over(2\pi)^2}\,
       p^2\overline{Q_{1,\perp}(p)}Q_{2,\perp}(p),
 \qquad Q_\perp=(\delta_{ij}-p_ip_j/p^2)Q_{ij}.              \tag{16}
\end{split}
\]

Its unsimplified boundary correction is

\[
 \langle T_1,\mathcal L_{\xi_2}g\rangle
 =-2\int d^2X\,[\overline{t_{0,1}}\sigma_2
                       +\overline{u_{1i}}\epsilon_2^i],
 \quad t_0=\lim_{z\to0}T_{zz},\quad u_i=\lim_{z\to0}T_{zi}/z,
                                                               \tag{17}
\]

where \(\xi^z/z\to\sigma\), \(\xi^i\to\epsilon^i\). The nonproper
boundary-restoring vector has a generally nonzero (17). Its first
moment term cancels the asymmetric part of the bare radial volume;
the transverse Fourier term in (16) remains. It cannot be erased using
proper-gauge uniqueness of the **completed** response. Equations
(16)–(17) are a Euclidean boundary check on any proposed equivalent
covariance, not the QES term or a proof of a BH spectral representation.

The relevant finite Lorentzian identity, in the previously fixed
\(\omega_P(A,B)=\delta_B\theta(A)-\delta_A\theta(B)\) convention, is

\[
 d\omega_P(h_1,h_2)
   ={1\over2}(h_1:\tau_2-h_2:\tau_1)\epsilon,\qquad
 \omega_P(h,\mathcal L_\zeta g)
   =-d\chi_\zeta(h)-\zeta_b\tau^{ab}\epsilon_a.              \tag{18}
\]

A proper vector need not be a null direction of the *gravitational*
pairing between sourced legs: the matter term in (18) remains. The full
matter-plus-gravity gauge identity is the relevant degeneracy statement.
At the QES a nonvanishing inner-boundary charge also remains. These are
the terms in (4.68); the paper explicitly leaves the matter cancellation
after (4.73) uncomputed. Neither (17) nor a single horizon coefficient
replaces them.

For a fold window \(w=\Theta(t)\Theta(s-t)\), conservation gives

\[
 \nabla_a(w\tau^{ab})=(\partial_a w)\tau^{ab},\qquad
 \partial_t w=\delta(t)-\delta(t-s)\quad(s>0).               \tag{19}
\]

Consequently integrating a projector gradient against the windowed
source gives both oriented time-face terms, as well as spatial faces.
The lower term is the specific possible initial contact; the upper term
must respect the external-insertion prescription. One cannot discard
these by invoking conservation of the unwindowed stress. The known
local York boundary completion (A16) is one explicit mechanism already
passing the local sourced test; its finite two-leg current in (15) is
what is still needed.

**Bounded falsifiable next test.** Do not repeat the scalar causal
composition or the accepted York front/domain calculation. Fix the
candidate *physical* kernel and the original preparation prescription,
and perform one distributional contact-and-join comparison:

1. On compact interior tests, require (11). The full inverse (12) passes
   analytically; a bare homogeneous Wightman sewing gives zero and fails.
   The explicit \(T_f\) control must return (10), not zero. This fixes
   the contact coefficient and distinguishes an ordered inverse from
   its homogeneous spectral part before any modular integration.
2. Transport that fixed contact through the paper's regular/excess
   contour split. Identify its lower-join term as a weak initial
   constraint/dressing insertion, or show explicitly which other vertex
   placement receives it. Use the already accepted local Cauchy map as
   a check. A statement that all contributions vanish must hold after
   contraction with the actual source and retain the delta terms in
   (19); vanishing on an open cap/fold pair does not suffice.
3. On one finite prepared cap/fold domain, evaluate the corresponding
   remainder (15) through (18), retaining every oriented face. Its
   Euclidean boundary conversion must reproduce (17) when that limit
   is taken in the declared source model. A nonzero uncancelled
   remainder falsifies the proposed physical sewing on those legs;
   zero qualifies that regulated pairing only. The later modular
   integral and QES charge still require the original §4.4 operations.

This is a gravity kernel/constraint test independent of the parent's
compact radial scalar spectral-density calculation. It licenses no new
production. The strongest established conclusion is the obstruction
(1)–(3) to representing the **full sourced response** by bare homogeneous
sewing, together with the explicit distribution and boundary functional
that a completion must match. It is not a no-go for AdS3 gravitational
exchange, Brown–Henneaux contributions, a completed cutting rule, or the
paper's selected volume-and-surface result.
