# Retarded tensor values: stronger admitted data, conditional grazing test

2026-10-26. Completed bounded review at the requested hard checkpoint.
Only this file is edited. No retarded value theorem or actual-source
counterexample is claimed. The substantive proved improvement is the
larger common radial-weight range for the repaired forcing and the
fully peeled original initial remainder.

## 1. Parent receipt and exact fractional correction

Reviewed all of [RV1--RV7 and their qualifications](holographic_bulk_retarded_value_argument_20261026.md),
lines 1--172, SHA256:

```text
208709f767baebc3f22838f06e09a7cd88754762ef579496e9c0271173b8f8e8
```

Accept the displayed correction, its forcing estimate, and initial-domain
statement with the explicit full-peeling qualification in lines 151--158.
The following checks are independent algebra and weighted integration,
not an import of a scalar propagation theorem.

Set delta=sqrt(5)-2 and Delta=3+delta. In the selected three-component
zeroth profile, the scalar fast infinity root is -delta and its leading
vector is the U slot, with T_b=-U in the full six-slot embedding. It is
simple and differs nonintegrally from the integer fast roots 1 and 0.
The first-order connection lowers an infinity power by one. Consequently,
after subtracting r a+b log r+c+d r^-delta e_U, the remainder and the
needed conormal derivatives are O(r^-1 log^m r). This uses the already
selected fast reflecting model; it does not select a new continuation.

In the five-slot tracefree matrix B_x e_U=3e_Vx. For s=Delta+1,

```text
3-s(s-2)=4-Delta^2=-2Delta,
p_delta=(3d/(2Delta)) T^-delta U' z^(Delta+1)e_Vx.       (VD1)
```

The radial part of Lp_delta therefore cancels, rather than doubles,
the residual 3d T^-delta U' z^(2+delta)e_Vx. The remaining terms are
exactly RV5: its time-second-derivative coefficient is
delta(delta+1), the B_T coefficient is -delta, the spatial-second-
derivative term is negative, and the B_x first-derivative term positive.
All occur in the original full coupled operator. No TT projection is used.

This fractional correction adds a fast mixed power Delta+1>3. Its smooth
cutoff is zero for T/z<=2 and one for T/z>=3. Thus it neither crosses the
model front with a sharp step nor changes the initial data at fixed z.
At z comparable to T it is O(T^4 U'), with derivatives O(T^3 U'). Its
base-energy Cauchy limit is zero. This does not put the earlier integer
z^3 log(z/T) repair into a stronger instantaneous weighted energy space.

## 2. The stronger forcing estimate really follows

Use F_beta(F)=||z^(-1/2-beta)F||_L2(dx dz). For the fractional remainder
before VD1, the decisive radial integral is

```text
T^(4-2beta) integral_3^infinity r^(2beta-5)|e(r)|^2 dr.
                                                               (VD2)
```

The previous e=O(r^-delta log^m r) admitted beta<2+delta. After VD1 the
remainder is e_1=O(r^-1 log^m r), so VD2 is finite for every beta<3.
No endpoint beta=3 assertion or nonvanishing of d is required.

