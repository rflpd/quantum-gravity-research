# Disjoint Euclidean Exchange Protocol

October 4, 2026. Frozen before implementation/comparison. This is a
common-radial-cutoff descendant bilinear benchmark for the selected
diagram program, not identification of an unsplit Euclidean topology
with Figure4(a). The compact source and inverse prescription are unchanged.

## Independent Cutoff Routes

For two separated boundary points of distance R>0 use
f_i=z^3/(z^2+|x-b_i|^2)^3, H_i=(nabla nabla-g)f_i. Define
I_e(R)=integral_(z>=e) sqrt(g) H1:H2. At finite e>0 it is absolutely
integrable. Test a direct bulk Schwinger-parameter reduction against the
separate one-derivative radial boundary pairing. All transverse and upper
radial endpoints must be controlled.

Set v=u(1-u), q=e^2, c=R^2 v, D=q+c. The boundary route is

    I_e=24pi q^2 integral_0^1 du v^2
          [4q^3-43q^2 c+52q c^2-6c^3]/D^8.

The volume route uses J_ab=integral d^2x/(s1^a s2^b),
J_ab=pi Gamma(a+b-1)/(Gamma(a)Gamma(b))
 integral du u^(a-1)(1-u)^(b-1)(z^2+R^2v)^(1-a-b), and

    integral d^2x sqrt(g) H1:H2
      =96z^3 J33-576z^5 R^2 J44+576z^7 R^4 J55.

Integrate the z powers from e to infinity analytically, leaving an
independent one-dimensional numerical integral. Do not define the
volume route as a derivative of the boundary formula.

Use R=.7,1,1.4 and e/R=.2,.08,.03,.01 at60digits. Require agreement
between the two routes within relative1e-35 and convergence toward
4pi/R^6, with final relative error below.02 and decreasing errors.
The endpoint rescaling u=q t/R^2 yields the prospective limiting moment
integral_0^infinity t^2(4-43t+52t^2-6t^3)/(1+t)^8 dt=1/12;
two endpoints give4pi/R^6. Verify this moment exactly, not by fitting.

Check the bulk contraction and boundary algebra against independently
differentiated Hessians at two off-boundary points. The point-source
absolute divergence as e->0 must remain explicit; only the signed
radial-cutoff/distributional value is qualified.

## Actual Disjoint Bra and Ket

Reuse the fixed compact-source plane quadrature from the metric batch.
Its bra and ket supports have opposite eta and a nonzero separation gap.
Evaluate B_e=integral J_ket(b1) J_bra(b2) I_e(|b1-b2|) and compare with
4pi times the previously frozen compact-source norm. Use source orders
(12,24),(20,40),(32,64), and cutoff e=.1,.05,.02. Use a vectorized
Gauss implementation of the endpoint-rescaled boundary integral, order64,
checked against the60digit point result to relative1e-8. Source refinement
must give relative1e-5 at the last two orders; finite-cutoff error must
decrease and be below.1 at e=.02. The cutoff discrepancy is not rounding
error and no fitted extrapolation is permitted.

The qualified single-inverse extension gives a prospective ordered
exchange coefficient9G/(32pi) times I for unnormalized Q, half that for
unit Q/sqrt2. Its identification with a common-cutoff double inverse
requires separate justification. No diagram completion flag follows
from the descendant bilinear or source norm agreement.

## First Evaluation Failure and Prospective Exact Reduction

The independent60digit volume/boundary routes agree and the cutoff
limit passes. The original64-node fast endpoint quadrature misses its
1e-8 threshold at e/R=.03 and.01, with relative errors4.12821e-6 and
3.28150e-6. Preserve that implementation and those checks; do not relax
the tolerance. The proposed replacement evaluates the parameter integral
by an exact recurrence, algebraically simplifying cancellations first.

With a=1+4(e/R)^2 and t=2u-1 define
J_n(a)=integral_0^1 dt (a-t^2)^(-n). Use
J_1=atanh(1/sqrt(a))/sqrt(a), and

    J_n=1/[2a(n-1)(a-1)^(n-1)]+(2n-3)J_(n-1)/[2a(n-1)].

Express the frozen boundary polynomial as a linear combination of these
J_n, then simplify the rational and J_1 coefficients symbolically before
double-precision evaluation. Recheck the unchanged point and source
targets. This is an evaluation change, not a different pairing.

## Contour Gate

Independently assess the fixed Euclidean cap in the region-labelled
Figure4(a). Analytic continuation after integration may differ from
holding the cap0<tau<2pi fixed, through its two time-join boundary values.
Keep tensor Wick factors, the causal ordering, canonical half-vertices,
source support and all boundary terms. A successful disjoint Euclidean
benchmark is not a proof that the cap equals the continued full mixed
leg, and not permission to discard the remaining contour placements.

## Prospective Direct Coordinate Check

The two reduced one-parameter integrands simplify to the same rational
function. Their separately derived formulas are useful algebra checks,
but they are not independent full-coordinate numerical quadratures.
Before reporting, add a direct two-dimensional radial-face integral
and a direct three-dimensional volume integral at R=1, e=.2,.08, using
Gauss orders32,64,96. Require finest relative error below1e-9 against
the60digit value; record every order, including any failure.

Split x into (-infinity,0),(0,R/2),(R/2,R),(R,infinity), reflect y>=0,
and use rational maps with local scale z for every patch. For the bulk
use z=e/(1-w), 0<w<1, with its Jacobian. Integrate the independently
differentiated coordinate densities directly, without a Schwinger
parameter or recurrence. No threshold change is permitted on failure.
