# Local interior-face limit of the full canonical contact kernel

Independent bounded review,2026-10-30. Only this new file owned; no agents.
Initial read07:13 was interrupted before any derivation/file save. Resumed
07:20:10 with fresh guard65%; own watcher67900 confirmed live. Stop07:27.
Read CM1--9, SP1--4, canonical-kernel CK1--6 and the inherited full inverse.

## LF1. Concrete local theorem and hypotheses

Let Sigma={tau=0} in complete Poincare H3. All tangential tests are smooth
six-vectors with compact support K in0<z<infinity, x finite, strictly away
from any artificial tangential edge. Use CM's q-frame and FLAT dtau dz dx
dual pairing. D is the FULL inherited inverse, including trace reversal,
not its TT or ADM projection. A=a0 S3 is invertible but indefinite.
Write the static action row S=A partial_tau+T and its configuration
Hessian H=-A partial_tau^2+B partial_tau+V, where B=T^t-T and V=V^t.
T has tangential differential order at most1; V at most2. Transposes are
formal bilinear transposes on compact tests. CM's symmetric polarization
shift C preserves this action relation. No positive phase covariance is
assumed. Fourier convention is inverse transform exp(i xi t)/(2pi).

Then the scalar distribution obtained by tangentially testing each of
D, i S D, i D S^t, and A delta-S D S^t has a sharp normal-separation
limit: QQ and the COMBINED PP are continuous at t=tau-tau'=0; PQ and QP
have finite one-sided limits, with jumps respectively -i<f,g> and
+i<f,g>. All pairings here use the full six-slot identity, not S3 or an
ADM projected bracket. The proof below controls the actual continuum
inverse and gives finite test-seminorm bounds, not just finite matrices.

## LF2. The global domain supplies the missing uniform estimate

In q-frame the auxiliary P_xi is self-adjoint on the inherited complete-H3
fiber form domain and has P_xi>=1 for almost every real time frequency. This follows
from the actual full tensor form gap and its time-Fourier disintegration.
Let ||q||_w^2=int z^-3|q|^2 dz dx. Flat Hessian/source conversion gives
H_xi=(1/(4kappa)) z^-3 S3 P_xi,
D_xi g=4kappa P_xi^-1 S3^-1 z^3 g.
Thus for compact tangential tests f,g, uniformly for almost every real xi,
|<f,D_xi g>_flat|<=C_K ||f||_L2 ||g||_L2.                 (LF1)
This is a positive norm bound on an indefinite bilinear inverse; the
gap is used only for P_xi. No uniform flat-space bound on A^-1 at z=0
or infinity is assumed. Compact supported smooth sections are in every
fiber operator core needed below, so D_xi H_xi u=u is legitimate there.
Only the almost-everywhere direct-integral statement is needed. No separate
pointwise fiber continuity or invertibility at an exceptional xi is inferred.

## LF3. Finite continuum inverse expansion on test functions

H_xi=A xi^2+i xi B+V. For g in C_c^infinity(K), define differential
operators u_0(g)=A^-1g, u_1(g)=-i A^-1 B u_0(g), and
u_j(g)=-A^-1[i B u_(j-1)(g)+V u_(j-2)(g)].
Each u_j has the SAME compact support and differential order at most j.
Set U_m(xi)g=sum_(j=0)^m xi^(-2-j)u_j(g). Direct application gives
H_xi U_m g=g+xi^(-m-1)[i B u_m+V u_(m-1)]g
                         +xi^(-m-2)V u_m g.             (LF2)
Using the actual inverse on the remainder and LF1 proves, |xi|>=1,
|<f,(D_xi-U_m)g>|<=C_K |xi|^(-m-1)||f||_L2||g||_(H^(m+2)).
All norms are on a fixed compact tangential neighborhood. This is a
finite resolvent identity with controlled remainder, not a uniform
operator-norm expansion in unbounded V or an infinite Neumann series.
It remains valid when f,g are replaced by polynomial-in-xi compact tests.
In particular m=3 controls the two first-order S rows with error O(xi^-2).
Tangential derivatives in T are moved to the test; none acts on an
uncontrolled rough inverse output. H6 for both tests is a conservative
finite bound for every remainder used here.

## LF4. Normal-frequency cancellation and the actual sharp limit

The leading terms are D_xi=xi^-2 A^-1-i xi^-3 A^-1 B A^-1+...,
under the test-function remainder estimate LF2. With S_+=i xi A+T,
S_-=-i xi A+T^t, the constant term of S_+ D_xi S_- is A.
Its xi^-1 coefficient is i(T^t-T-B)=0, using the SAME action relation.
Therefore, as tangentially tested symbols,
QQ=O(xi^-2), PP=A-S_+D_xi S_-=O(xi^-2),
PQ=i S_+D_xi=-Id/xi+O(xi^-2),
QP=i D_xi S_-=+Id/xi+O(xi^-2).                         (LF3)
LF1 controls bounded xi after derivatives are put onto compact tests.
Choose a smooth even high-frequency cutoff chi, zero near0 and one for
|xi|>=2. The QQ/PP symbols and the mixed remainders after subtracting
their indicated chi/xi terms belong to L1(dxi), with compact-test bounds.
Their inverse transforms are continuous. Since inverse(PV1/xi)=
(i/2)sign(t), and its low-frequency subtraction is continuous at zero,
the two mixed jumps in LF1 follow. The regular mixed part need not vanish.
Dropping A delta instead leaves the uncanceled normal delta and destroys
this PP face limit. Using an unrelated row with B!=T^t-T can also leave
a mixed-type PP jump; the actual action polarization removes that term.