For example the integer-repair term z^3 U'/T has squared weighted
norm proportional to
T^-2 integral_0^(T/3) z^(5-2beta) dz=O(T^(4-2beta)).
The term z^4 U'/T^2 gives the same power. Every term in RV5 has at least
as much radial integrability; substitution z=T rho gives the same
leading time power. The transition cutoff gives Lp=O(T^2 U'+T^3 U''),
and its weighted square-root volume is T^-beta. Hence

```text
F_beta(F_app(T); z<T/2)
 <= C_beta T^(2-beta) sum_(j=1)^4 T^(j-1)||U^(j)||_2,
                             2<beta<3.                 (VD3)
```

On T/2<z<z_* the bounded model value suffices: the first residual uses
integral z^(3-2beta) dz=O(T^(4-2beta)); the z^3 U'' residual is bounded
for beta<3. The fixed upper cutoff lies away from the model front for
T0<z_*/2. Finally integral_0^T0 T^(2-beta)dT is finite precisely in the
claimed sufficient range. Thus RV7 is accepted, including small time.

The added field itself remains locally L6 in the previously specified
boundary-reaching finite Poincare slab. This is a statement about the
explicit approximation, not the actual homogeneous cap or its error.

## 3. Actual initial remainder and what is still missing

The initial-radial review's [RD9](holographic_bulk_initial_radial_domain_review_20261026.md),
lines 222--244, supplies r in z^(4+eta)H_b^k H_X^m after subtracting ALL
displayed coefficients and their first time jets. For

```text
N_beta(r)^2=integral [z^(-1-2beta)(|r_1|^2+|r_0x|^2+|r_0z|^2)
                                  +z^(-3-2beta)|r_0|^2] dx dz,
```

the strongest radial/zeroth term, expressed with dz/z, has the extra
factor z^(6+2eta-2beta) relative to the proved remainder norm. Thus
every beta<3 is admitted, indeed beta<3+eta locally. Ordinary time and
x derivatives are less restrictive. At upper radial infinity increasing
beta improves the old weighted energy integrability. Convergence uses
the source-coefficient/remainder topology of RD9--10, not arbitrary X2
compact approximation. The construction has not discarded the other
initial families a,c,gamma, independent source jets, or their forcing.

Consequently the next estimate can be posed on a common interval
2<beta<3, rather than insisting on the single beta=2 norm. This is a
concrete enlargement of the usable input class. It is not a theorem
that the full retarded tensor map takes that class into Lq or TD8.

## 4. Grazing packet: verified scales, not a completed counterexample

Use the actual six-slot matrices [TE1--TE4](holographic_bulk_tensor_energy_argument_20261026.md),
lines 10--65. For phase T+x and B=B_T+B_x, the leading amplitude is
E(T/z)e_1 f(x+T,z), E(r)=exp(-rB/2), with B^5=0. Its leading tangential
entries grow as r^4. A packet at z comparable to epsilon with radial
width epsilon and x width one therefore has the formal scales

```text
N_beta(initial) ~ k a epsilon^-beta,
||value||_Lq(dV_g; finite slab) ~ a epsilon^(-4-2/q).    (VD4)
```

The second formula uses physical volume dV_g=z^-3 dT dx dz. It concerns
a boundary-reaching slab, not a fixed compact interior region bounded
away from z=0. Radial diffraction suggests k epsilon^2 tending to
infinity; taking k=epsilon^(-2-eta_k) gives ratio
epsilon^(beta-2-2/q+eta_k). This would require beta>=2+2/q for a
uniform estimate IF a sufficiently accurate full reflecting packet were
constructed. It is not yet such a construction.

An additional exact first-residual check was performed in memory. For
the homogeneous radial symbol z^mu E(r)e_1, write

```text
M_mu=(1-r^2)d_r^2+[(2mu-3)r I+B_T]d_r+C-mu(mu-2)I.
g_1(r)=-(1/2)E(r) integral_0^r E(-s)M_mu[E(s)e_1] ds.  (VD5)
```

The six polynomial degrees of E(-r)M_mu[E(r)e_1] are 0,0,1,1,2,2;
those of g_1 are 5,5,4,4,3,3. The first corrected amplitude has radial
homogeneity z^(mu-1), so its largest term costs two further inverse
powers of epsilon relative to the leading amplitude, consistent with
1/(k epsilon^2). This check includes C and B_T, and confirms a genuine
cancellation of higher possible polynomial degrees. It does NOT bound
all subsequent coefficients or the exact remainder uniformly as
epsilon tends to zero. A Mellin-symbol check also does not by itself
control a compact radial envelope or reflection. Those are the missing
steps before VD4 can be promoted to a counterexample.

The leading ansatz alone has a nonzero residual. Applying the proposed
value estimate to it while ignoring the forcing norm is invalid. The
old energy-counterexample argument, taking k to infinity at fixed
epsilon first, does not preserve a nonzero normalized value lower bound.
No new value counterexample is claimed here.

The actual original data also have a fixed Gaussian x graph norm. A
carrier with k tending to infinity has cost exp(sigma k^2) in that norm.
Thus even a completed unrestricted N_beta packet counterexample would
not by itself refute a theorem on the actual Gaussian prepared range.
Nor does VD4 refute TD8: its weight is different from unweighted physical
Lq and can suppress a boundary collar. These distinctions are essential.

The proposed beta threshold, if ultimately proved necessary, leaves a
nonempty range 2+2/q<beta<3 for every q>2. In particular q=6 permits
7/3<beta<3, now compatible with VD3. Before the fractional repair the
available beta<sqrt(5) did not leave this L6 window. This identifies a
specific improved target without claiming its propagation estimate.

## 5. Scalar cascade and final scope

Read [the action review](holographic_bulk_retarded_value_action_review_20261026.md),
VA1--VA7 and its domain discussion, lines 16--187 as available during
this interval. Its domain caution is concrete: the original U~U_0 z^3
gives U/z^2~U_0 z, with scalar radial form integral
integral z^-1|partial_z(U/z^2)|^2 dz divergent when U_0 is nonzero.
Therefore ordinary positive scalar energy of every rescaled intermediate
cannot establish the desired tensor value result. The inverse factors,
Ward Cauchy data and induced scalar boundary conditions must be retained.
No independent validation of every cascade algebra identity is claimed
in this domain receipt; the parent separately checked VA5--VA6.

Verified here: RV1--RV7's fractional cancellation, full small-time
weighted forcing estimate, and compatibility with the fully peeled
initial radial class. Unresolved: the retarded value/B2 map on that
class, uniform grazing residual control, and the actual complete-source
TD8 limit. No physical selected-E/L or entropy completion follows.

Operational receipt: fresh AGENTS and both checkpoint tops were read;
direct guards and the dedicated 45-second watcher were inspected. The
12:22:35 direct guard reported 51% remaining. No agents, new source
data, numerical campaign, script file, or frozen-file edits. The small
polynomial check was symbolic and left no artifact. Research stopped
when the hard-checkpoint instruction arrived; saving the existing review
finished late, at 12:29:28 UTC. No further derivation was undertaken.
The final direct guard reported 50%. The dedicated watcher (session
6989, 700-second duration) had already exited; its completion was checked.
The direct-guard interval during final drafting exceeded two minutes;
the automatic watcher continued, but this does not satisfy the separate
direct-check cadence. This operational overrun is recorded explicitly.
