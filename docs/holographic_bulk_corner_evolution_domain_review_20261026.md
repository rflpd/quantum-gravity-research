# Corner evolution: weak remainder control and the precise tail requirement

2026-10-26. Completed bounded independent review. Only this file is edited.

**Core result.** The actual peeled remainder has a controlled weak
positive-time continuation, with a quantitative radial-exhaustion error.
This does not establish Lq membership or TD8. The exact additional
operator norm for that upgrade is specified below. An absolute
pointwise-kernel proof of it fails already at the scalar direct front,
so the full spacetime smearing must precede the norm.

## 1. Same data, same coupled evolution

Use the actual radial coefficients and RD8 from
[the initial-radial review](holographic_bulk_initial_radial_domain_review_20261026.md).
Write r_0 for the peeled initial Poincare-frame value and r_1 for its
ordinary time derivative. Its proved norm is

```text
N_2(r)^2=int dx dz [
 z^-5 (|r_1|^2+|partial_x r_0|^2+|partial_z r_0|^2)
                                      +z^-7 |r_0|^2 ].  (CE1)
```

The original complete tensor equations, including B_T partial_T/z and
B_x partial_x/z, remain in force. The tracefree and trace decomposition
is the inherited one; no TT or positive physical-mode replacement occurs.

For the physical normal jet p_1, fixed frame conversion gives
p_1=z r_1+Gamma_n r_0, with a constant frame connection matrix Gamma_n.
Consequently

```text
int dx dz z^-7 (|r_0|^2+|p_1|^2) <= C N_2(r)^2.          (CE2)
```

This is why ordinary-time and normal-time weights must not be interchanged
without the lapse and connection. The bilinear still uses the Lorentz
contraction and S=I-g tr/2; the positive norm serves only continuity.

## 2. A proved weak continuation estimate

For a compact smooth real spacetime tensor test T, use the SAME causal
kernel and ordered normalization as AF3:

```text
j(T)=(j_0,j_1)=Cauchy[-C_H T/2],
B_2(T)^2=int dx dz z^3 (|j_0(T)|^2+|j_1(T)|^2).          (CE3)
```

The second slot is the normal covariant derivative. In ordinary frame
time derivatives this norm is bounded by a constant times
int [z^3|j_0|^2+z^5|partial_T j_0|^2]. The normal connection is retained
in the equivalence.

The whole-slice Green identity and Cauchy--Schwarz give exactly

```text
|Omega_min(r,j(T))| <= C |kappa|^-1 N_2(r) B_2(T).        (CE4)
```

Indeed dSigma=z^-2 dx dz; pairing the z^-7 weight in CE2 leaves the
dual weight z^3 in CE3. This is a finite explicit weighted cut norm,
not an unspecified interface functional. Kernel normalization and
trace reversal are unchanged from
[AF3](holographic_bulk_assembled_fold_domain_20261026.md).

For compact smooth T, B_2(T) is finite by the existing compact reflecting
kernel domain T3--T14. Its initial support is bounded above in z and x by
causality over the finite observation time interval. At z=0, its actual
fast components are O(z^2) with the retained finite logarithms and
faster scalar/mixed branches. The covariant normal jet has the same
or better integrable order in CE3. Smooth compact source integration
is done BEFORE these cut traces; this assertion is not about an
unsmeared point kernel on a characteristic cone.

The old compact-kernel construction is continuous from smooth tests
with fixed compact support to these Cauchy seminorms. Thus CE4 defines
a continuous spacetime distribution from the actual remainder data.
It agrees with the old actual cap extension after adding back its
peeled data, by the same compact-test Green identity. This is a weak
positive-time bound, not a new positive tensor evolution theorem.

## 3. Quantitative boundary cutoff control

Choose 0<delta<1/2 as the epsilon in the previous radial bootstrap.
The actual remainder obeys
r in z^(4-delta) H_b^k H_X^m in the initial strip, with the finite
ordinary y derivatives needed for its initial trace. Let chi_epsilon(z)
vanish for z<epsilon and equal one for z>2epsilon. The cutoff error
satisfies

```text
N_2((1-chi_epsilon)r) <= C epsilon^(1-delta) R_delta(r).
                                                               (CE5)
```

