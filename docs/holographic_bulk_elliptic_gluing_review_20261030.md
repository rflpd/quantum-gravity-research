# Independent continuum elliptic gluing review

2026-10-30. FINAL scoped acceptance with E4 qualification; stop before07:44 UTC.
Sole owned file; final once this receipt's hash is announced.
No agents or frozen edits. Parent EG1--6 now read in full, SHA256
8d5b7c1846e4df7f85c100c2a1bcac98dfef222ceedfe724f45c457fb34beaf6.

## E1. Rotation and complete-space form

For the full real symmetric tensor bundle E, let Pi_tr=g tr/3 and
J=Pi_tf+i sqrt(2) Pi_tr. J is parallel, J^t=J (bilinear transpose),
J^2=S3^-1=Pi_tf-2 Pi_tr, and J^t S3 J=I.
P0=-Box-2+2g tr commutes with J, so h=2sqrt(kappa)J psi gives
I_H[h]=<psi,P0 psi>/2 and D_H=4kappa J P0^-1 J^t exactly.
This is a complex local contour for h, not a positive real metric covariance.
It reproduces BG's auxiliary configuration covariance; covariance equality
alone does not identify its mode contour with a physical BRST cut contour.

The real form is
a(u,v)=integral [nabla u:nabla v-2u:v+2 tr(u)tr(v)] dV.
The complete-H3 tracefree Codazzi identity and trace block (-Box+4)
give a(u,u)>=||u||_L2^2. Since the potential is bounded below by -2,
||nabla u||^2<=3a(u,u), hence ||u||_H1^2<=4a(u,u).
The bounded potential also gives the reverse norm bound. Full H1(E),
not a TT-only space, is the complete closed form domain.

## E2. Important half-domain distinction

Let Sigma={tau=0}, a complete totally geodesic H2, and E_Sigma=E|Sigma:
boundary data have all SIX slots, including normal-normal and mixed slots.
Trace maps H1(Omega_pm;E) onto B=H^(1/2)(Sigma;E_Sigma).
One can construct a uniform bounded right inverse in a fixed normal collar:
parallel-transport the boundary bundle, apply exp(-|r| sqrt(1+Delta_conn)),
and multiply by a fixed smooth collar cutoff. The collar metric is
dr^2+cosh(r)^2 g_Sigma; its coefficients and bundle connections are uniformly
controlled there. Spectral integration gives exactly the H^(1/2) norm.

The global gap immediately implies coercivity on H1_0(Omega_pm) by zero
extension. It must NOT be applied without proof to arbitrary nonzero-trace
half-space fields or to each separate DtN map. Only the SUM needs positivity.
For phi in B, choose a lift e_pm phi and solve in H1_0
a_pm(w,v)=-a_pm(e_pm phi,v). Then K_pm phi=e_pm phi+w is the unique
finite-energy weak P0-harmonic extension, bounded B->H1(Omega_pm).
No boundary condition at infinity beyond this finite-energy realization is added.

## Initial provenance and operations

Read complete resolvent candidate and relevant R2--R7/R24 block identities
in the resolvent review (long output not claimed as a complete review reread).
Read Euclidean domain proof and searched its later extension/TT gap statements.
Hashes: resolvent candidate b387f0624769d409ff5f2558d66643e722331917f895772e6c42b7754a9c514c;
resolvent review 0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39;
Euclidean domain a0187312a7086ec7f5f74ccbd36bbab8f2f0acbd011bcaa7560e3b7392979f4c;
extension b6b04216d7d5b7079c496400bdfe5f3fcb969ce259b27b8369a38251258aeeb7.
CM input unchanged hash 4a4408295d72423a776a4f6878d350d411f1ff9489fa8b0dcadc5684b6f20c1d.
Fresh direct guard 07:35:29.042773 UTC:64%, continue.
Own watcher 52662 live at 07:35:37.371362 UTC:64%, continue.
Second direct guard 07:37:29.773727 UTC:64%, continue; gap120.730954 s.
This exceeds the120 s requirement by0.730954 s; recorded as a cadence lapse.
Inspected watcher samples07:36:23.480470 and07:37:09.567088:64%.

## E3. Coercive sum and the exact weak inverse

The two extensions glue to a global K phi in H1(E), because their full
tensor traces agree in a common geometric frame. In particular normal slots
are not identified using two inconsistent outward-component conventions.
Define Lambda_pm by <Lambda_pm phi,chi>=a_pm(K_pm phi,e_pm chi).
Weak harmonicity makes this independent of the lift of chi; symmetry
permits replacing e_pm chi by K_pm chi. This is the outward conormal sign.
Then Lambda=Lambda_++Lambda_- obeys
<Lambda phi,phi>=a(K phi,K phi)>=c||phi||_B^2 by the global gap and trace
bound, and <=C||phi||_B^2 by bounded lifts and the minimizer property.
Thus Lambda:B->B*=H^(-1/2) is a bounded coercive isomorphism.
This is exactly EG2's simultaneous minimization, not an assumption about
an independent positive side DtN. EG2 already uses the safe construction.

