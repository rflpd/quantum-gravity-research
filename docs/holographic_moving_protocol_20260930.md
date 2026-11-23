# Moving interval mode derivation and nonlinear prediction

September30,2026. Frozen before numerical comparison. Same scalar action,
state, reflecting quantization, vacuum subtraction and orderG^0 as the
[relative-entropy protocol](holographic_relative_protocol_20260930.md).
No new state is guessed from a metric. This implements the approved moving
extension, not full entropy or full quantum gravity.

## Exact boundary mode transformation

Let (t,c,R,alpha) be the interval time, center, radius and preparation scale.
Use R<alpha/2. Rindler boundary coordinates (T,Y) obey

```text
x_physical = c+R sinh(Y)/(cosh(Y)+cosh(T)),
t_physical = t+R sinh(T)/(cosh(Y)+cosh(T)).
```

The Poincare wavefunction from the quench protocol gives the boundary
coefficient, with v_plus=Y+T and v_minus=Y-T,

```text
c_plus=alpha+i(c+t), c_minus=alpha-i(c-t),
f_boundary = (alpha R)^d /sqrt(2 pi)
 * [c_plus cosh(v_plus/2)+iR sinh(v_plus/2)]^(-d)
 * [c_minus cosh(v_minus/2)-iR sinh(v_minus/2)]^(-d).
```

Here d=Delta. This follows by factoring
x_physical^2+(alpha+i t_physical)^2 into its light-cone factors and using
cosh(Y)+cosh(T)=2cosh(v_plus/2)cosh(v_minus/2).

Define Q_plus=sqrt(c_plus^2+R^2), Q_minus=sqrt(c_minus^2+R^2),
h_plus=atanh(iR/c_plus), h_minus=atanh(-iR/c_minus), taking the branches
continuous from R=0 with Q_plus/minus=c_plus/minus at R=0. Then each bracket
is Q cosh(v/2+h). Re(c_plus/minus)>0 and R<alpha/2 avoid root crossings.

The directly integrable Fourier transform is

```text
integral dv exp(i l v) cosh(v/2+h)^(-d)
 = exp(-2i l h) 2^d Gamma(d/2+i l)Gamma(d/2-i l)/Gamma(d).
```

Contour shifting is valid for |Im h|<pi/2, with exponentially decaying
endpoints and no cosh zeros crossed. This independently fixes both amplitude
and phase, using l_plus=(k-w)/2,l_minus=(k+w)/2. Calibrate the common radial
mode normalization to1805.08782v3 Eqs3.31-3.32 (already checked), not to the
entropy prediction. Consequently, up to radial-mode phase conventions,

```text
s_plus=2 Im h_plus = atan(2 alpha R/((c+t)^2+alpha^2-R^2)),
s_minus=-2 Im h_minus = atan(2 alpha R/((c-t)^2+alpha^2-R^2)),
b=(s_plus+s_minus)/2, v=(s_minus-s_plus)/2,
a=(sin(s_plus)sin(s_minus))^(d/2), L_i=b w_i+v k_i,
alpha_i = a F_i exp(+L_i) exp(i chi_i+i phi),
beta_i  = -a F_i exp(-L_i) exp(i chi_i-i phi),
chi_i=-[(k_i-w_i)Re h_plus+(k_i+w_i)Re h_minus],
phi=d arg(Q_plus Q_minus).
```

F_i is the real centered spectral factor. The overall X phase exp(-i phi)
cancels in X rho0 X^dagger. Setting b_i'=exp(i chi_i)b_i removes the other
phases from X while leaving the thermal Hamiltonian and rho0 unchanged.
Thus entropy is phase-invariant; it is not enough to discard phases solely
because the entropy is real. Test this with complex oscillator matrices.

## Normalization without a nonuniform expansion

Check the exact Bogoliubov normalization using the full coefficients, not
their fixed-frequency leading-small-R approximation. Write p=(w+k)/2,
q=(w-k)/2, and use the full-plane even continuation of f_d. The Jacobian
is2. The normalization reduces to products of

```text
J(s)=integral dp |Gamma(d/2+i p)|^2 exp((2s-pi)p)
    =2 pi Gamma(d)/(2 sin(s))^d,
N=a^2 2^(2d-1)/(4 pi^2) * 2 J(s_plus)J(s_minus)/Gamma(d)^2
 =a^2/(sin(s_plus)sin(s_minus))^d=1.
```

Require0<s_plus/minus<pi. Numerically challenge J at d1.5 and s=.07,.15,.25
using35-digit integration on both half lines, subdivisions0,1,10,100,1000,
infinity; relative error<1e-22. This specifically retains the high-frequency
normalization weight that a naive small-R cutoff would miss.

## Bulk quadratic entropy kernel

The centered thermal-contraction derivation extends by replacing s w_i
with L_i. In the two momentum integrals define

