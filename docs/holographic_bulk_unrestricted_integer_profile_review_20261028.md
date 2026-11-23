# Unrestricted integer Cauchy profiles: selection and boundary completion

Independent bounded review, 2026-10-28. Only this file owned; no agents.
Start21:03:31UTC, quota49%; own45s watcher40125 confirmed live.
Read445 checkpoint, GL2, BC1--8, complete front/boundary/domain reviews,
original TC1 matrices and targeted reflecting-domain T1--5,T11--14.
Partial due21:10; physics stop21:15UTC.

## UI1. Decision and the actual enlargement

The finite N=10 selected construction admits the FULL GL2 integer data.
The original TC2 U-only ansatz does not by itself do so. The generalized
FR2/BC1 hierarchy does: its proof extends to arbitrary leading five-slot
value/velocity data as shown below, not just arbitrary higher levels.
No new slow trace or worse front exponent is forced by this enlargement.
This is a finite coefficient-family theorem, conditional on its input
spatial norms; no actual replica coefficient secant is inferred.

Use slots(a,b,v_T,v_x,U). The original M_s is
(1-r^2)F''+[(2s-3)r Id+B_T]F'+[C-s(s-2)Id]F,
C=diag(0,0,3,3,4), and the exact generalized hierarchy is
M_(3+j)F_j=-B_x partial_x F_(j-1)+partial_x^2 F_(j-2).
At r=0 the principal coefficient is Id: arbitrary A_j=F_j(0) and
V_j=F'_j(0) determine a unique ordinary pre-front solution. All higher
r derivatives are determined, not additional prescribed jets.

GL2 uses A0 in span(v_T,v_x,U), A1 in all five slots, V0=0,
V1 in span(v_T,v_x,U), and V2 in all five slots; set A_j=0 for j>=2
and V_j=0 for j>=3 for this matching construction. Actual higher terms
stay in the remainder. The value is sum z^(3+j)A_j and ordinary velocity
sum z^(2+j)V_j, so V2 is compulsory for matching order z^4.
The slot-spans above are algebraic spans of allowed jets, not a claim
that all their coefficient functions can vary independently of Ward.

## UI2. Exact time-parity decomposition and coefficient span

Let R=diag(1,-1,-1,1,1). Direct multiplication gives
R B_T=-B_T R, R B_x=B_x R, RC=CR.
Thus F(r) -> R F(-r) preserves M_s and the full hierarchy.
Reflection-even data satisfy RA=A, RV=-V; the complementary data obey
RA=-A, RV=V. Every pair splits as
A_+=(A+RA)/2, V_+=(V-RV)/2,
A_-=(A-RA)/2, V_-=(V+RV)/2.
Do not confuse this with the spatial block splitting:
S=diag(1,-1,1,-1,1) commutes with B_T,C and anticommutes with B_x.
The old alternating TC2 construction used this latter splitting too.

For a precise GL2 generating list, on y=0 write
c=c_x, d=c_y, u=u, e=partial_y c_y, v=partial_y c_x,
p=partial_y u, f=partial_y^2 c_y, h=partial_y^2 c_x, k=partial_y^2 u.
These nine functions and their first x derivatives produce every GL2
entry. The old reflection-even list is(c,u,e,h,k); the new list is
(d,v,p,f). The latter contributes exactly
delta A0=(0,0,i d,0,0),
delta A1=(0,i(v+d_x)/4,i p/2,0,0),
delta V1=(0,0,0,i v,i p),
delta V2=(i(v_x-f)/4,0,0,i p_x/2,-i(f+v_x)).
Thus the previously missing components form the opposite time-parity
class, not an infinite or fractional radial family. Complex Wick factors
cause no difficulty: the real profile maps extend complex linearly.

## UI3. Closing the leading-profile selection step

FR1 initially fixes its old f0; its later full-space proof can be applied
at s=3 as follows. For ANY leading A0,V0, integrate the homogeneous
five-slot M3 equation from r=0 to the front. B_T has eigenvalues
(-4,-2,0,2,4); the front residue has five semisimple zero roots and
five positive roots(1/2,3/2,5/2,7/2,9/2).
Consequently there are five analytic and five fractional/logarithmic
branches. The analytic recurrence is invertible at every positive
integer degree. Continue the common analytic part to r>1; its five
one-sided fractional homogeneous additions are the only free choices.
The jump matrix 5Id+B_T is invertible, so analytic jumps introduce an
inadmissible delta; the positive half-integer branches add no front delta
when their equations are interpreted distributionally as in FR9.

