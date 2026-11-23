# Original initial-strip radial domain: actual expansion and corner scope

2026-10-26. Completed bounded independent review; only this new file is edited.

**Core result.** The original full Euclidean inverse has a justified
initial-strip expansion through its z^3 and z^(1+sqrt(5)) terms, with
a remainder in weighted conormal spaces of order z^(4-epsilon).
A direct Euler-integral bootstrap establishes the coefficients from the
old weighted inverse bounds. Formal Frobenius substitution alone is not
the proof. The full Euclidean Ward identity then removes the mixed
z^3 log(z) term. Peeling these actual coefficients gives an initial
remainder with the extra radial weight z^-2 in the positive energy norm.
This is an initial-domain result, not a homogeneous evolution theorem.

## 1. Source and starting space

All formulas refer to K_E=sqrt(2)S(L,L)-P, M_E=D_H,E K_E/2, with the
original collar, heat, cap and same-center assembly. P is zero in the
observation strip but is retained in the full inverse.

Fix nested strips |y|<d_0<d_1<d/2 and z<z_*<min(d/4,R_c/2).
The x variable remains on the entire real line. The exact image
representation in
[B1--B2](holographic_bulk_integrated_charge_bounds_20261025.md)
has a strictly positive observation/source y separation there.
Taylor expansion of the odd image difference, with finite differentiated
kernel bounds, therefore gives in every fixed tangential Sobolev norm

```text
L=z^(3/2)(l-z^2 Delta_X l/6+O(z^4)).                     (RD1)
```

The remainder also has the corresponding finite z partial_z bounds.
The source has Gaussian center tails and finite moments; the separated
kernel transfers polynomial decay to l and its finite derivatives.
Thus these estimates hold in L2_x on the bounded observation-y strip,
not merely pointwise on a compact x set.

Write J=2kappa z^2(K_E-g tr K_E), the frame right-hand side of P_E M_E.
The minimal scalar stress, not an improved stress, gives

```text
J_A=O(z^5),       J_V=O(z^4),
J_T=j_T z^3+O(z^5),  J_U=j_U z^3+O(z^5),
j_T=-3kappa A,    j_U=3kappa A,    A=sqrt(2) int dJ(c) l_c^2.
                                                               (RD2)
```

The center integral in A is the original one. Its notation does not
denote an independently adjustable source. Trace cancellation at order
z^3 is essential. Every fixed finite tangential derivative obeys the
same powers. P contributes no local series term in this strip, but
affects all homogeneous coefficients of M_E.

Here is the additional finite-order regularity needed for the bootstrap.
Any fixed number of ordinary x AND y derivatives can be applied to the
original source bounds D2--D6: the cap_filter is C-infinity on real y,
with flat joins, and Gaussian times cap has all Schwartz seminorms.
For each finite derivative order the old Poisson/product proof uses
finitely many of those seminorms and the same w''. No infinite radial
smoothness at the collar join is being assumed. The complete inverse
commutes with these translations. Hence, with q=z^2 M_E,

```text
partial_X^beta q belongs to z^(2-epsilon) H_b^4
                     for every finite beta and every 0<epsilon<1,
dmu_b=dz/z dX,       D_z=z partial_z.                    (RD3)
```

Here H_b uses D_z for radial derivatives; tangential ordinary derivatives
are displayed separately. RD3 follows directly by taking alpha=1-epsilon
in D9: z^(-3-2alpha) dz equals z^(-2(2-epsilon)) dz/z.
Multiplication by a strip cutoff is harmless. This statement is not
ordinary unweighted radial H4, and it does not assert Gaussian y damping.

## 2. Elementary Euler inverse with controlled remainder

Let E_c=-D_z^2+2D_z+c=-(D_z-s_+)(D_z-s_-), with s_+>s_-.
For Hilbert-space-valued f the integral formula is

