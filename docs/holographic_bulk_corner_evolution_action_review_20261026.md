# Corner evolution: Ward compatibility and reflecting branch selection

2026-10-26. Completed bounded independent review, core saved at 11:41 UTC.
Only this new file is edited. Original kappa, source, preparation, Cauchy
contacts and boundary realization are kept. No numerical ODE is run.

**Accept the nonzero square-root proof for the reduced IR8 model.** Its
leading polarization is compatible with the Ward root. For continuation
past the front, the model has three independent one-sided fractional
solutions invisible to its original Cauchy data. The inherited reflecting
condition fixes their coefficients by the three slow-mode traces. Below
is an exact connection-matrix prescription and a uniqueness argument;
neither is a transfer theorem from the model to the full prepared cap.

## 1. Exact model and the Cauchy interface source

Write Y=(a,v,u), with metric frame components

```text
q_TT=a+u/2, q_xx=a-u/2, q_Tz=v, q_zz=u,
q_Tx=q_xz=0,  tr q=0.
L Y=Y_TT-Y_zz+z^-1 Y_z+z^-1 B Y_T+z^-2 C Y,
B=[[0,2,0],[2,0,3],[0,4,0]], C=diag(0,3,4).             (CA1)
```

For q=z^3 f(r), r=T/z, this is the parent's equation
(1-r^2)f''+(3r I+B)f'+(C-3I)f=0. Its retained forced initial data are
Y_0=z^3(0,0,u0), Y_1=0, u0=3kappa A. They are a definite component of
the full initial expansion, not the entire cap data.

The causal extension across the INITIAL slice has the exact distributional
source

```text
L[theta(T)Y]=delta'(T)Y_0
                     +delta(T)[Y_1+z^-1 B Y_0],
B Y_0=(0,3u0 z^3,0).                                 (CA2)
```

The second row in CA2 is essential: the first-time connection coefficient
contributes an initial delta, even when Y_1=0. This formula uses the
normalized frame operator L. It is not a new gravitational half-vertex;
P=z^2 L and E_H=S P/2 retain their original normalizations. Applying the
same reflecting retarded kernel to CA2 is the causal Cauchy prescription.
Dropping its connection row changes that prescription.

For a radial cutoff of the data at large z, the positive real time-Laplace
transform must solve

```text
[-partial_z^2+z^-1 partial_z+p^2+p B/z+C/z^2] Y_hat
             =p Y_0+Y_1+B Y_0/z,       p>0.             (CA3)
```

Its lower end is the inherited fast form domain and its upper end is the
Euclidean regular/decaying resolvent branch for the cutoff forcing. This
is a precise alternative test for any proposed time-domain continuation.
The cutoff can be placed outside the causal past of the corner under
study; no extra Poincare-horizon data are introduced.

## 2. The square-root mode is not forbidden by the Ward condition

In this three-component sector the exact covariant Ward components are

```text
F_T=-a_T+v_z-3v/z-u_T/2,
F_z=-v_T+u_z-3u/z,
F_T=-z^2[a'+r v'+u'/2],
F_z=-z^2[v'+r u'].                                    (CA4)
```

The original forced initial values and the equation give
F|Sigma=0, partial_T F_T|Sigma=u0 z/2 and partial_T F_z|Sigma=0.
This is the previously normalized nonzero stress root, not F=0 at all
times. In particular the conserved-source removal of a Euclidean vector
square does not remove this Cauchy root.

The parent's leading fractional eigenvector is
e_-=(1/2,-1,1). In full tensor components its polarization is exactly

```text
q_sing = c_* z^3 sqrt(1-r) (dT-dz) tensor (dT-dz)
              in the fixed frame component matrix.              (CA5)
```

The notation in CA5 specifies that matrix, not an extra coordinate-frame
power of z. The covector (1,0,-1) is null. Substituting this eigenvector
in CA4 shows that both potentially singular (1-r)^(-1/2) coefficients
vanish: 1/2-1+1/2=0 and -1+1=0. Its Ward remainder starts at order
sqrt(1-r), with coefficients also receiving the next Frobenius terms.
Thus the nonzero square-root coefficient is consistent with the initial
Ward root. A principal null/gauge polarization is not permission to
discard the mode, its lower-order completion, the retained contact Z,
or an RT/action face contribution.