Their five slow traces at infinity define a square connection matrix.
If a combination g of those one-sided modes has all slow traces zero,
Y=z^3 theta(T-z)g(T/z) solves the homogeneous tensor equation with zero
initial data. For p>0 its Laplace transform is
Yhat(p,z)=z^4 integral_1^infinity exp(-p z r)g(r)dr.
Fast infinity powers give precisely z^2,z^3,z^Delta (and their fast
log descendants); the finite-r part is O(z^4). At large z the transform
decays exponentially. Hence it belongs to the complete radial form domain.
T12's fixed Wick similarity and T13's positive Euclidean fiber gap force
Yhat=0. Laplace injectivity gives g=0, so the square slow-trace matrix is
invertible. This proves existence and uniqueness of the selected leading
profile for arbitrary A0,V0, with the SAME inherited reflecting traces.
No form-uniqueness assumption is imposed on arbitrary small-H^sigma fields.

At s=3+j the identical argument has powers z^2,z^3,z^Delta plus
O(z^(s+1)); the five-dimensional one-sided freedom is unchanged. A chosen
inhomogeneous continuation is adjusted by these five homogeneous modes.
The predecessor forcing has only fast tails. Thus the affine slow-trace
selection is solvable at every finite level without an extra Cauchy
constraint. Gauge/Ward compatibility remains a property of the assembled
actual data and contacts, not an additional restriction manufactured here.

## UI4. Uniform finite front estimate for the added sector

At s=3+j the front roots are j+1/2,j+3/2,j+5/2,j+7/2,j+9/2.
Nonanalytic forcing of power beta is solved starting at beta+1;
resonance adds finite logs but never lowers that power. Analytic forcing
has a common analytic particular solution. Thus for arbitrary five-slot
data the nonanalytic remainder starts no earlier than
alpha_j=min(j+1/2,alpha_(j-1)+1,alpha_(j-2)+1),
with absent indices omitted. The sequence through j=10 is
(1/2,3/2,3/2,5/2,5/2,7/2,7/2,9/2,9/2,11/2,11/2).
All fixed derivatives satisfy the corresponding power/log estimates by
the finite convergent Fuchsian system, not just an indicial calculation.
The determinant of the analytic-jump matrix is
(2j+1)(2j+3)(2j+5)(2j+7)(2j+9), so matching is automatic for a solution
with no delta forcing. The highest delta-derivative coefficient is also
invertible; no point-supported homogeneous freedom has been missed.

The EXACT residual is
R10=z^12(B_x partial_x F10-partial_x^2 F9)-z^13 partial_x^2 F10.
It contains no r derivatives of F9/F10. Hence its front regularity is
H^b for every b<6, including b=5+sigma for0<sigma<sqrt(5)-2.
This estimate covers the new leading v_T and v_x values and all GL2
velocity entries. Individual fields may still have a square-root front;
no positive first-derivative energy for the entire explicit field is claimed.
No nonzero front amplitude is asserted for any particular added datum.

## UI5. Infinity span and all BC boundary corrections survive

The homogeneous fast radial exponents remain2,3,Delta; slow exponents
remain0,-1,1-sqrt(5), with multiplicities2,2,1 in this tracefree problem.
Removing the SAME five slow traces leaves, at level j, the infinity
power lattices j+1-integer and j-delta-integer, delta=sqrt(5)-2.
Leading terms are r^(j+1)Ainf_j in both tangential slots,
r^j(binf_j log r+cinf_j) in both mixed slots, and r^(j-delta)Dinf_j
in the scalar slot. These infinity coefficients are NOT the initial A_j.
The next r^(j-1) coefficient is affine in log r because I4=C-8Id
is invertible. This proves the BC4 span for unrestricted initial data.

Direct matrix multiplication confirms that both B_T and B_x send the
whole tangential block into the mixed block, and B_x sends the scalar
block into the mixed block. Therefore R1 and Rdelta in BC6 remain mixed,
even with every added parity component. BC7's resonant inverse
P3=log(z/T) R1/4 and P_(4+delta)=Rdelta/(2Delta) are unchanged.
I4 and I5=C-15Id are invertible on ALL five slots; their determinants
are -6400 and -356400. Thus the four corrections of powers3,4,4+delta,5
remove exactly the same boundary forcing terms through power3.
The differentiated remainder starts at3+delta and has the same finite
conormal bounds. No additional slow trace, resonance, or correction
power appears just because the Cauchy data lack reflection symmetry.

## UI6. Quantitative finite norm and original-kernel identification

