# Independent contact matching review

Date: 2026-10-01. Scope: analytic diagnostic for a real canonical scalar in
unit-radius AdS3, with physical external dimension D>1 and standard reflecting
boundary conditions. Only this review document is written. The interacting
baseline, code, protocols, and source-audit chain are outside this assignment.

## Verdict and conventions

The proposed contact coefficients are correct:

\[
 \boxed{\delta K=\frac{\lambda}{8\pi(2D-1)}},\qquad
 \boxed{\frac{M_{\rm contact}}G
 =-\frac{\lambda\Gamma(2D-1)}{8\pi\Gamma(D)^4}}.
\]

Here the Lorentzian matter action is

\[
 S_\phi=-\int\sqrt{-g}\left[
 \frac12(\nabla\phi)^2+\frac12m^2\phi^2
 +\frac{G\lambda}{4!}\phi^4\right],\qquad m^2=D(D-2)
\]

at leading order, with counterterms fixing the physical one-particle dimension
to D. Define the coefficient by

\[
 E_2-2E_1+E_0=G(K_{\rm base}+\delta K)+O(G^2).
\]

The boundary operator has two-point function \(P_{12}^{-D}\), and the Mellin
convention is equation (157) of
[Costa, Goncalves and Penedones, 1404.5625v1](https://arxiv.org/abs/1404.5625v1).
The contact is one complete four-leg vertex. Multiplying it by the three
gravitational exchange pairings would overcount it by three.

The proposed tuning also follows, conditional on the supplied baseline:

\[
 K_{\rm base}=-\frac{2D^2(8D^2-2D-7)}{4D^2-1},\qquad
 \boxed{\lambda_*=-\frac{16\pi D^2(2D+5)}{2D+1}}.
\]

This matches one scalar anomalous dimension to the formal value \(-4D^2\).
It is a different bulk interaction, not a normalization repair or a result
requiring a change to the zero-quartic baseline. The baseline gravitational
formula is an input to this comparison, not independently rederived here.

## 1. Fock-space derivation

Use boundary-normalized global time and angular period \(2\pi\):

\[
 ds^2=-(1+r^2)dt^2+\frac{dr^2}{1+r^2}+r^2d\varphi^2.
\]

The lowest positive-frequency mode is

\[
 f_0(t,r)=\frac{e^{-iDt}}{\sqrt{2\pi}}(1+r^2)^{-D/2}.
\]

Its Klein-Gordon norm, including the lapse, is

\[
 (f_0,f_0)=2D\int_0^{2\pi}d\varphi\int_0^\infty
 \frac{r\,dr}{1+r^2}|f_0|^2
 =2D\int_0^\infty r(1+r^2)^{-D-1}dr=1.
\]

The perturbing Hamiltonian uses \(N\sqrt h=r\), not \(\sqrt h\) alone:

\[
 H_{\rm contact}=\frac{G\lambda}{24}
 \int_0^{2\pi}d\varphi\int_0^\infty r\,dr\,:\phi^4:.
\]

In the normalized state \(|n\rangle=(a_0^\dagger)^n|0\rangle/\sqrt{n!}\),
the number-preserving part of the normal-ordered vertex is
\(6|f_0|^4(a_0^\dagger)^2a_0^2\). Thus

\[
 \langle n|:\phi^4:|n\rangle=6n(n-1)|f_0|^4,\qquad
 I_4=\int r\,dr\,d\varphi\,|f_0|^4
 =\frac1{4\pi(2D-1)}.
\]

Consequently

\[
 \delta E_n=\frac{G\lambda}{4}n(n-1)I_4,\qquad
 \delta(E_2-2E_1+E_0)=\frac{G\lambda}{2}I_4
 =\frac{G\lambda}{8\pi(2D-1)}.
\]

Both identical-particle factors are explicit: choosing two creation operators
in four fields gives 6, and their matrix element in \(|2\rangle\) is 2.
Dividing by \(4!=24\) gives \(12/24=1/2\). Positive potential coupling
therefore raises the connected two-particle energy.

Normal ordering is not an extra physical assumption about the connected
answer. With a common regulated vacuum contraction \(W(X,X)\), Wick's identity
gives

\[
 \phi^4=:\phi^4:+6W:\phi^2:+3W^2,\qquad
 \langle n|:\phi^2:|n\rangle=2n|f_0|^2.
\]

The last two terms are linear and constant in n, respectively. They cancel
in \(E_2-2E_1+E_0\), even before removing their common regulator. Vacuum and
quadratic counterterms cancel in the same way at this order. Fixing physical
D absorbs the tadpole one-body shift; it cannot absorb this connected
quartic shift. A finite quartic counterterm is a choice of the renormalized
coupling, hence additional physical four-point data. Terms involving both
this order-G contact and the order-G metric response first enter at order
\(G^2\).

As an independent oscillator check, the un-normal-ordered values
\(\langle n|(a+a^\dagger)^4|n\rangle\) for n=0,1,2 are 3,15,39.
Their connected combination is \(39-2(15)+3=12\), as above.

## 2. External normalization and Schwinger contact integral

The local primary text was read directly: equation (67),
[extracted text line 630](../data/derived/holographic-exchange-audit-v1/1404.5625v1.txt),
gives

\[
 C_{D,0}=\frac{\Gamma(D)}{2\pi^{d/2}\Gamma(D+1-d/2)}
 =\frac1{2\pi}\quad(d=2).
\]

Footnote 3 near line 1311 divides the external propagators by the square root
of their two-point normalizations. Footnote 6 near line 1630 applies the
same prescription to four external scalars in equation (153). Thus, writing
\(k_D(X,P)=(-2P\cdot X)^{-D}\), each unit-normalized external leg is

\[
 \frac{\Pi_D(X,P)}{\sqrt{C_{D,0}}}
 =\sqrt{C_{D,0}}\,k_D(X,P).
\]

Four legs give \(C_{D,0}^2=1/(4\pi^2)\), not \(C_{D,0}^4\).
As a separate convention check, the usual Dirichlet source kernel has
coefficient \((D-1)/\pi\), while its canonical two-point coefficient is
\(2(D-1)^2/\pi\). Dividing that kernel by the square root of the latter
again gives \(1/\sqrt{2\pi}\) per leg for D>1.

Expansion of the Euclidean weight \(e^{-S_E}\) supplies a minus sign.
Contracting four labeled external fields into the vertex supplies \(4!\),
which cancels the action's \(1/4!\):

\[
 \delta\langle O(P_1)O(P_2)O(P_3)O(P_4)\rangle_{\rm conn}
 =-G\lambda C_{D,0}^2\,\mathcal D_D(P_i),\qquad
 \mathcal D_D=\int_{\mathrm{EAdS}_3}dX\prod_{i=1}^4 k_D(X,P_i).
\]

There are no distinguished exchange channels for this local vertex. The
\(4!\) already counts all assignments, including those that one might
otherwise try to classify into three pairings.

To derive the contact coefficient, use Poincare coordinates \((z,x)\),
\(dX=dz\,d^2x/z^3\), and Schwinger parameters \(t_i>0\). Put
\(T=\sum_i t_i\), \(P_{ij}=|x_i-x_j|^2\). Gaussian integration in x and
the z integral give, respectively, \(\pi/T\) and
\(\Gamma(2D-1)/(2T^{2D-1})\), so

\[
 \mathcal D_D=\frac{\pi\Gamma(2D-1)}{2\Gamma(D)^4}
 \int_0^\infty\prod_i(dt_i\,t_i^{D-1})\,T^{-2D}
 \exp\left[-\frac1T\sum_{i<j}t_it_jP_{ij}\right].
\]

For clarity, setting \(t_i=\rho a_i\), \(\sum_i a_i=1\), turns the remaining
integral into

\[
 \Gamma(2D)\int_{a_i\ge0}\!\prod_i da_i\,
 \delta(1-\textstyle\sum_i a_i)\prod_i a_i^{D-1}
 \left(\sum_{i<j}a_i a_jP_{ij}\right)^{-2D}.
\]

The Schwinger/Symanzik Mellin identity expresses this last quantity as
\(\int[d\delta]\prod_{i<j}\Gamma(\delta_{ij})P_{ij}^{-\delta_{ij}}\),
with \(\sum_{j\ne i}\delta_{ij}=D\). There is no additional factorial or
Gamma prefactor. Choose its two independent variables as

\[
 \delta_{12}=\delta_{34}=D-t/2,\quad
 \delta_{13}=\delta_{24}=-s/2,\quad
 \delta_{14}=\delta_{23}=(s+t)/2.
\]

Their measure is precisely \(ds\,dt/(4\pi i)^2\), with upward contour
orientations restored. Factoring out \((P_{12}P_{34})^{-D}\) yields
\(u^{t/2}v^{-(s+t)/2}\) and the three squared Gamma factors of (157).
The stripped contact integral therefore has Mellin constant
\(\pi\Gamma(2D-1)/(2\Gamma(D)^4)\). Multiplying by
\(-G\lambda/(4\pi^2)\) proves

\[
 \frac{M_{\rm contact}}G
 =-\frac{\lambda\Gamma(2D-1)}{8\pi\Gamma(D)^4}.
\]

All Schwinger integrations used above converge for separated Euclidean
insertions and D>1. No graviton regular term has been reclassified or removed.

## 3. Barnes extraction independently recovers the energy shift

Let \(m_c=M_{\rm contact}/G\). The reduced contact correction per unit G is

\[
 F_c(u,v)=m_c\int\frac{ds\,dt}{(4\pi i)^2}
 u^{t/2}v^{-(s+t)/2}
 \Gamma(D-t/2)^2\Gamma(-s/2)^2\Gamma((s+t)/2)^2.
\]

Put \(q=t/2\), \(\alpha=-s/2\), with
\(0<\Re\alpha<\Re q<D\). For small u, moving the upward q contour right
subtracts the crossed residues. The first double pole is q=D, where

\[
 \Gamma(D-q)^2=(q-D)^{-2}+O((q-D)^{-1}).
\]

Expanding \(u^q\) at that pole and retaining its logarithm therefore gives

\[
 F_c(u,v)\supset
 -m_c u^D\log u\int\frac{d\alpha}{2\pi i}
 \Gamma(\alpha)^2\Gamma(D-\alpha)^2v^{\alpha-D}.
\]

This contour-orientation minus sign is essential: negative Mellin amplitude
for positive lambda must give positive binding-energy shift. At v=1,
Barnes' first lemma gives

\[
 J_D=\int\frac{d\alpha}{2\pi i}
 \Gamma(\alpha)^2\Gamma(D-\alpha)^2
 =\frac{\Gamma(D)^4}{\Gamma(2D)}.
\]

The lowest identical-scalar composite has leading squared OPE coefficient 2.
If its dimension changes from \(2D\) to \(2D+G\delta K\), its leading block
changes as

\[
 2u^{D+G\delta K/2}=2u^D+G\delta K\,u^D\log u+O(G^2).
\]

Higher-spin leading-twist blocks vanish as positive powers of \(1-v\) in
this projection. Consequently the Barnes residue independently identifies

\[
 \delta K=-m_cJ_D
 =\frac{\lambda\Gamma(2D-1)}{8\pi\Gamma(2D)}
 =\frac{\lambda}{8\pi(2D-1)}.
\]

This agrees with the Fock matrix element without using it to set the Mellin
normalization. Along the diagonal \(u=z^2,v=(1-z)^2\), the leading logarithm
is \(2\delta K\,z^{2D}\log z\). The factor 2 here comes from \(\log u\),
not a second contact diagram.

## 4. Tuning and the D=3/2 entropy logarithm

With the supplied gravitational baseline, direct subtraction gives

\[
 -4D^2-K_{\rm base}
 =-\frac{2D^2(2D+5)}{4D^2-1}.
\]

Dividing this target shift by the independently derived contact response
gives the stated \(\lambda_*\). At D=3/2:

\[
 \delta K=\frac{\lambda}{16\pi},\qquad
 m_c=-\frac{2\lambda}{\pi^3},\qquad
 \lambda_*=-72\pi,\qquad m_c(\lambda_*)=\frac{144}{\pi^2}.
\]

For the normalized primary/vacuum mixture, keep the physical external
dimension fixed. In the existing order-\(\epsilon^2\) replica/Hessian
convention, with \(\theta\) the dimensionless full interval angle,

\[
 Q_{1,c}(\theta/2)=\frac12\int_0^1 F_c(z,z)dx,\qquad
 z=\sin^2(\theta/2)(1-x^2),\qquad
 \delta S_c=-G\epsilon^2Q_{1,c}.
\]

At D=3/2, insert \(F_c(z,z)\supset2\delta K z^3\log z\).
Since \(\int_0^1(1-x^2)^3dx=16/35\),
\(\sin^6(\theta/2)=\theta^6/64+O(\theta^8)\), and
\(\log z=2\log\theta+\log((1-x^2)/4)+O(\theta^2)\), one obtains

\[
 Q_{1,c}\supset\frac{\delta K}{70}\theta^6\log\theta,\qquad
 \boxed{\delta S_c\supset
 -\frac{\lambda}{1120\pi}G\epsilon^2\theta^6\log\theta}.
\]

The leading scalar entropy at G=0 is \(-\epsilon^2\theta^6/140\).
Expanding its exponent \(2\Delta_X=6+2G K\) independently gives the total
logarithmic coefficient \(-K/70\), confirming the Hessian extraction.
Corrections to the OPE amplitude affect the nonlogarithmic term at this
order. Changing the reference inside the logarithm does so as well.

| Quantity at D=3/2 | Baseline | Contact at lambda* | Tuned sum |
| --- | ---: | ---: | ---: |
| K | -9/2 | -9/2 | -9 |
| Coefficient of z^3 log(z) in F1 | -9 | -9 | -18 |
| Coefficient of G epsilon^2 theta^6 log(theta) in entropy | 9/140 | 9/140 | 9/70 |

These are coefficients multiplying \(\log\theta\), whose value is negative
for \(0<\theta<1\). With fixed physical D the vacuum modular-energy shift
vanishes, so the relative-entropy logarithm has the opposite coefficient.
If instead \(\Delta_O=D+G\eta\) were allowed to shift, the composite dimension
would be \(2D+G(2\eta+K)\) and the scalar entropy coefficient would be
\(-(2\eta+K)/70\). A fixed-bare-mass endpoint contribution must therefore
not be silently included in the table.

The entropy statement uses the established smooth replica continuation and
an isolated relevant scalar family with leading squared OPE coefficient 2.
It is the quadratic-mixture diagnostic, not a calculation of all powers of
epsilon or a direct bulk entropy calculation. Degenerate scalar families
require the anomalous-dimension matrix and the state one-point vector;
the single ground-state diagonal element is then insufficient.

## 5. Crossing, higher spins, and Ward identities

The contact integral is permutation invariant before any Mellin inversion.
In reduced form it already obeys

\[
 F_c(u,v)=(u/v)^D F_c(v,u)
 =u^D F_c(1/u,v/u),\qquad F_c(u,v)=F_c(u/v,1/v).
\]

Adding it once to a crossing-symmetric exchange sum preserves crossing.
Summing its three crossed images would yield \(3F_c\); crossing would still
hold and would fail to diagnose that normalization error. The Fock and
Schwinger counts supply the independent check.

A degree-zero Mellin polynomial has no new single-trace exchange poles.
The double-trace poles come from the Gamma kernel. At this tree order the
derivative-free contact is a spin-zero truncated deformation of double-trace
anomalous dimensions. In particular its leading-twist projection onto every
nonzero-spin Mack polynomial vanishes by orthogonality to the constant.
For example, the spin-two polynomial can be normalized proportionally to

\[
 \alpha(D-\alpha)-\frac{D^2(D+1)}{2(2D+1)};
\]

its Barnes integral vanishes because the first term's moment is
\(J_D D^2(D+1)/[2(2D+1)]\). The same degree restriction applies after
subtracting lower-twist descendants at higher levels, in the ordinary
nondegenerate tree double-trace decomposition. This does not mean that the
four-point function or its crossed-channel expansion vanishes at higher
spin, nor that Virasoro and global conformal decompositions coincide.

At fixed physical external dimension and gravitational normalization, the
contact cannot change the stress-tensor exchange residue or the leading
Ward-fixed OOT coupling. It has no stress pole to do so. Stress Ward checks
therefore do not fix lambda. Scalar tadpoles and external normalization
must first be treated consistently as described above; they are not a
license to retune the Ward residue.

Matching the lowest scalar energy fixes one number. It does not establish
matching of its OPE correction, the excited scalar tower, higher-spin data,
or the full cross-ratio dependence. Any discrepancy in higher-spin anomalous
dimensions cannot be repaired by this derivative-free contact. A claim of
whole-correlator agreement would require the complete difference, after
consistent subtraction of the same disconnected and stress contributions,
to equal precisely this constant-Mellin contact solution. Nothing in the
one-number tuning proves that condition. A large-spin vacuum-sector result
also does not determine this finite-spin contact freedom.

## 6. Stability and perturbative scope

For every D>1, \(\lambda_*<0\). The quartic part of the proposed potential
is then unbounded below if extrapolated to arbitrary field amplitude with
no stabilizing higher interactions. On a fixed AdS background, a smooth
compactly supported profile of amplitude A has quadratic energy proportional
to \(A^2\), while its negative quartic energy scales as \(-G A^4\). Thus
the bare polynomial model does not supply a globally bounded scalar
Hamiltonian. The large-amplitude regime can also invalidate the gravitational
or effective-field-theory expansion, so this observation is not a derived
nonlinear gravitational endpoint or a vacuum-decay rate.

There is no new linear instability from the quartic: around phi=0,
\(m^2=-1+(D-1)^2\) obeys the AdS3 BF bound, including \(m^2=-3/4\) at
D=3/2. Perturbative few-particle matrix elements can therefore be used as
formal small-G diagnostics at fixed D and lambda. A stable completion would
need additional physical input, for example appropriate higher interactions;
neither such a completion nor finite-G control follows from the tuning.
Degeneracies with other states require diagonalizing the perturbation before
calling a diagonal Fock expectation an energy eigenvalue.

## 7. Finite lowest-scalar OPE coefficient: second datum

The proposed finite residue is also correct. Define its convention explicitly:

\[
 C_{OOX}^2=2+G a_1+O(G^2),\qquad
 \Delta_X=2D+G K+O(G^2).
\]

Here delta a1 denotes the contact-induced change in the coefficient a1,
not the change in the unsquared OPE coefficient. In the q=t/2 variable
used above, set

\[
 B(q)=m_c\frac{\Gamma(q)^4}{\Gamma(2q)}.
\]

This is the exact residual alpha integral at v=1. Since
\(\Gamma(D-q)^2=(q-D)^{-2}+2\gamma_E(q-D)^{-1}+O(1)\),
subtracting the q=D residue gives

\[
 F_c(u,1)=u^D\left[-B(D)\log u-B'(D)-2\gamma_E B(D)\right]
 +\text{higher powers of }u\text{, possibly with logarithms}.
\]

Thus \(\delta K=-B(D)\), while

\[
 \boxed{\delta a_1=-B'(D)-2\gamma_E B(D)
 =2\delta K\left[\gamma_E+2\psi(D)-\psi(2D)\right]}.
\]

In the parent's t variable, \(A(t)=B(t/2)\), so precisely
\(\delta a_1=-2A'(2D)-2\gamma_E A(2D)\). The t-contour residue carries
the factor minus one half; the Gamma double pole carries 4. These account
for both factors of two without adding a pairing multiplicity.

This coefficient is the normalized lowest-scalar squared OPE correction.
The scalar block is normalized to \(u^{\Delta_X/2}\) at leading order
and v=1. Its leading collinear function equals one there for every
dimension, so its dimension derivative has no additional constant at
v=1. Higher-spin leading functions vanish at v=1, and scalar descendants
and higher-twist families enter at higher powers of u. Along the physical
small-z diagonal, corrections in \(1-v=2z-z^2\) are likewise subleading
to \(z^{2D}\). Consequently

\[
 F_c(z,z)=z^{2D}\left[2\delta K\log z+\delta a_1\right]
 +\text{subleading terms}.
\]

The contact itself has no stress exchange to subtract. When extracting
the full baseline coefficient, subtract the same stress/vacuum-family
contribution in a consistent block convention. At D=3/2 the leading
scalar dimension 3 is separated from those protected contributions;
the subtraction cannot change the contact's leading scalar coefficient.
At resonances or in a degenerate scalar sector, use the corresponding
mixing analysis rather than reading off one individual operator.

For D=3/2, use
\(\psi(3/2)=2-\gamma_E-2\log2\) and
\(\psi(3)=3/2-\gamma_E\). This gives

\[
 \boxed{\delta a_1=\delta K(5-8\log2)},\qquad
 \boxed{\delta a_1(\lambda_*)=36\log2-\frac{45}{2}>0}.
\]

The latter is approximately 2.4533, consistent with the proposed sign.
The normalization is fixed physical D and unit external two-point
function. External-leg or mass counterterms must be absorbed into that
prescription before comparing connected four-point coefficients. If a
reference instead uses \(C_{OOX}^2=2+a_{00}/c\) and \(c=3/(2G)\), then
\(\delta a_{00}=(3/2)\delta a_1\). An unsquared or relative OPE convention
requires a further explicit conversion.

This supplies a sharper necessary condition for the same single-contact
model to match two data:

\[
 a_{1,\mathrm{target}}-a_{1,\mathrm{base}}
 =\left(K_{\mathrm{target}}-K_{\mathrm{base}}\right)(5-8\log2)
 \quad(D=3/2).
\]

Once the coupling has been fixed by the binding gap, its OPE shift is no
longer adjustable. A failure of this equation would rule out this one
derivative-free contact as a simultaneous match. Without the full baseline
finite OPE coefficient in the same convention, the present calculation
does not establish whether that failure actually occurs. Agreement of
two data would still not establish whole-VMFT equivalence.

Equivalently, define the next discriminator in this G-expansion convention:

\[
 \boxed{I=a_1-(5-8\log2)K,\qquad \delta I=0}
 \quad(D=3/2).
\]

This invariance is specific to the derivative-free contact at the order
reviewed, with external normalization and physical dimension held fixed.
It is not an invariance under general derivative interactions or a change
of mass prescription. Comparing I between the minimal EFT and the formal
target removes the freedom to choose this one coupling. The full minimal
EFT a1 remains analytically uncomputed in this review, so that comparison
is a next discriminator, not a completed exclusion or matching result.

For closure, the parent reports contact finite-remainder estimates for
lambda=-72 pi at z=0.01,0.003,0.001,0.0003 of approximately
3.07505,2.68704,2.54586,2.485918, respectively. They approach the analytic
value \(36\log2-45/2=2.453298500158\ldots\). These are parent-supplied
numerical diagnostics, not calculations repeated by this reviewer, and
their trend is not a certified error bound.

## 8. Bounded review of the parent's implementation

Read the supplied
[argument](holographic_contact_matching_argument_20261001.md) and
[script](../scripts/holographic_contact_matching.py), together with its
focused tests. No changes were made to those files, reports, or source
receipts.

Original numerical-range finding (addressed below): in the initial
[mellin_constant implementation](../scripts/holographic_contact_matching.py),
direct floating-point Gamma powers overflowed for admitted inputs such as
D=60, coupling=1. That call returned -0.0 with an overflow warning, whereas
the value is about -5.03884946513082646e-128, well within floating-point
range. The reported D=1.2,1.5,2.5 checks and the D=3/2 conclusions are
unaffected. Before claiming numerical support for every finite D>1,
evaluate the ratio through log-Gamma with appropriate range handling,
or explicitly restrict the numerical domain. This is a numerical issue,
not a change to the analytic normalization. Arbitrarily large D would
also require handling the separate Barnes factor without premature
conversion to a float.

Closure, read-only implementation inspection on 2026-10-01: the parent
replaced the direct Gamma ratio with a log-Gamma evaluation, returns zero
explicitly for zero coupling, and raises ArithmeticError for a nonzero
coupling whose resulting magnitude is nonfinite or rounds to zero.
This addresses the reported spurious-zero mechanism. The added regression
test compares D=60 against a 60-digit mpmath reference and checks explicit
range rejection at D=1000 and the zero-coupling return. The script now
targets a v2 report; preservation of v1 and regeneration of v2 are
parent-managed. No new calculation, test rerun, or report verification was
performed for this closure; the parent will rerun the suite. No further
issue was found in this bounded inspection of the fix.

No sign, identical-particle, or Mellin-measure error was found in the
target calculation. The radial variable y=(1+r^2)^(-1) gives exactly the
implemented integrand \(y^{2D-2}/(4\pi)\), and the subsequent factor 1/2
is correct. In contact(), the frequencies multiply \(\log u\) and
\(\log(u/v)\), as required by the alpha,beta change of variables. The
grid measure \(\mathrm{step}^2/(4\pi^2)\) and prefactor
\(u^{2c}v^{-c}\) are consistent. The routine returns one contact, with
no three-pairing sum. The fit flag is true, while the baseline-change,
full-completion, and stable-completion flags remain false.

The regular-term removal discriminator also checks independently.
Writing \(R_D=\Gamma(2D-1)/\Gamma(D)^4\), the regular Mellin constant in
one exchange is \(-2D^2 R_D\). Each crossed constant is the same contact
function, so removing it from all three exchanges adds \(+6D^2R_D\).
Comparing with \(m_c=-\lambda R_D/(8\pi)\) gives

\[
 \lambda_{\mathrm{remove}}=-48\pi D^2.
\]

At D=3/2 this is \(-108\pi\), with \(\delta K=-27/4\) and
\(K_{\mathrm{new}}=-45/4\), not the formal value -9. A global rescaling
of the gravitational amplitude would also rescale its Ward-fixed stress
residue at fixed D and G. Neither that rescaling nor a one-body energy
shift supplies the claimed resolution. Removing a regular constant can
preserve crossing and the stress pole while changing the physical local
interaction; those checks alone cannot justify the removal.

Executed the existing five focused tests for radial/Mellin normalization,
oscillator and one-body factors, exact discriminators, crossing and stress
order, and input validation: all passed. The source-fetch/build/report
replay test was not run by this reviewer, preserving the parent's separate
source-audit and report work. Numerical crossing and contour checks remain
diagnostics, not certified error bounds.

## Verification performed

Independent in-memory checks used 45-digit mpmath quadrature at
D=1.1,1.5,2,2.7 for the KG norm, radial quartic integral, and the Barnes
integral on \(\Re\alpha=D/2\). The Barnes integrand there is
\(|\Gamma(D/2+iy)|^4\); the numerical results agreed with
\(\Gamma(D)^4/\Gamma(2D)\) to errors below \(2\times10^{-46}\) in these
runs. For lambda=1 the resulting delta K values were respectively
0.0331572798108115283, 0.0198943678864869170,
0.0132629119243246113, and 0.00904289449385768953.

A finite oscillator calculation recovered 3,15,39 and connected coefficient
12 to floating-point accuracy. Symbolic checks independently reduced the
target coupling to the displayed lambda*, evaluated it to -72 pi at D=3/2,
and gave the entropy moment 16/35 and tuned Mellin constant 144/pi^2.
These checks supplement the analytic derivations; they are not certified
numerical error bounds or an audit of the full gravitational baseline.