## 3. Why continuing the interior ODE alone is ambiguous

Let f_< be the unique real analytic solution for 0<=r<1. Continue it
around the front on the two complex banks and use their average as one
real distributional continuation f_av. This is a reference continuation,
not yet a claim that it satisfies the reflecting boundary condition.

Let g_1,g_2,g_3 be the three real fractional Frobenius solutions for r>1,
with leading powers 1/2,5/2,9/2 and eigenvectors e_-,e_0,e_+. Include the
resonant higher-power logarithms when they occur. Each one can be extended
by zero for r<1 as a homogeneous distributional solution. There is no
delta source at the front: the identity x partial_x^2 x_+^p=
p(p-1)x_+^(p-1), by distributional continuation, supplies precisely the
indicial cancellation. The fields vanish continuously at the front.

An analytic step solution would instead create a delta proportional to
(5I+B)g(1); that matrix is invertible. Hence there are exactly three
front-supported homogeneous additions of this local type, not three
independent analytic jumps. The general real continuation with the fixed
interior solution is therefore

```text
f_>(r)=f_av(r)+sum_(j=1)^3 c_j g_j(r).                  (CA6)
```

Initial Cauchy values alone cannot determine the c_j: these additions
live on T>=z and vanish on the initial interior. This is the specific
place where the boundary realization, rather than a choice of complex
bank, must be used.

## 4. Exact reflecting connection-matrix prescription

The powers at r=infinity are 2+/-sqrt(1+C_j). For q=z^3 f(T/z), they
correspond to the original radial indicial powers

```text
A: 0,2;   V: -1,3;   scalar: 1-sqrt(5),1+sqrt(5).      (CA7)
```

The three slow coefficients are defined after subtracting their forced
descendants, as in T4; integer resonances may generate descendants with
logs. Let L_- extract these three coefficients from a solution f at
infinity. It is the actual slow-mode trace, not a componentwise leading
power guessed before the couplings have been combined. Define

```text
M_ij=(L_- g_j)_i,
c=-M^-1 L_- f_av,
f_ref=f_av+sum_j c_j g_j on r>1.                       (CA8)
```

The matrix is invertible in the inherited causal form realization.
Here is a proof that avoids a positive component energy estimate.
If a combination g had L_- g=0, put Y=z^3 theta(T-z)g(T/z). This is a
zero-data homogeneous solution by section 3. It has support z<=T, grows
at most polynomially/logarithmically, and its Laplace transform has
exponential upper-radial decay. At the lower end, absence of all three
slow coefficients gives precisely the fast radial H1 form branches.
For example the fast scalar has time power 3-Delta=2-sqrt(5)>-1,
so its Laplace coefficient is finite. The front powers are locally
integrable, including their first derivative; time integration makes
the transform an ordinary interior elliptic solution.

Consequently each positive real p transform lies in the SAME complete
radial form domain. T12--T14 of the frozen reflecting-domain review turn
its homogeneous equation into the Euclidean Fourier fiber at real
p_y=-p,k_x=0, with the fixed Wick similarity. The Euclidean form gap
forces that transform to vanish. Laplace injectivity gives g=0. Since
the three front solutions are independent, M is injective and hence
invertible. This uses an indefinite tensor equation and an auxiliary
Euclidean uniqueness argument; it asserts no positive Lorentzian metric
energy or physical TT reduction.

More explicitly the zero-data combination has

```text
Y_hat(p,z)=z^4 integral_1^infinity exp(-p z r) g(r) dr.   (CA9)
```

For its three fast infinity powers m=1,0,2-sqrt(5), the leading Laplace
terms have powers z^(3-m)=z^2,z^3,z^Delta. Their logarithmic descendants
remain in the same fast form domain. The finite-r part is O(z^4), so
it cannot introduce a hidden slow trace or an initial boundary delta.
At large z, the smallest front power 1/2 gives at most a polynomial
times exp(-p z). Derivatives of CA9 are interpreted distributionally
before integrating at the front; no integration by parts through a
nonintegrable ordinary second derivative is assumed. Thus the uniqueness
step checks the origin and front as well as the upper end. Fixed positive
time asymptotics alone would not have sufficed for this check.