For f in global L2, K^t f in B* is bounded by ||f||_L2||K||.
Let u_D=G_D f in the glued zero-trace space, y=Lambda^-1 K^t f.
For every v=v_D+K chi, harmonic orthogonality gives
a(u_D+K y,v)=<f,v_D>+<K^t f,chi>=<f,v>.
Complete-space coercivity identifies u_D+K y=P0^-1 f. This proves EG3
on admitted L2 sources, with G_D and K Lambda^-1 K^t mapping into H1.
The energy splitting proves EG4's normalized source factorization, with
f=sqrt(kappa)J^t K_source and no loss of the induced K^t f.
The symbol K here is EG's E extension; K_source denotes the original source.
This equality is also valid for complex sources by bilinear extension.

## E4. Configuration gluing versus canonical contact

EG1--3 are accepted as continuum form/covariance identities. They define
normalized Gaussian functionals on smooth tests, not Lebesgue integration
over H^(1/2) sample paths. Boundary samples are distributions; no classical
trace of each bulk sample, continuum determinant, or cut quotient was used.

One wording qualification is required in EG4: differentiation of the
CONFIGURATION-only functional Z[f] cannot by itself supply CM8's explicit
phase contact. Acting with iS on both q legs gives -S D S^t, without A delta.
Use the already proved SP/CM phase-source completion, in flat six-slot duals,
Z[j,l]=exp{<j+iS^t l,D(j+iS^t l)>/2+<l,A l>/2}.
The original source is j=K_flat/2. Its l-l derivative yields exactly
A delta-S D S^t. The second term is the SAME required contact, not a second
contact added to CM8. EG's configuration identity is compatible with this
completion but does not independently derive it by q-source derivatives.

## E5. Face generator and ghost scope

CM6's B_Sigma is a first-order tangential quadratic functional. Converting
a0 dx dz to dSigma/(4kappa) makes every derivative occur as z partial_i
and leaves bounded zeroth-order coefficients in the Poincare frame.
Thus its polarized form extends continuously to H^(1/2) x H^(1/2),
with its differential row H^(1/2)->H^(-1/2). This is a deterministic trace
statement; rough Gaussian samples need not possess B_Sigma individually.
On the full matched seam use the SAME tensor trace and frame, with opposite
outward orientations. The two B contributions cancel as forms. For the
Gaussian construction cancel them on common smooth regulated data before
taking limits; this avoids claiming two separately defined infinite phases.
On a subregion a tangential integration by parts leaves CM7 and the joint.
The whole complete Sigma has no finite RT boundary; this proof does not
discard an edge on a partially sewn Sigma or assert its endpoint limit.

The proper vector ghost operator Av=-Box_vector+2 has the full-space
positive H1 form and gap4. The same trace/lift/zero-extension argument
gives its weak full-seam inverse decomposition. A finite Berezin Schur
identity follows for a common invertible finite quadratic regulator.
No Av L2 zero mode exists on this complete proper domain; "removed zero
modes" is not permission to remove an arbitrary sector here. No continuum
determinant ratio, physical ghost state, or interacting BRST identity is
proved. A regulator preserving the full BRST matching remains separate.

## E6. Final mathematical disposition

ACCEPT EG1--3 and EG4's complete matched-face cancellation in the stated
proper full-tensor form domains. Add E4's explicit phase-source qualification
to EG4's momentum-contact sentence. Accept the weak ghost analogue only
at the scope stated in E5. No change to the candidate's equations is needed.
EG5--6 correctly leave the partial replica permutation, RT endpoint form
domain, ghost/frame quotient, state, determinants, and entropy unresolved.
In particular a discontinuous partial-seam permutation is not licensed as
a bounded map on unrestricted H^(1/2). This review proves no such claim.

The construction improves on an abstract finite Schur inversion: its
interface covariance is fixed by the SAME coercive local action and source.
It is still the full smooth artificial-seam auxiliary Gaussian, not the
physical right density matrix or a completed original entropy calculation.

Third direct guard07:39:14.504769 UTC:64%; previous gap104.731042 s.
Watcher outputs through07:38:41.416436 inspected, all64%.
No symbolic/numerical campaign, outside literature, or new agent was used.

## Final operational receipt

Fourth direct guard07:40:54.100513 UTC:63%; gap99.595744 s.
Final direct guard07:41:37.325080 UTC:63%; gap43.224567 s.
Own watcher52662 stopped by interrupt, confirmed exit130 before07:41:37.
Its remaining output was inspected:07:39:27.286441(64%),
07:40:13.356205(63%),07:40:59.451881(63%). No pause/unknown occurred.
Maximum direct gap120.730954 s: the0.730954 s lapse is explicitly retained.
Research and monitor stopped before the07:44 deadline. No agents remain.

Final rehash confirms parent8d5b7c1846e4df7f85c100c2a1bcac98dfef222ceedfe724f45c457fb34beaf6.
Inherited SP hash ce9564fc91b4b60a1037af7cc6f1f69a81eb31d29260d34fb98ce3d6ab8fb9a1;
BG hash8acff68b241dd8245d9d50cced30e1176eeb0d6594a1afbe469bdb1528a4a89a.
CM6--9 reread here; prior BG/SP full-read scopes remain inherited, not a
new full rereview. Harmonic join selected face/transmission passages read,
hash cf4f6d50838a685fd1c072cf63ce3b3ac1810953f51e73894eeb4e6c692d8b2f.