```text
u(z)=a z^s_+ +(1/(s_+-s_-)) [
 z^s_- int_0^z t^(-s_-) f(t) dt/t
 +z^s_+ int_z^z_* t^(-s_+) f(t) dt/t ].                 (RD4)
```

It solves E_c u=f. The coefficient of the slow branch is zero when
u belongs to z^beta L2_b with beta>s_-. The integration constant a is
fixed by u, including its finite-z_* data; it is not a new boundary
condition.

The two integrals are weighted Hardy operators. Away from either root,
their bounds follow by setting r=-log(z): they are convolution with
one-sided exponential kernels. For example the norm of the relevant
kernel is 1/|gamma-s_pm| on weight z^gamma. If a fast root is crossed,
extract its residue into a; if a forcing power equals that root,
integrate the constant kernel to obtain log(z). The same bounds hold
after D_z and finite tangential derivatives. Consequently a forcing in
z^gamma H_b^k produces a remainder in that same space after the crossed
homogeneous and forcing powers are peeled. This gives coefficient
continuity and a norm bound, not just a formal series.

For the full tensor, c=0,3,4 and s_+=2,3,Delta=1+sqrt(5).
The tangential couplings in T3 have a factor z, and boundary Laplacians
have z^2. Use nested y cutoffs to apply RD4; their commutators carry those
same gains, and disappear on the smaller strip. There is a finite loss
of ordinary tangential derivative order at each step, available in RD3.
Only finitely many steps are used below.

## 3. Three finite bootstrap steps

Start at weight 2-epsilon, choosing 0<epsilon<min(1/2,4-Delta).
First move the coupled forcing to the right. It has weight 3-epsilon,
besides the explicit source terms. RD4 gives

```text
A_ij=z^2 a_ij+r_A,       r_A,V,T_b,U in z^(3-epsilon) H_b^k.
                                                               (RD5)
```

All statements hold with any prescribed finite tangential Sobolev order
and radial conormal order needed here, after taking enough finite input
orders in RD3 and the local equation. The ODE itself supplies further
radial derivatives locally; the collar's finite smoothness away from
this strip does not enter that step.

In the A equation, J_A starts at z^5 and V now has weight 3-epsilon,
so r_A improves to weight 4-epsilon. In the V equation the only order-z^3
forcing is 2 z^3 div(a). Since

```text
E_3(z^3 log(z) b)=-4 z^3 b,
```

RD4 produces its resonant term and its fast coefficient c_i.
The scalar equations have the explicit j_T z^3 and j_U z^3 terms;
E_4(z^3)=z^3. The roots Delta are then crossed before 4-epsilon.
The result is

```text
A_ij=z^2 a_ij+r_A,
V_i=z^3[c_i-(1/2)partial^j a_ji log z]+r_V,
T_b=j_T z^3+t z^Delta+r_T,
U=j_U z^3+u z^Delta+r_U,
r_A,r_V,r_T,r_U in z^(4-epsilon) H_b^k H_X^m.            (RD6)
```

The norm statement is on the smaller strip and whole x line, for every
fixed finite k,m. Coefficients belong to the corresponding local-y,
global-x tangential Sobolev spaces. They are continuous functions of
the actual solution and source norms used in these steps. One-dimensional
Sobolev embedding in log(z), followed by tangential embedding, also
gives differentiated pointwise bounds when enough finite orders are
chosen. The weighted remainder statement is the primary conclusion.

## 4. Ward identity after, not before, extraction

The complete conserved-source inverse has F_E M_E=0 in the weak domain.
RD6 now justifies extracting its leading coefficients. The exact formulas

```text
F_i=partial^j A_ji+partial_z V_i-3V_i/z-(1/2)partial_i U,
F_z=partial^i V_i+(1/2)partial_z(U-T_b)+(T_b-2U)/z
```

give F_i=z^2 div(a)_i/2+o(z^2). Thus div(a)=0 in the strip and the
mixed logarithm really vanishes. Tangential tracelessness and divergence
freeness in two Euclidean dimensions imply Delta_X a=0.