```text
M0(w)=integral dk f_d(w,k),
Mv(w)=integral dk f_d(w,k)cosh(2v k).
```

Odd sinh moments vanish. The independently derived bulk quadratic term is

```text
D2 = a^4 2^(4d)/(32 pi^4) integral_0^infinity dw1 dw2 *
 { H(w1-w2)/2 [M01 M02+Mv1 Mv2 cosh(2b(w1+w2))]
  +H(w1+w2)/2 [M01 M02+Mv1 Mv2 cosh(2b(w1-w2))] },
H(w)=pi w/sinh(pi w), H(0)=1.
```

Momentum factorization avoids a large four-dimensional array; it does not
discard momentum dependence. Wrong-model control: omit v in Mv while
retaining a and b. This must disagree on all nonzero-t/nonzero-c settings.

## Unfitted boundary prediction

For each replica pair j, phi_j=pi j/n, the two reconnections are

```text
A_j=[sin(s_plus/n)sin(s_minus/n)]^(2d)/sin(phi_j)^(4d),
B_j=[sin(s_plus/n)^2/(sin(phi_j)^2-sin(s_plus/n)^2)]^d
   *[sin(s_minus/n)^2/(sin(phi_j)^2-sin(s_minus/n)^2)]^d.
pair_n=n/2 sum_j(A_j+B_j).
```

At d=3/2, differentiating the exact residue polynomials S3,S4 at n=1
predicts C=16/35 and coefficient2/3 of sin(s_plus)^2+sin(s_minus)^2 in
D2/[C(sin(s_plus)sin(s_minus))^3]. Therefore for fixed t,c,alpha,

```text
P=[(c+t)^2+alpha^2][(c-t)^2+alpha^2], D_plus/minus=(c+/-t)^2+alpha^2,
D2 = (16/35)(2 alpha R/sqrt(P))^6 [1+d2 R^2+O(R^4)],
d2 = 3[1/D_plus+1/D_minus
       -(10 alpha^2/9)(1/D_plus^2+1/D_minus^2)].
```

This is derived from both pair channels, not fit to the bulk. In the
centered t=c=0 case d2=-2/(3 alpha^2), matching the previous result.
Independent symbolic Taylor algebra must give identical d2. Check exact
integer-n pair sums at n2,3,4 and angle ratios1:2 and2:3, scales.06,.03,.015;
relative corrected errors improve>5 and halve with ratios12..20, resolved
above1e-20. The exact S-polynomial continuation is not an integer-n fit.

## Fixed numerical gates

- Three settings(t,c)=(.5,.7),(1.5,.7),(.5,-.7), radii.08,.04,.02,alpha1,
  d1.5. Same base/refined/larger-domain grids as the centered protocol.
  Each D2 convergence change<1e-8. Corrected prediction improves>5;
  relative remainder ratios12..20, resolved>1e-12. No post-result tuning.
- Fourier identity: both shifts at the first two settings, radius.08,
  frequencies/momenta(.7,.3),(1.1,-.4);35digits, relativeerror<1e-22.
- Boundary wavefunction factorization at (T,Y)=(.2,.3),(-.4,.5): relative
  error<1e-12. Angle/root/amplitude identities<1e-12.
- Two-mode density matrices: w=(.7,1.1), k=(.3,-.4), F=(.3,.2),a=.2,
  occupancy8,12; two moving settings R=.08, with actual phases and with
  phases zero. Matrix/contraction and phase invariance relativeerror<1e-8.
- Centered regression at R=.04: reproduce earlier bulk D2 to1e-10.
  Rescale(alpha,t,c,R) together by2; reflection t,c individually: invariant
  D2 to1e-10. The no-tilt control must differ by>1e-8 relative in all9cases.
- Integrate same-order area and Kbulk as before. Report Sbulk=Kbulk-D2 and
  Sboundary=Kboundary-D2 explicitly as truncations and the geometric identity
  as inherited, not a new independent full-FLM verification.
- Old source/code/report hashes unchanged; exact serialized new replay;
  focused tests and full holographic test suite. Retain all failed gates.

## Scope and novelty gate

The tested remainder belongs to D2. Full D has generally R^9 three-cycle
terms, so it does not share the tested R^10 absolute remainder. The model
does not yield a full entropy or a new universal law. Uniform all-order
control and a rigorous total numerical bound are not claimed.

1705.01486v3 Eqs3.19-3.21 already express the quadratic entropy via modular
conformal blocks;3.3 discusses convergence;5.15 gives a leading cubic term.
The2018 exact mode coefficients,2020 local quench and2024 descendant work
also constrain novelty. After this batch, assess whether our explicit
coefficient and independently checked implementation warrant a technical
reproducibility note, not an unearned discovery claim. No automatic larger
grid or higher-coefficient campaign before that decision.