One conservative explicit sufficient input norm is
S=sum_(A0,A1,V1,V2) ||entry||_(H_x^22), summed over their five slots.
This avoids any claim of an optimal regularity threshold. A path from
level j to level n costs exactly n-j ordinary x derivatives. Thus F10
uses at most10 input derivatives; the completed residual uses at most15
(the last two can come from partial_x^2 P5). FP7 then asks for at most
six additional x derivatives. H22 dominates these finite requirements,
the pre-front estimates, the upper transitions and the explicit L6 bound.
For fixed cutoffs and N=10 this yields
integral_0^T0 J_sigma(LQ_app) dT + N_tail(Q_app) <= C S.
The small-time forcing power is still T^(9-sigma), with higher powers,
and the boundary margin is delta-sigma>0.

The read common-domain proof uses full matrix-valued sums, not parity:
source-level approximations recompute all scalar injection rows; the
repair has zero weak tensor initial jets; Green transposition has zero
radial flux, including the integrable first front derivative. Its original
Cauchy functional retains B_T Q/z and every induced scalar contact.
Consequently Q_app-D(LQ_app)=U_H(the assigned integer data), with
N_tail of this difference bounded by C S. The same estimate applies to
differences of coefficient lists. This uses the admitted original full
reflecting kernel, not uniqueness in the small tensor value space.
The complete trace, gamma/chiral families and remainder stay separate.

## UI7. Localization and what the theorem does not require

The five-slot hierarchy requires arbitrary consistent value/first-velocity
data, not a separately imposed Ward constraint on each coefficient or on
each cutoff piece. The scalar rows of its correction/injection are always
derived from the same tensor, with their normal root and contact Z kept.
Actual Ward/source relations still belong to the complete assembled data.

In particular multiplying both actual jets by a lateral chi is NOT the
same as building a chiral solution from chi a0,chi b0. The latter has
velocities ((chi b0)_x,(chi a0)_x), adding chi'(b0,a0) at order z^2.
Those terms cannot be called a z^(4+eta) global remainder. Extend the
finite extracted coefficient list with fixed cutoffs and construct the
auxiliary peels with their own required jets; add the separately localized
actual remainder. This auxiliary initial sum agrees with the actual two
jets wherever the cutoffs equal one. Retain its exact discrepancy outside
that region and all upper/lateral operator commutators. If that region
contains the entire initial causal past, the admitted reflecting kernel's
finite propagation excludes the discrepancy from the observation.
The integer theorem itself adds no further cutoff constraint; it accepts
the resulting assigned coefficient lists. This does not convert a
truncated Euclidean source into the full nonlocal prepared inverse.
No L1 J_sigma bound is asserted for arbitrary postmultiplication chi Q_app:
its lower-power lateral commutators need not satisfy that forcing norm.
Build the hierarchy from the extended coefficient list; treat any remaining
exterior initial discrepancy with its retained original Cauchy functional.

LT1--5's local-translation-resolvent proof is outside this read scope.
No actual coefficient membership/secant, source-adapted elliptic estimate,
complete replica cap derivative, compact physical pairing, E/L or entropy
conclusion follows merely from the unrestricted-profile theorem proved here.

## UI8. Read hashes and controls

GL2:424d129ed87894729b7725af8900c8919e066ad8ee56fe98dbab365e8afcbca5.
BC1--8:d7b7b66afc969a1eb8e42f5e8d4500602916963c6c71f6fcea7a1214e24135e0.
Boundary domain:645365fd960804b266d8b93b52aac1db355a70af0aba6089695cba872041d99f.
Front proof:e83e6fc961a820e602fb84a031f53c65a78233592fa3e154d54a993a71d333f0.
Original TC matrices:1a4ced55eb571c839ab1e3644a0ea1c81c80ebce8de6cdebd6dc4be289481116.
Reflecting domain:42a57f0129001a8c6e7b932695f26cab81e7a8634130020392ad11cba8ba05c0.
Exact inline algebra checked both parity involutions, all five front
eigenvalues, the front/jump determinants, recursion through10, both
boundary inverses and the three block-span identities used in UI5.
Twenty further component residuals check the new GL2 parity list in UI2.
Finite derivative bookkeeping gives15+6=21, within the stated H22 input.
The selection conclusion uses the saved form-gap proof, not these checks
alone. No new ODE fit, infinite-series sum or external theorem is claimed.

Operational correction: the21:06:40.121--21:08:50.216 direct-guard interval
was130.095seconds, exceeding120. Live45s watcher readings do not cure it.
The lapse was reported immediately after that save and is not represented
as compliant cadence. The partial proof was on disk before21:10.

