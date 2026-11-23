# Holographic QNEC Matter and Finite Width Contract

September30,2026. Frozen before numerical implementation. Both versioned
primary PDFs are archived with receipts in data/raw/holographic-qnec-v1.
The2019 thin-shell equations are a benchmark, not our new contribution.
The bounded extension is the first-order response to finite shell thickness,
with a derived edge scaling prediction and an independent bulk calculation.

## Conventions and Source Checks

Use AdS radius1, flat boundary ds^2=-dt^2+dx^2, c=3/(2G), S=c A/6.
Move only the LEFT interval endpoint by lambda k, k=(1,s), s=+1 inward,
s=-1 outward. Thus k=2 partial_(x+) or2 partial_(x-), not a unit
derivative of x+ or x-. For ds^2=z^-2[-(1-epsilon M(v)z^2)dv^2-2dvdz+dx^2],
thermal normalization gives T_tt=T_xx=c epsilon M/(24pi),
T_kk=c epsilon M/(12pi). Define the first-order normalized gap
q=(6/c) d_epsilon Q|_0 = M(t)-[delta A''+2 A0' delta A'].

Version2412.13256v2 printed Eq1.1 has a minus sign inside the bracket.
It fails its own thermal-saturation limit; the correct standard combination
is S''+(6/c)S'^2. Source1901.04499v2 printed Eq4.4 labels cM/(12pi)
as T_tt, whereas that coefficient is T_kk in these conventions. Keep these
local consistency findings distinct from author-confirmed errata. Images of
the actual PDF pages were inspected and saved. Do not silently copy either
inconsistent formula or infer that a whole paper is invalid.

Derive thermal saturation for S=(c/6) log[sinh(mu D+)/mu epsUV]
plus the other chirality, T_++=c mu^2/(12pi), mu=sqrt(M)/2.
Use c=6,60, mu=.5,1 and chiral lengths.5,2. Vacuum limit separately.
Wrong-sign residual must be explicitly nonzero. Derive FG stress from the
static metric transformation z=rho/(1+M rho^2/4) as an independent
normalization control, rather than using saturation to define everything.

## Independent Bulk Variation and Thin Shell Benchmark

For interval length l at time t, put r(lambda)=sqrt(l^2-2s l lambda)/2,
theta in[0,pi], z=r sin(theta), v=t+lambda(1-cos(theta))/2-z.
The first length variation is

delta A(lambda)=(1/2) integral sin(theta)
  [lambda sin(theta)/2-r cos(theta)]^2 M(v) dtheta.

It follows from delta A=(1/2) integral delta g_ab u^a u^b ds on the vacuum
geodesic, not from inserting the paper's final QNEC formula. For a sharp
step, find exact shell-crossing angles and integrate over the positive-v
pieces with Gauss32/48. Differentiate using the five-point formulas with
h/l=.001,.0005,.00025. Also use independent60-digit differentiation of
the elementary trigonometric primitive for the six crossing cases at l=2.

Fixed benchmark: l=2,4; t/l=-.1,.1,.25,.45,.55; both null directions.
Compare with PDF Eqs4.20/4.21 (PDF numbering, not HTML numbering) to1e-6
absolute, and with the high-precision primitive to1e-30 there. Test the
constant-M variation delta A=[l^2-2s l lambda+2lambda^2]/12.
Do not evaluate the discontinuous endpoints t=0 or t=l/2 for the sharp step.

## Finite Width Prediction Before Results

Let F_s(t/l) be the sharp-step normalized gap, zero outside0<t<l/2.
Within that interval r=t/l, the benchmark yields

```text
F_in = r sqrt(1-4r^2)(1+r) + (1/2)sqrt((1+2r)/(1-2r)),
F_out = (1/2-r)(1-2r^2)sqrt((1-2r)/(1+2r)).
```

Both are nonnegative. Linearity predicts the consistency constraint
q_M(t,l)=integral M'(u) F_s((t-u)/l) du. Thus nonnegative shell density
preserves nonnegative q at this perturbative order. This is not asserted
for arbitrary time/radial profiles, finite-amplitude solutions or all CFTs.

Use M(v)=[1+tanh(a v)]/2. Independently compute derivatives under the
bulk theta integral, including M',M'' and moving-geodesic terms, with
16 equal theta panels and Gauss32/48 per panel. Compare to the convolution
after removing its integrable square-root endpoint with u=t-l/2+w^2/a.
Use adaptive quadrature epsabs=epsrel1e-11, then1e-12 as a control.
Fixed smooth cases: l=2, a*l=4,16,64, t/l=-.1,.25,.5,.7; both directions.
Require normalized agreement and Gauss refinement<1e-7/(the chosen
normalization convention: error divided by1+abs(q)). No threshold fitting.

At t=l/2+z/a, A=a*l, sharp-kernel expansions predict

```text
q_in/sqrt(A) -> C_in(z)=(1/2) integral_0^infinity sech^2(z+w^2) dw,
A^(3/2) q_out -> C_out(z)=(1/2) integral_0^infinity w^4 sech^2(z+w^2) dw.
```

The first inward correction is C1(z)/A in q_in/sqrt(A), where
C1(z)=(5/4) integral_0^infinity w^2 sech^2(z+w^2) dw.
Derive these coefficients symbolically before comparing any numbers.
No fit of a power, amplitude or time offset is permitted.
Fixed edge cases: l=2, A=16,64,256,1024, z=-1,0,1, both directions.
Compare direct bulk variation with convolution to the same1e-7 normalized
threshold. At A1024 leading scaled coefficients must agree within3% and
the first inward correction must reduce its error. Cross-check the three
universal integrals at z=0 at60 digits to1e-10 relative.

The calculation is a derivative at epsilon=0 with finite a,l. Do not
promote it to a finite-energy prediction at arbitrarily sharp shells without
an amplitude/remainder check. A large-c leading HRT result is not a computed
bulk-loop entropy correction or a new theory of gravity. Novelty beyond
this application is unestablished; the source literature already studies
smooth-shell rounding and thin-shell divergences.

## Reproducibility and Next Gate

Existing SciPy/SymPy/mpmath, one numerical thread, small deterministic
quadratures, exclusive-create reports and exact replay. Pin source receipts,
source images, protocol and scripts. Test the moving-shell boundaries,
null normalization, independent finite differences, thin/smooth agreement
and wrong-sign controls. Preserve any failed gate.

After this batch, the next required test is finite-amplitude HRT response
or an analytic uniform remainder for the same smooth profile near the edge,
plus precise prior-art qualification. Do not claim the broad goal complete
from a benchmark, a printed-sign inconsistency or an unchecked asymptotic.
