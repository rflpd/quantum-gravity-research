# Finite global free BRST/Gaussian realization

2026-10-28. FINAL scoped acceptance; sole owned file.
Physics stopped21:58:40UTC, before parent21:59 deadline; final quota36%.
This concerns the inherited global auxiliary free action, not a physical
positive graviton measure, a local cut, or nonlinear interacting BRST.

## BG1. Blocks and finite-field domains: accepted

Use F=div-d tr/2, Rv=2nabla_(a v_b), A_v=-Box_vector+2,
B=g-Hess G4, A3=-Box+3, L_TT=-Box_tensor-2 on the inherited TT domain.
Then h=t+Bf+Rv has F t=F Bf=0, F Rv=-A_v v and
E(Bf)=-J[f]/2. In I_H=<h,E_H h>/(4kappa), all cross terms vanish:
TT kills Hessian/trace, conserved Einstein terms kill proper Rv, and
F kills the t/B sectors. The blocks are therefore exactly

 I_t=<t,L_TT t>/(8kappa), I_f=-<f,A3 f>/(4kappa),
 I_v=||A_v v||^2/(4kappa).

The scalar sign follows from <Bf,J[f]>=<gf,J[f]>=2<f,A3 f>, not a
positive-metric Gaussian assumption. The inherited projection also shows
completeness on L2: v=-A_v^-1 Fh, h_T=P h, tr B=4 A3 G4;
f=(1/4)(A3+1)A3^-1 tr(h_T), t=h_T-Bf is tracefree and transverse.
All these identities use the complete-H3 proper domains and weak adjoints.

Choose real orthonormal bases in TT/scalar/vector L2, finite orthogonal
projections tending strongly to identity, and real standard finite Gaussian
coordinates. The proposed maps give I_t=|t_coord|^2/2,
I_f=|sigma|^2/2 on the imaginary f cycle, and I_v=|x|^2/2.
Inverse square roots place t and f in their H1/form domains; A_v^-1
places v in H2, so Rv is in H1. Arbitrary L2 basis vectors need not be
smooth, but the quadratic form is defined. Smooth form-core bases may
be chosen if additional finite-rank pointwise operations are desired.

## BG2. Covariance and topology: accepted with strict scope

Writing K_T=L_TT^-1/2, K_S=B A3^-1/2, K_V=R A_v^-1, the complex
BILINEAR covariance is

 D_m=4kappa K_T P_Tm K_T^dagger
       -2kappa K_S P_Sm K_S^dagger+2kappa K_V P_Vm K_V^dagger.

The minus comes from i^2, not from a negative variance of a real Gaussian.
A Hermitian E[h h^*] would have a different scalar sign and is not D_H.
All three K maps are bounded to tensor L2. For fixed J, each error is
K(P_m-I)K^dagger J and tends to zero in L2, with uniform operator bounds.
R5 identifies the strong limit as D_H. No commuting projections or
operator-norm convergence are needed. This proof supplies neither H2
convergence nor slice traces; the finite-rank fields can have less regularity
than the limiting elliptic inverse. It is a cylindrical/generalized-field
realization, not a claim that the continuum field is an L2-valued Gaussian.

## BG3. Quartet and contour: accepted

With sx=c, sc=0, s barc=i b, sb=0, the ODD Leibniz rule gives
s[barc(x-i b/2)]=b^2/2+i bx-barc c. Its BRST derivative vanishes.
Integrating b first yields exp(-x^2/2). Equivalently put b=y-i x:
b^2/2+i bx=(y^2+x^2)/2, an absolutely convergent real x,y Gaussian
cycle with constant Jacobian. The original simultaneous real x,b
integral is not absolutely convergent; the order or cycle matters.
The constant nonzero Berezin normalization cancels in normalized moments.

Do NOT also retain x^2/2 before this integration: that would give x^2
and halve the gauge-coordinate covariance. The quartet REPLACES that
bosonic gauge weight. With c_phys=sqrt(2kappa) A_v^-1 P_Vm c,
sh_m=R c_phys exactly. For finite polynomial/source-exponential tests,
the Gaussian cycle permits the BRST integration-by-parts identities;
there is no claimed nonlinear field-dependent ghost determinant theorem.

## BG4. Actual source scope and exact parent receipt

For fixed L2 K and the original half vertex, the normalized finite
functional is exp(<K,D_m K>/8), and its metric mean is D_m K/2.
Strong convergence proves these fixed-source quantities converge.
Source-independent finite ghost/Jacobian factors cancel in that ratio;
their continuum determinant, replica derivative or entropy does not
thereby vanish or acquire a definition. The actual free source/state
dictionary and fixed C0 have not been changed by this construction.

If R^dagger K=0 weakly, then P_Vm A_v^-1 R^dagger K=0 at every rank,
so the source is independent of x and BRST closed. A bank/window source
has R^dagger(wK)=-2(dw).K and retains its actual defect. The scalar
constrained sector is still present; gauge decoupling does not project
the full source onto charged physical graviton oscillators.

The parent candidate was read in full, sectionsBG1--5/equationsBG1--5,
at SHA256
`8acff68b241dd8245d9d50cced30e1176eeb0d6594a1afbe469bdb1528a4a89a`.
ACCEPT its factors, form domains, finite cycle, quartet and strong-L2
normalized-response claims. No equation correction is required. The
base inverse read was harmonic-resolvent R1--6, SHA256
`0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39`.

The scope restriction in parent BG5 is essential. These global projections
are nonlocal in Euclidean time and do not automatically define a local
Markov/transfer regulator or freely specifiable seam data. Finite Gaussian
conditioning on declared linear observations is possible, but neither
canonical cut-contact convergence nor a physical replica permutation
follows from strong L2 covariance convergence. The conformal cycle realizes
this free quadratic inverse; it does not construct the nonlinear physical
gravity integration cycle, interacting BRST or positive right state.
No full physical cut, E/L, determinant or entropy result is asserted.

Operational: fresh guard21:55:31:38%; watcher78093 live21:55:33 and
repeatedly inspected. Core saved21:56:47, within two minutes. Direct guards
21:56:41,21:57:20,21:58:05,21:58:40. Maximum gap70seconds rounded upward;
cadence complied. Watcher78093 stopped21:58:40, exit130 confirmed.
Parent hash unchanged at close. No agents, external sources, other writes,
independent algebra scripts or remaining research sessions. File frozen
after the final hash receipt.