## UI9. Targeted LT6 receipt and the stronger endpoint norm

Read LT6 ONLY (and its preceding localization paragraph) at current SHA256
78316d79e59cec3f3306de0d3f34d823341273a74c980f564d0f2f7e04eddc08.
ACCEPT its compatible localization strategy, conditional on the separately
proved coefficient/two-jet remainder domains and the admitted original
reflecting kernel. The auxiliary pair must be extended exact peel jets
PLUS the localized high-order remainder extracted before localization.
It agrees with the actual pair on an open neighborhood of the entire
initial causal past. The retained exterior discrepancy is excluded by
finite propagation, not estimated as a falsely high-order remainder.
No nonlocal constraint projection or pre-inverse source truncation occurs.
UI1--6 supply LT6's integer range. This receipt does NOT approve LT1--5.

N_tail alone does NOT imply N_EP. To check the extra implication, reread
EM3--5 at65c1a25ec6ec2894ffa46ff107c1ff187f2f0f488ff932ad371292fb5a1e411d,
and SV3--4's two-jet bounds at
78486f1cb89dd09031a6b6c60ad5c8ee228e807457bcf9d01cbd2535356c9171.
For the fixed closed optical B and reference chart, the unrestricted
integer field has the SAME decomposition Q_app-D(LQ_app).
UI5's infinity powers, bounded front values and finite coefficient norms
give |Q_app|<=C S z_L^2(1+|log z_L|)^M uniformly on the finite wedge.
The weak error has |q_weak|<=C z_L^(1/2)|w| with
||Ext(w)||_H^sigma<=C S by FP5's stronger conclusion, not by N_tail.
EM4 therefore gives a separate bound N_EP(U_H(integer data))<=C S.

Explicitly, for r=6/(3-2sigma)>2 and p=r/(r-1)<2, its dual weight obeys
integral K_EP^p dflat<=C integral_0^V v^(-p/2)dv
 times integral_R exp[(3p/2-3)|t|]dt < infinity.
Holder and flat Sobolev control the weak part. The good part's z_L^2
power leaves v exp(-3|t|) times an integrable logarithmic polynomial.
These estimates apply unchanged to coefficient-list differences.

Consequently IF LT1--5 and the cited scalar/remainder input domains
supply strong secants, the actual auxiliary/local cap secant converges
also in N_EP: the two-data chiral lift is z_L^2, both scalar lifts are
z_L^Delta in H_x^1, and the homogeneous peeled remainder has the admitted
H^sigma representation. This uses the decomposition, not a conversion
of an abstract tail norm. It concerns the SAME reference B/chart/window
and the endpoint mean's ordered placement assumptions; no full physical
cut, varying window/source-word identification, E/L or entropy follows.

Final receipt: LT/GL hashes rechecked unchanged. Physics stopped and own
watcher40125 closed21:12:45UTC (exit130), before21:15. Final direct guard
and watcher reported47%, above35% stop. The one130.095s cadence lapse
is recorded above. No agents launched; only this new review file edited.

## UI10. Final targeted assembly receipt

Resumed for the parent-requested CA2--3 read at21:13:59UTC; fresh guard46%,
new watcher54479 confirmed live. Read the complete assembly document at
df857133d3a8c7868dde34c48b51fe514c4daa7b03217bd3799039f33605ab14,
with approval scope LIMITED to CA2's norm implication and CA3's product rule.
ACCEPT CA2 conditional on LT strong coefficient/secant estimates and the
stated other-lift/remainder bounds. CA1's integer H24 dominates UI6's H22.
The explicit U^2 log^M good bound and U^(1/2) H^sigma weak representation
give EM7--8 for differences, so their continuous linear sum carries the
strong cap secant into the SAME fixed-reference N_EP. This is not inferred
from N_tail alone and does not independently validate all CA1 domains.
ACCEPT CA3's bounded bilinear product rule PROVIDED its stated strong
dual-N_EP derivative of M_c,n holds in that same reference word/chart.
Then M_c,n is uniformly bounded near1 and the displayed secant splitting
has both remainders tending to zero. No extra period derivative is added
if it is already part of that declared functional derivative. This
receipt does not newly audit checkpoint421's dual-norm/transport premise,
LT1--5, physical placement or the full E/L identification.
Resumed review closed21:14:31UTC; final guard46%, watcher54479 stopped
(exit130), with direct-guard cadence compliant during this short receipt.