Here R_delta is the already proved finite collection of
z^(4-delta)-conormal remainder norms and one further y derivative.
To check the exponent, the strongest CE1 term is z^-7|D_z r_0|^2
or z^-7|r_0|^2. Relative to the proved weight z^(-9+2delta), the
ratio is z^(2-2delta). The cutoff derivative costs epsilon^-1 on
z comparable to epsilon and has the same bound. Tangential/time
terms have weaker weights. Taking square roots gives CE5.

Combining CE4--CE5 yields

```text
|Omega_min((1-chi_epsilon)r,j(T))|
 <= C |kappa|^-1 epsilon^(1-delta) R_delta(r) B_2(T).     (CE6)
```

Ordinary upper and x cutoffs converge in CE1 by its integrability;
their derivative errors can be bounded by the same norm. Hence the
peeled remainder has an explicit compact-data exhaustion in the weak
positive-time topology CE4. This statement uses the ACTUAL remainder
and coefficients; it does not assert that arbitrary global X2 source
approximants converge in CE1.

## 4. Why this is not yet TD8 or Lq

A sufficient additional estimate for Lq on a specified wedge region,
q>2, would be

```text
B_2(T) <= C ||T_P||_(L^(q') (dV_g)),     1/q+1/q'=1,     (CE7)
```

for its compactly supported test tensors, with the same frame contraction.
Then CE4 and Lp duality would give the remainder an Lq representative.
CE7 has not been proved by the radial expansion or by the compact
distributional kernel statement.

For the weaker actual finite-fold tail norm, retain exactly

```text
W=e^-t tanh(v)^3 cosh(u)^(-3) ||Lambda||^2
```

from FD20. A sufficient bound directly adapted to that application is

```text
sup {B_2(T): T smooth compact in the tail,
                         |T_P(Y)|<=W(Y)} < infinity.    (CE8)
```

This bound would give a weighted finite-measure continuation and uniform
tail pairing for the remainder; if it has a function representative,
it is the TD8 weighted L1 bound. No such uniform assertion follows merely
from finiteness of B_2 for each fixed smooth T. A fixed actual smooth
assembled tail source can alternatively be handled by convergence of
its j(T) in the CE3 norm, without claiming CE8 for every test.

There is a concrete obstruction to one tempting proof of CE7/CE8.
Already the scalar direct kernel in an interior locally flat patch has
the leading form theta(T^2-r^2)/(2pi sqrt(T^2-r^2)). Its squared
Cauchy-position integral diverges logarithmically at r=T, and its normal
derivative is still more singular. Smooth nonzero weights in that
patch do not cure this. The complete tensor has the corresponding
nonzero canonical principal kernel. Thus a Minkowski estimate obtained
by first taking the CE3 L2 norm of each point-source kernel is infinite.
Ambient-frame conversion does not remove this local principal
singularity. Oscillatory/causal cancellation and spacetime source
smearing must be retained before taking CE3. This rejects that estimate,
not the existence of the actual paired limit.


## 5. Peeled forcing: a real obstruction and a pre-front improvement

CE4 controls the homogeneous evolution of the remainder data. Reassembling
the actual cap also requires the peeled field. For ANY chosen spacetime
extension q_p of its fixed initial jets, the exact equation is

```text
q=q_p+v,   L v=-L q_p,   Cauchy(v)=(r_0,r_1),            (CE9)
```

with the same full coupled L. Dropping the induced forcing changes the
solution. The natural velocity-forcing norm for the CE1 route is
int dT ||z^(-5/2)F(T)||_L2(dx dz). A frozen order-three peel
q_p=z^3 u_0(x)e_Utf has leading L q_p=z(C-3I)u_0 e_Utf.
Here e_Utf=(0,0,0,0,-1,1), so (C-3I)e_Utf=e_Utf is nonzero.
The squared forcing integrand is proportional to z^-3 and is not
integrable at zero. Thus finite CE1 remainder data do NOT make this
naive peeled-forcing route admissible. This is an explicit additional
requirement, not a generic appeal to boundary compatibility.

The parent's corner model removes precisely that leading residual.
On the OPEN pre-front region 0<T<z<z_*, let
q_p=z^3 u_0(x) f(T/z), with the model embedded in all six slots.
Its remaining exact divided-equation residual is

```text
L q_p=z^2 u_0'(x) B_x f(T/z)-z^3 u_0''(x) f(T/z).       (CE10)
```

No time or radial model term was discarded in this identity. The model
is bounded up to the front from below. The actual u_0=3kappa A has
the required finite x-derivative norms by the original source bounds.
Consequently, for 0<T<z_*,

