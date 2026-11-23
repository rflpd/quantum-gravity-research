# Fractional multiplier: operator cores, endpoint audit and sharp boundary test

2026-10-26. Bounded independent action review. Only this new file is edited.
The original scalar cascade, source, initial contacts and Friedrichs
realizations remain fixed. No numerical source campaign or new agent.

**The proposed interpolation proves the previously open SC8 multiplier
in its strict range, provided the closed raising-operator identity and
analytic-family domain construction are implemented as below.** The
upper threshold is necessary for this unrestricted operator statement:
an explicit fast-branch test fails at the endpoint. This result does
not itself prove the inhomogeneous tensor cascade or actual-cap TD8.

## 1. The operator and the primary inequality actually used

On L2(R_x times R_+,dx dz), let

```text
k_nu=-partial_z^2+(nu^2-1/4)/z^2,
K_nu=-partial_x^2+k_nu, B_nu=1+K_nu,
H_nu^s=D(B_nu^(s/2)), nu=sqrt(5), mu=2,
0<sigma<nu-2, t=3+sigma.                              (FM1)
```

All are the original Friedrichs realizations; B avoids any infrared
inverse of K. The desired operator is B_mu^(sigma/2) z^-3 B_nu^(-t/2).

The retrieved primary is Gorbachev--Ivanov--Tikhonov,
[arXiv:1505.02958](https://arxiv.org/html/1505.02958), Theorem 2.1,
page 3 of the archived PDF. Its weighted Hankel inequality has range
0<=s<nu+1 and constant
2^-s Gamma((nu+1-s)/2)/Gamma((nu+1+s)/2).
I read the local text of that theorem and checked the PDF SHA256:

```text
6b3c8b18aa53bf324c5414767626cdf37f91afdf8aa7154901a39a0822df8b34
```

The local primary is
[1505.02958.pdf](../data/derived/holographic-fractional-multiplier-20261026/1505.02958.pdf).
This is a scalar weighted L2 input, not a published theorem about the
cross-index graph map proved here. The actual source/operator reductions
below are our local derivation.

The paper's measure b_nu z^(2nu+1)dz is converted to flat dz by
u=sqrt(b_nu)z^(nu+1/2)f. Its self-inverse transform becomes the unitary
Hankel transform with kernel sqrt(z rho) J_nu(z rho). Applying its
weighted inequality to the inverse transform gives exactly

```text
||z^-s u||_2 <= C(nu,s)||k_nu^(s/2)u||_2
             <= C(nu,s)||B_nu^(s/2)u||_2,
                         0<=s<nu+1.                  (FM2)
```

The second inequality follows in the joint Fourier/Hankel representation
from rho^(2s)<=(1+k^2+rho^2)^s, so it is uniform in tangential frequency.
No integer-dimensional radial Fourier embedding or changed boundary
normalization is needed.

## 2. Closed raising operator: the needed domain justification

Set A_nu=partial_z-(nu+1/2)/z, initially on compact interior functions.
The flat formal adjoint is -partial_z-(nu+1/2)/z. The differential
factorizations are A_nu^*A_nu=k_nu and A_nu A_nu^*=k_(nu+1).
The exact kernel recurrence is

```text
A_nu[sqrt(z rho) J_nu(z rho)]
                  =-rho sqrt(z rho) J_(nu+1)(z rho).   (FM3)
```

Use the common spectral cores given by inverse joint Fourier/Hankel
transforms of smooth compactly supported spectral functions, with rho
away from zero. They are dense in every graph norm at fixed index.
On this core integration by parts has zero endpoint terms: the lower
powers are z^(nu+1/2) and z^(nu+3/2), and the spectral cutoff gives
rapid upper decay. Formula FM3 therefore gives
H_(nu+1) A_nu=-rho H_nu. Closing it identifies the Friedrichs/form
closure of A_nu, and supplies the functional-calculus intertwiner rather
than merely its formal differential version.
For clarity, a lower cutoff of a spectral-core function has raising-graph
error bounded by the L2 tail of u/z; its fast power makes that tail
vanish. Upper cutoffs vanish by rapid decay. Thus these spectral-core
functions belong to the same closed interior first-order realization,
not a separate boundary extension.

In particular, for t>1,

```text
||B_(nu+1)^((t-1)/2) A_nu u||_2^2
 =integral rho^2(1+k^2+rho^2)^(t-1)|u_hat_nu|^2 dk d rho
 <=||B_nu^(t/2)u||_2^2.                              (FM4)
```

The zero solutions of A_nu and A_nu^* are respectively z^(nu+1/2)
and z^(-nu-1/2); neither is globally L2. Thus there is no missing
normalizable zero-mode summand. The shift is nu to nu+1, not nu-1.
Physical compact-interior functions should not be asserted to be a
core for arbitrarily high graph powers without proof; the spectral
cores above avoid that unnecessary claim.

## 3. Endpoint audit, including the complex phase

For u=B_nu^(-t/2)f consider

```text
T_zeta f=B_mu^(zeta/2) z^(-t+zeta)u,
                         0<=Re(zeta)<=1.              (FM5)
```

At zeta=iy, B_mu^(iy/2) and multiplication by z^(iy) are L2 unitaries.
Their order need not be exchanged. FM2 with weight t gives
||T_iy f||_2<=C||f||_2 because t<nu+1.

At zeta=1+iy, use the EXACT B_mu form norm of
v=z^(1-t+iy)u: it consists of its L2 norm, both first derivatives,
and (mu^2-1/4)||v/z||_2^2. The radial derivative is

```text
partial_z v=z^(1-t+iy)A_nu u
       +(nu+3/2-t+iy)z^(-t+iy)u.                    (FM6)
```

The first term uses FM2 at index nu+1 with weight t-1, followed by
FM4. The second and the potential term use weight t at index nu.
The x derivative uses weight t-1 at index nu and
||B_nu^((t-1)/2)partial_x u||<=||B_nu^(t/2)u||.
The zeroth-order form term also uses weight t-1. Every threshold is
strict: t<nu+1 and t-1<nu+2. Consequently

```text
||T_(1+iy)f||_2 <= C(1+|y|)||f||_2.                  (FM7)
```

In particular z^(iy) is NOT treated as a form-domain isometry; its
iy/z derivative is explicitly controlled. The output imaginary power
is unitary after commuting with the SAME B_mu^(1/2), not with z.

The weighted endpoint functions genuinely belong to the output form
domain. Their derivatives and v/z are L2 by these estimates; physical
cutoffs approximate them in the form norm, with lower cutoff errors
bounded by the tail of |v/z|^2. This rules out an unnoticed boundary
extension when converting FM7 into a B_mu^(1/2) norm.

## 4. A safe analytic-family and closure construction

To avoid assuming the unbounded expression FM5 exists throughout the
strip, let E_N be a bounded spectral projection of B_mu, increasing to
the identity, and use E_N T_zeta. Pair on the spectral input core with
a fixed L2 test. The pairing is holomorphic in the open strip: z^zeta
uses the real logarithm on z>0, and the spectral cutoff makes the left
power bounded. Logarithmic derivatives at z=0 are integrable because
t<nu+1 has a strict margin. Density supplies the boundary limits.
The estimates FM7 and the zero-line bound are uniform in N.

Multiplying scalar pairings by exp(epsilon zeta^2), epsilon>0 fixed,
absorbs their polynomial imaginary growth. The three-lines bound at
zeta=sigma gives a finite constant independent of N. Letting N increase
and using spectral closedness/monotone convergence proves membership
in D(B_mu^(sigma/2)) as well as the norm bound. Thus

```text
||z^-3 u||_(H_2^sigma)
 <= C_sigma ||u||_(H_sqrt5^(3+sigma)),
                   0<sigma<sqrt(5)-2.                (FM8)
```

At the interpolation point -t+sigma=-3 exactly. Neither endpoint alone
proves FM8; the form endpoint and closed spectral limiting argument are
essential. The use of B rather than K makes the proof uniform at zero
tangential and radial spectral frequency.

## 5. A verified endpoint counterexample to the operator claim

This is an operator-domain test, not a replacement physical preparation.
Choose nonzero b in C_c^infinity(R), and a smooth radial cutoff chi equal
to one near zero and compactly supported at the upper end. Put

```text
u(x,z)=b(x)chi(z)z^(nu+1/2),
z^-3 u=b(x)chi(z)z^p,
p=nu-5/2, delta=p+1/2=nu-2.                           (FM9)
```

The input belongs to every positive B_nu graph domain. Its leading
radial power is annihilated exactly by k_nu. Each application of K_nu
therefore leaves only derivatives of b times that same fast power,
plus smooth terms supported in the cutoff transition. These terms lie
in the Friedrichs operator domain, so induction proves the claim for
all integer powers, and spectral interpolation supplies the others.
It would be incorrect to exclude this admissible fast coefficient by
using only physical compact-interior approximants in arbitrarily high
graph norms.

The output is L2 since p>-1/2, but it fails the target fractional domain
at sigma=delta. For 0<sigma<1 the positive forms of B_mu and the ordinary
Dirichlet B_D are equivalent by the one-dimensional Hardy inequality;
their fractional graph norms are therefore equivalent at this order.
It suffices to inspect the radial fractional Sobolev seminorm. Restrict
its double integral to 0<z<epsilon and 2z<w<3z. Since p is nonzero,

```text
integral_0^epsilon dz integral_(2z)^(3z) dw
        |z^p-w^p|^2/|z-w|^(1+2sigma)
 >= c_p integral_0^epsilon z^(2p-2sigma) dz.          (FM10)
```

This diverges logarithmically at sigma=p+1/2=nu-2 and more strongly
above it. The tangential product cannot remove the divergence: the
joint Dirichlet graph norm dominates the radial fractional norm times
||b||_2. Higher target graph orders embed into this failed endpoint
space as well. Thus the map in FM8 fails for every sigma>=sqrt(5)-2,
even on an input belonging to all source graph domains.

This proves that the strict upper threshold is necessary for the
unrestricted multiplier statement, not just an artifact of the Pitt
proof. It does not prove failure on the narrower actual prepared-source
range, and it changes no source coefficient or reflecting realization.
The open range FM8 is consistent with the exact boundary test.

## 6. Parent FM1--FM7 audit and compatible cascade scope

Read [the fractional multiplier argument](holographic_bulk_fractional_multiplier_argument_20261026.md),
all sections and equations FM1--FM7, SHA256

```text
22fec264494041f39ceb775bf58dc8c83c202bcb01a1f4ac4b055f1a6ce8c83e
```

Accept the proof in that version; no correction is needed. In particular
its alternative fully bounded regularization is sound. Its radial
cutoff derivative obeys |chi'|<=C/z and contributes only
C|z^-t u| at the form endpoint, already controlled by FM2. The constants
are uniform in both radial cutoffs and the output spectral cutoff.
Strong L2 convergence of the final cutoff multiplication follows from
Pitt at weight three. A weak limit of uniformly bounded target graph
norms identifies the same multiplied function by closedness of the
positive self-adjoint target power; no endpoint trace is discarded.

The companion dual estimate also checks independently:

```text
|<z^-3 u,v>|<=||z^(-2-sigma)u||_2 ||z^(-1+sigma)v||_2
 <=C||u||_(H_2^(2+sigma)) ||v||_(H_1^(1-sigma)).
Hence z^-3:H_2^(2+sigma)->H_1^(-1+sigma).              (FM11)
```

Here 2+sigma<3 and 1-sigma<2 are strictly below the index-plus-one
Pitt thresholds. The product is the original common L2 distributional
pairing. It is not a claim that the doubled divergence of the physical
inhomogeneous forcing is L2.

Both maps use precisely the scalar Friedrichs domains in the frozen
[induced-boundary review](holographic_bulk_scalar_cascade_action_review_20261026.md),
SHA256 54c4ec77edc054cc444213d314274727375041072b7d3d14eb077cdb1ae22806.
The forced fractional/logarithmic collar coefficients are retained.
No independent constant or z^-1 scalar slow coefficient is added by
interpolation or by the cutoffs. For simultaneous compatible tensor
approximants, the scalar errors e/z, D_i and D_z/z remain zero on the
common core and in any continuous cascade limit, as established there.
FM8 supplies a missing continuity bound; it does not redefine those
errors or their initial data.

The multiplied output is a FORCING-space element, not an assertion that
it is itself a mass-three solution or belongs to the mass-three form
domain. At small sigma the fractional graph space need not provide a
pointwise boundary trace. The ensuing Friedrichs wave evolution and the
common compatible core impose the solution's induced boundary conditions.
This distinction is required when interpreting the singular but admitted
forcing powers generated by z^-3.

The actual unpeeled corner, its affine tensor lift, normal Ward root,
contact Z and independent higher source jets still have to be carried.
In particular the unpeeled chi does not have the high initial graph
norm used for the peeled homogeneous remainder. A value theorem for
that homogeneous remainder is a separate consequence of a complete
Cauchy norm and wave-estimate ledger; the new domain sidecar handles it.
The repaired forcing and its distributional initial contacts remain
additional obligations for the full original cap.

This closes the specific SC8 multiplication gap and its companion
negative-order multiplier, with a sharp upper boundary threshold for
the first unrestricted map. It does not compute the original physical
fold, selected E/L value, entropy, or establish a new physical result.

## Verification and operational receipt

The local primary theorem and transform normalization were read directly;
the archived PDF hash was verified, with no new download or archival edit.
Earlier targeted primary browsing located the same Hankel inequality;
only the theorem cited in section1 is used. Small exact symbolic checks
verified both factorizations, the radial intertwiner, the complex-phase
derivative, and annihilation of the fast boundary power. The tangential
intertwiner follows because A_nu commutes with partial_x. The reported
seven parent checks were not rerun. No numerical source calculations,
new script, other-file edit or agent were used.

AGENTS.md and both checkpoints were read. The first live check at12:53:37
reported46%, and dedicated45-second monitor43501 was started and confirmed
live. Direct checks at12:55:48,12:58:57,13:00:32,13:01:37 and13:03:49
remained above35%, ending44%. Some composition intervals exceeded the
separate two-minute guard/inspection cadence despite the live monitor;
this is not described as full cadence compliance. The proof and endpoint
audit are complete; the whole original cap problem remains open.

Final guard at13:06:18 reported44%. The dedicated monitor was stopped
successfully at the checkpoint; no reviewer process remains. Eleven
equation labels are unique, fences balanced, local links valid, and the
accepted parent hash was verified unchanged.