At the fast scalar power, F_z gives

```text
(Delta/2-2)u+(1-Delta/2)t=0,
gamma=t+u,     u=Delta^2 gamma/4,     t=-Delta gamma/2.    (RD7)
```

This is the leading Hess(tau_fast)/4 relation. The forced z^3 terms
instead have j_T+j_U=0 and are not removed by this equation. These
relations use the full inverse including its nonlocal preparation tail.

## 5. A stronger actual INITIAL radial remainder norm

On the initial surface peel precisely the displayed terms in RD6,
now without its vanished logarithm, using a smooth radial cutoff equal
to one near z=0. Peel their actual first y derivatives as well, before
the fixed Wick map. The coefficients are fixed by M_E; this is a
decomposition of the same data, not deletion or replacement of a source.
Let r_0,r_1 be the remainder value and ordinary Lorentzian time derivative.
They obey, with whole-line x integration,

```text
int_(z<z_*) dx dz [
 z^-5 (|partial_z r_0|^2+|partial_x r_0|^2+|r_1|^2)
                                  +z^-7 |r_0|^2 ] < infinity.  (RD8)
```

Indeed RD6 controls int z^(-9+2epsilon)|D_z^j partial_X^beta r|^2 dz dX.
For epsilon<1 this dominates the radial/zeroth weights z^-7 in RD8,
and the time/x weights are weaker still. The trace y=0 is bounded by
one further finite ordinary y derivative in the strip. Cutoff errors
away from zero are controlled by the old initial Y2 norm. At radial
infinity the extra factor z^-4 only improves the old energy weight.
The peeled coefficient functions and their needed derivatives are L2_x.

RD8 is the extra radial exponent beta=2 identified as necessary for
the outgoing packet test, now for the remainder rather than the whole
metric. It is NOT a sufficient full-tensor propagation theorem.
The explicit peeled field must be added back; its homogeneous evolution
or the equivalent induced forcing still has to be controlled. Nor is
the weighted remainder alone asserted conserved or a separate physical
preparation.


## 6. Parent recurrence audit beyond the core

Accepted parent IR1--IR8 as scoped below, SHA256

```text
1d5ae61dfbca2b51b94fe71efb74cdb422c87ebc983335c94cb3220c392a9274
```

RD1--RD7 supply the domain justification missing from its conditional
IR4--IR6 through the powers displayed in RD6. One further application
of the SAME Euler estimate proves the displayed order-four coefficients.
After div(a)=0, for any 0<eta<Delta-3,

```text
A_ij=z^2 a_ij+(z^4/4)K_ij(c)+r_A^+,
V_i=z^3 c_i+(3kappa/2)partial_i A z^4+r_V^+,
T_b=-3kappa A z^3+t z^Delta+z^4 partial^i c_i+r_T^+,
U=3kappa A z^3+u z^Delta-z^4 partial^i c_i+r_U^+,
r^+ in z^(4+eta) H_b^k H_X^m.                           (RD9)
```

For V, the order-four right-hand side is
J_V,4+partial_i j_T-2partial_i j_U
=-(15kappa/2)partial_i A. The indicial value E_3(z^4)/z^4=-5
gives the stated coefficient. For A the order-four forcing is -2K(c),
with indicial value -8; Delta_X a=0 removes its Laplacian term.
For T_b,U the forcing is respectively -4 div(c),+4 div(c), with
indicial value -4. The next possible mixed fractional power is
Delta+1, explaining the restriction on eta. Thus RD9 is more than a
formal check; its remainder follows by the already established Hardy
bounds after subtracting these particular powers.

For the trace, the exact scalar equation has forcing
-4kappa B z^5+O(z^7). E_4(z^5)=-11z^5, so

```text
tau=z^Delta gamma+(4kappa/11)B z^5+r_tau,
r_tau in z^(5+eta) H_b^k H_X^m,  0<eta<Delta-3.          (RD10)
```