```text
||z^(-5/2)L q_p(T)||_(L2(dx dz; T<z<z_*))
 <= C [||u_0'||_2 sqrt(log(z_*/T))+z_*||u_0''||_2].       (CE11)
```

This is integrable in T down to zero. It is a genuine improvement over
the frozen peel's nonintegrable radial forcing. It does not prove the
error evolution estimate: the bound covers only the pre-front region,
and extending it by a sharp characteristic cutoff would generate
additional interface distributions. The reflecting continuation beyond
T=z, the other peeled jets, and the needed full retarded mapping estimate
remain. CE11 alone does not transfer the model front to the actual cap.

## 6. Parent corner proof: accepted within the model

Read the entire parent candidate
[holographic_bulk_corner_evolution_argument_20261026.md](holographic_bulk_corner_evolution_argument_20261026.md),
SHA256

```text
fc12face580117f050fd88f3b8232486358a9be7a604b1aa97bf9aed86afe77d
```

The recurrence and its sign induction are consistent with the displayed
initial coefficients. The zero indicial eigenspace is semisimple: in
first-order Fuchsian form the other block has eigenvalues 1/2,5/2,9/2,
none zero. No positive integer Taylor step meets them, so the three
zero-root solutions are analytic. Resonance between the half-integer
branches can add higher logarithms but does not change the first present
branch's leading eigenvector.

The sign exclusion is valid: a first 5/2 branch would impose opposite
signs on the even a,u coefficient tails; a first 9/2 branch would impose
the same sign on a,u,v. Parity doubles the allowed subsequences of the
two fronts, rather than cancelling them. If all singular branches
vanished, regular-singular infinity gives growth slower than degree five,
up to logarithms, so an entire solution would have degree at most four,
contradicting v_5. The remaining 1/2 coefficient is therefore nonzero
and positive in the parent's normalization.

For the analytic transfer step I consulted the primary
[Flajolet--Odlyzko paper](https://algo.inria.fr/flajolet/Publications/FlOd90b.pdf),
which explicitly permits finitely many dominant singularities using
composite contours, and the
[DLMF gamma-ratio asymptotic](https://dlmf.nist.gov/5.11.E12).
The rational ODE supplies the required slit continuation and finite
Frobenius expansions; this is not an inference from fitted samples.
No certified value for the illustrative 2.702 coefficient is endorsed.

Accept bounded model field and non-L2 first derivative at its front.
Do not promote this to a singularity theorem for the actual cap.
The actual-remainder error has not been controlled in a norm that
preserves the leading front coefficient, and the continuation beyond
the front has not been supplied by this domain review.

## 7. Compact-kernel justification and final scope

CE3 finiteness uses the ACTUAL compact-kernel bounds, not formal T5 alone.
In [the reflecting tensor review, section 4, lines 229--280](holographic_bulk_reflecting_tensor_domain_review_20261025.md),
the corrected full tensor's large-circle expansions, contour-moment
cancellations and Taylor subtraction of smooth tests give the boundary
powers as distributions through reflection. They control any fixed
tangential derivative for smooth compact forcing. With test support
fixed, the relevant finitely many seminorms also control the coefficients
and remainders. Section 5 supplies the causal upper/lateral bound.
These facts imply the smooth-test continuity and z^3 integrability
used in CE3. They do not imply the Lq'-test bound CE7.

The concrete advances are CE5--CE6, quantitative weak remainder
exhaustion, and CE11, an integrable pre-front residual after corner
resummation. CE7/CE8 identify the still missing weaker positive-time
estimate, retaining full source smearing and tensor contacts.
The point-kernel diagnostic rejects only an absolute-value proof
of that estimate. No actual TD8 norm, physical folded response or
full-cap singularity has been proved.

Operational receipt: AGENTS and the current checkpoints were read. The
live guard was run before work and subsequent batches. A dedicated
45-second quota monitor (tool session 16928) was confirmed live and its
output inspected during the derivation; it last reported 58% remaining
at 11:45:06 UTC. It was stopped and its exit confirmed at 11:45:14 UTC.
No agents, new scripts, numerical/source campaigns, or frozen edits.
The parent candidate hash was rechecked unchanged at the final receipt.
All eleven displayed labels are unique, code fences balance, and local
document links resolve. These checks do not assert the open CE7/CE8
domain estimates or transfer the model singularity to the actual cap.