## LF5. Two-time face smearing and exact meaning of the limit

For normal smearings rho_e(tau),sigma_e(tau') of mass1, uniformly bounded
L1 norms and supports shrinking to0, tangentially tested QQ and combined
PP converge to their continuous separation-kernel value at0. This follows
either by continuity or by the L1(dxi) bound and dominated convergence of
rhohat_e(-xi)sigmahat_e(xi). It is a joint TWO-TIME limit, not merely an
evaluation along one selected curve in tau-tau'. More general approximate
identities need the usual concentration/vanishing-tail hypothesis too.

For mixed blocks write PQ=R_pq(t)-(i/2)sign(t)Id and
QP=R_qp(t)+(i/2)sign(t)Id, with R continuous at0. If the two normal
supports are side-ordered so tau-tau'>0 (or<0), their limits give the
corresponding sign and the stated jumps. Identical normal mollifiers in
the two slots give the midpoint value because the sign integral cancels
under exchange of the integration variables. Arbitrary differing jointly
shrinking mollifiers need NOT give that value; their relative ordering
can interpolate the jump. Thus there is no unspecified mixed diagonal.

The bounds above are continuous bilinear bounds by fixed compact H6 test
seminorms. They therefore define distributional kernels on Sigma x Sigma.
They are not claims of smooth kernels at coincident tangential points,
positive covariance, pointwise momentum fields or an invertible face block.
The face here is the original static Poincare tau slice (and its translated
copies); no proof for a general moving/curved face has been inserted.

SP's global finite projections are not asserted to satisfy these estimates
uniformly on shrinking tests. First take their established fixed-spacetime
smearing limit, then the combined continuum face limit above. An arbitrary
simultaneous projection/mollifier limit requires additional regulator
control. This is an actual continuum kernel result, not that extra claim.

## LF6. Parent NF1--5 receipt and source-response distinction

Read the COMPLETE candidate at SHA256
1018eeb18b48c143755a7967e2f130d94a621f425201e48e3999444692508a93.
ACCEPT NF1--3 in their finite-spatial-regulator scope: action transposes,
the constant and xi^-1 cancellations, leading PP coefficient
V-T^t A^-1T, mixed signs and distinction from arbitrary SP projections.
The finite-frequency nonsingularity hypothesis is essential there; no
positivity of the indefinite A is used. Parent finite controls were not rerun.

ACCEPT NF4: the admitted full D_H:L2_invariant ->H2_invariant bound,
smooth frame conversion and local trace theorem on a compact interior
patch give q|Sigma in H^(3/2), (i S q)|Sigma in H^(1/2) for a fixed
admitted L2 source. Source L2 convergence gives these response-trace
limits for D_H, not for arbitrary D_m known to converge only strongly L2.
This is distinct from the two-face covariance theorem: a face delta is
not an L2 source. Neither result admits an arbitrary noncompact preparation.
NF5 correctly isolates the continuum/contact obligation; LF1--5 discharge
its static compact-interior covariance part under the inherited complete
inverse domain. RT endpoints, artificial-edge terms CM7, ghost/constraint
transmission, replica cycles and the physical selected state remain outside.

## LF7. Provenance and operational limitation

CM1--9:4a4408295d72423a776a4f6878d350d411f1ff9489fa8b0dcadc5684b6f20c1d.
SP1--4:ce9564fc91b4b60a1037af7cc6f1f69a81eb31d29260d34fb98ce3d6ab8fb9a1.
Canonical review:e0c142b3230f95eef80739266d0ab04ad6cce8708873d5875f16be6ec711d3f7.
Full harmonic inverse:0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39.
The inherited reflecting-domain T12--13/form-gap and BG strong-projection
scope were targeted reads. No new numerical calculation or literature
search was needed for the finite-residual proof on compact smooth tests.
Core LF1--4 saved07:24:11. The07:21:40.242--07:24:11.314 direct-guard gap
was151.072seconds and exceeded120; live45s samples do not cure that lapse.
It was reported and is not represented as compliant cadence.
The final07:24:11.314--07:26:54.512 interval was also163.198seconds,
another cadence lapse. Physics stopped07:26:54 before07:27; final guard64%.
Own watcher67900 stopped after inspection (exit130); no agents launched.
Only this new review file was edited; all other research files remain frozen.