The omitted fast descendant is at Delta+2. This accepts IR7 with a
specified remainder. Neither the trace coefficient gamma nor the
boundary metric coefficient a is determined by the local source alone.

IR8 is accepted only as its stated leading scaling model. Substitution
q=z^3 f(T/z) gives exactly the displayed ODE after suppressing the
higher tangential terms; its nonzero indicial candidates at rho=1 are
1/2,5/2,9/2. This does not prove a nonzero square-root coefficient for
the actual solution or continuation across that characteristic surface.
If such a coefficient is nonzero, field continuity and local Lq can
coexist with failure of first-derivative L2, so a strong positive energy
criterion could be unnecessarily restrictive for TD8. That is a
conditional consequence, not a claimed actual cap singularity.

## 7. Continuity requires matching radial data, not only X2 convergence

The Euler estimates bound the extracted coefficients and remainders by
the starting weighted solution norm AND the stronger, coefficient-resolved
source bounds used in RD2 and its finite derivatives. They do not prove
continuity of coefficient extraction in arbitrary global X2 or
Gaussian-X2 alone. Generic compact source approximants vanish in a
shrinking radial collar: their local forced source coefficient at z^3
can be zero even when the actual coefficient is nonzero. This does not
mean that their nonlocal homogeneous metric coefficient a vanishes.
The conserved analytic approximants of PT12 likewise have not been shown
to converge in the radial coefficient/remainder topology.

Consequently RD8 establishes actual peeled-data membership. One cannot
silently combine it with an arbitrary old approximation to claim
peeled-energy convergence. In particular a norm of r after peeling the
actual coefficients is not the norm obtained by assigning arbitrary
independent boundary data to each approximant.

There is an actual-source-preserving approximation available for this
specific membership problem. Keep the entire original radial, heat and
cap profiles and approximate only the compact finite measure over centers
by finite partition sums of the SAME completed K_E,c. On the compact
center set, c maps continuously into each fixed finite collection of the
source norms, coefficients and remainder norms used above. This follows
by differentiating the Gaussian with respect to its center: it yields
only additional polynomial factors, with uniform finite moments in the
same kernel estimates. A finite-variation measure integrates that
Banach-valued continuous map; partition sums converge in these norms.
For reflected J use paired partitions to preserve its reflection.
Each same-center completed tensor remains conserved and retains P once.

The inverse bounds and the explicit Euler estimates then give convergence
of the extracted coefficients and of the peeled initial remainders in
RD8 for this approximation. These are theoretical center quadratures,
not compact spacetime sources, a different physical source, or a new
numerical run. Identification of the corresponding full initial data
with the old cap extension follows also from their ordinary X2
convergence. No homogeneous evolution estimate is inferred.

## 8. Bounded decision

The actual initial strip now has the full coefficients RD9 and trace
RD10, with differentiated weighted remainders; its Ward relations are
legitimate coefficient extractions. The peeled initial remainder has
the stronger radial energy weight RD8, and source-preserving center
approximations can converge in that topology. This advances the initial
domain beyond geometric Y2 alone.

The homogeneous cap still must evolve the peeled source-induced z^3
term and its other fixed jets, or equivalently retain their induced
forcing. The corner model is not their solved propagation problem.
No full Lorentzian energy theorem, actual front coefficient, completed
physical fold or new physics is claimed.

Operational receipt: no agents, numerical source campaign, new scripts,
or frozen-file edits. Final live guard at 11:24:28 UTC reported 62%
weekly remaining, above the 35% stop threshold. Some long composition
intervals exceeded two minutes between this sidecar's own guard calls;
they are not represented as compliance with that cadence. The parent
also reported its dedicated 45-second monitor. Future work still needs
a fresh live check. The parent input hash below/above refers to the
unchanged IR1--IR8 candidate, not a later revision.