CA8 is thus an exact branch-selection condition for this reduced model.
It needs no fitted reflection coefficient. Evaluating its three connection
coefficients explicitly is not required to state or prove uniqueness of
the selection, and was not performed here. Equivalently one checks CA3
for radially cut off initial data. The model is an x-independent local
coefficient problem; cutoff/finite-propagation localization, not a new
normalizable zero-momentum oscillator, relates it to an interior patch.

## 5. Parent sign-proof audit and scope

Parent [corner argument](holographic_bulk_corner_evolution_argument_20261026.md),
CE1--CE8, SHA256

```text
fc12face580117f050fd88f3b8232486358a9be7a604b1aa97bf9aed86afe77d
```

The recurrence sign argument is valid after its displayed initial
coefficients. At r=1 the three analytic solutions have invertible
positive-integer Taylor steps; the other three exponents are the stated
half integers. Resonances can add higher logarithms, but if lower branches
are absent the first surviving branch retains its pure leading eigenvector.
The parity relation fixes the coefficient at -1 from that at +1. Thus
the two contributions double, rather than cancel, on each allowed even
or odd Taylor subsequence. The first-remaining 5/2 and 9/2 sign exclusions
are valid. The maximum infinity growth is 2+sqrt(5)<5, not 4; this still
forces an entire solution to be a polynomial of degree at most four.
The nonzero v_5 therefore excludes the all-analytic case.

With Gamma(-1/2)<0 the negative even coefficients give c_*>0 for u0=1.
The parent already supplies primary references for its transfer formula;
this review uses their stated formula and the explicit ODE/parity checks,
not a numerical coefficient estimate. No correction to this parent version
is required. No certified value of c_* is claimed here.

One further MODEL consequence follows directly from CA7--CA8. Regular
singular infinity has only finitely many logarithmic powers; after the
slow traces are removed its largest remaining power is r^1. Hence for
some finite integer m,
|f_ref(r)|<=C(1+r)[1+log(2+r)]^m for r>=1. The field is bounded at the
front as well. On a compact x patch and finite positive time slab,
z^3 f_ref(T/z) is bounded and belongs near z=0 to Lq(dV_g) for every
q>1: its worst radial integrand is z^(2q-3) times finite logarithms.
The joint limit T,z->0 is harmless since z<=T behind the front and
z^3(1+T/z)log^m(2+T/z) is bounded there. In particular this selected
frozen-coefficient model is in the local value L6 class. This concerns
field values only; the nonzero pre-front derivative still fails the
positive first-derivative energy test. It is not an actual-cap tail theorem.

The exact selected model continuation does not prove that the full actual
cap has this front coefficient or belongs to TD8. That requires a bound
on tangential corrections and the peeled remainder, with the original
source coefficients and their Cauchy jets. Nor is a model field bound an
estimate for derivative contacts or the physical EH/GHY/RT observable.
All original source labels, charge data and the earlier contact Z remain.

## Exact checks and operational receipt

AGENTS.md and both checkpoint files were read. Pre-work guard at 11:29:44
UTC reported 60%. A dedicated 45-second monitor was started and confirmed
live (session 30512); its output was inspected before further batches.
The 11:39:01 guard reported 59%; the 11:41:58 and 11:43:18 guards reported
58%, above the 35% stop. Monitor readings remained valid and above threshold.
The dedicated guard/inspection calls were more than two minutes apart
during some derivation batches; the monitor continued reading every
45 seconds, but that does not make the separate inspection cadence fully
compliant. No stale earlier-session quota was used as permission.

A small exact symbolic check verified the front eigenvector, determinant
det(5I+B)=45, the indicial polynomial, both vanishing leading Ward slots,
the Cauchy connection row, and the infinity growth polynomial. No numerical
ODE or recurrence fitting was performed. Parent checks were not rerun.
No agents, new script, other-file edit or changed physical source.
Final guard at 11:44:57 UTC and the monitor's last 11:45:06 reading both
reported 58%. The dedicated monitor was then stopped successfully at the
checkpoint (session exited after interrupt); no reviewer process remains.
Nine equation labels are unique, fences balanced, local links valid, and
the accepted parent hash is unchanged.
