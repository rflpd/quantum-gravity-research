# Replica reflection, actual cut, and ordinary first jets

Independent bounded review, 2026-10-28. Only this file owned; no agents.
Started20:51:28UTC, quota52%; own45s watcher67327 confirmed live.
Partial findings saved before20:56; physics stop21:01UTC.
Read437 handoff/results, LC4, RD1--10 and source-completion ledger.

## RJ1. The symmetry is exact, but its surface matters

Write R(x,y,z)=(x,-y,z), w=log((a+zeta)/(a-zeta)) on0<Imw<2pi.
On the paired source banks w(conj zeta)=conj w(zeta)+2pi i. Therefore
h_n(conj zeta)=conj h_n(zeta) for h_n=(a/n)coth[(w-i pi)/(2n)].
Its Roberts extension commutes with R, including its Jacobian and U/z.
The original source implementation pairs centers(c_x,c_y) and(c_x,-c_y)
with cap_filter(y) and cap_filter(-y), equal reflected weights. Reflection
exchanges these labels; it does NOT fix an individual ket source.
The completed same-center tensor, paired and integrated, thus obeys
R^*That_n=That_n; the natural full Euclidean inverse obeys R^*Mhat_n=Mhat_n.
This uses the actual geodesic preparation row and P exactly once, rather
than inserting Fhat into an unrelated old preparation formula.

The actual surface is Sigma_n=I_n Sigma, I_n=D_(1/n) R_delta^a,
delta=pi(1-1/n). Its reflected common-chart symmetry is
S_n=I_n^-1 R I_n=R_(-2delta)^a R, not R.
Hence ordinary normal velocity on the ACTUAL surface is not set to zero
by normalized reflection. Reflection about normalized y=0 is the wrong
surface for that inference. The two metric banks are not these source labels.

## RJ2. Exact boundary obstruction to a whole-x source strip

For real common coordinate X, put t=tan(delta/2). The actual boundary cut is
I_n(X)=(a/n)(X+i a t)/(a+i X t),
Im I_n(X)=(a/n)t(a^2-X^2)/(a^2+X^2 t^2).
Since h_n=I_n f_n, its original preimage is determined by
f_n(zeta)=a tanh[w(zeta)/(2n)] real.
For the exterior cut it has Imw=pi n, and exactly
zeta=a[sinh u+i sin(pi n)]/[cosh u+cos(pi n)].
Writing zeta=x+i y gives x^2+y^2+2a y cot(pi n)=a^2.
For each fixed y in the interior of the affected original cap,
y(n-1)<0, this circle has
x^2=2a|y|/(pi|n-1|)+O(1).
Thus it intersects the actual noncompact Gaussian support for EVERY
sufficiently small nonzero n-1: lower bank for n>1, upper for n<1.
The boundary density there is nonzero because tau(0)>0 and the capped
Gaussian is positive. This is an exact support assertion, not a claim
that a nonzero scalar source forces every component of P to be nonzero.
The common exterior coordinate is X=a coth[u/(2n)], so X/x tends to1
along this escaping intersection as n tends to1; it also escapes in
the common chart, rather than entering a fixed compact initial past.
The interior branches Imw=0 or2pi n stay in a small arc of height
at most a|tan(pi n)|=O(|n-1|), inside the original gap for small n-1.
Consequently RD1's fixed whole-x source-free strip is unavailable at finite n.
The escaping intersection has |x|~|n-1|^-1/2 and Gaussian size
exp[-c/|n-1|+O(|n-1|^-1/2)]; its flatness does not restore an exact gap.

## RJ3. Material scalar jet, including the moved normal

Let tau=tr_g M, K=-Dilation+pi K_mod,E and
b=(a^2-x^2-z^2)/(2a). Exact isometry pullback gives
dot tau_com=dot tau_hat+K tau_0.
Normalized reflection makes partial_y dot tau_hat|Sigma=0, but instead
partial_y dot tau_com|Sigma
 =pi[b tau_0,yy+(x/a)tau_0,x+(z/a)tau_0,z].
The ordinary Lorentzian velocity is i times this formula (y=iT).
The unit-normal derivative has the additional factor z; its exact
moving version is I_n^*(n_n tau_hat)=n_0(I_n^*tau_hat),
n_n=(I_n)_*n_0. No separate normal correction may be dropped or added twice.
Using (-Box_E+4)tau=-4kappa tr K_E, the same bracket can be written
b[-tau_zz+tau_z/z+4tau/z^2+4kappa tr K_E/z^2-tau_xx]
 +(x/a)tau_x+(z/a)tau_z. This retains the actual Euclidean source.

In a locally source-free strip, if tau_0=z^Delta gamma(x,y)+higher powers,
the new leading ordinary trace velocity coefficient is
gamma_1=i pi[(a^2-x^2)gamma_yy/(2a)+x gamma_x/a+Delta gamma/a] at y=0.
This identifies the coefficient; it does not by itself prove it nonzero.
The coefficient gamma is fixed by the complete inverse and is not
determined by the local indicial equation. No new independent boundary
source or arbitrary zero velocity is licensed by this formula.

## RJ4. Tensor slots and sufficient local repair

For the covariant frame q=z^2 M let B=DK-(K^z/z)Id. Then exactly
dot q_com=dot q_hat+K.partial q+B^T q+q B.
In order(x,y,z), B=(pi/a)[[0,x,0],[-x,0,-z],[0,z,0]], partial_y B=0.
Differentiate this entire formula before taking y=0 or Wick rotating.
Reflection makes slots with one y index odd and the other slots even;
it does not set the derivatives of odd slots to zero.
More explicitly, with all quantities below restricted to Sigma,
partial_y dot q_com=partial_y dot q_hat
 +K.partial(q_y)+(pi x/a)q_x-q_y+(pi z/a)q_z+B^T q_y+q_y B.
For an even slot this reduces to pi[b q_yy+x q_x/a+z q_z/a]
 +(B^T q_y+q_y B) in that slot. Odd-slot value variations instead are
pi b q_y+B^T q+q B. These latter terms also change the initial values.
For W=diag(1,i,1) in order(x,y,z), the actual Lorentzian jets are
dot q0,L=W^T dot q_com W and dot q1,L=i W^T partial_y dot q_com W.
For the covariant tensor itself, isometry naturality gives
I_n^*(nabla_(n_n) Mhat_n)=nabla_(n_0)(I_n^*Mhat_n).
Thus the frame formula and ordinary derivative already include moving
normal/tensor-slot effects; ordinary velocity is not simply a frame-normal
covariant derivative with its connection terms suppressed.

For any FIXED compact initial causal past, the escaping intersection is
absent for a sufficiently small n interval. Compact near-identity and
the original gap give a common local strip and lower collar there.
First take the FULL nonlocal Euclidean inverse. Then localize its actual
two initial jets with fixed smooth lateral/upper cutoffs equal to one on
an open neighborhood of the entire observation's initial causal past.
Retain the resulting initial-data differences and all equation/constraint
commutators; use finite propagation of the admitted original reflecting
kernel to exclude their influence on the observation.
Local Euler extraction with nested cutoffs can then use that local gap.
This is a sufficient localization strategy, NOT a proof of replica
coefficient/conormal secants or of the expanded LC4 propagation theorem.
Cutting the source before the Euclidean inverse would change the data.

In particular the437 source H1/inverse H3 theorem does not supply all
ordinary horizontal derivatives near z=0 needed by RD3. Finite-family
curved images of the original radial joins have only the known finite
isotropic regularity. The local source gap does not fix that global
parametric regularity issue. A source-adapted diffeomorphism/commutator
argument would require a separate proof; none is assumed here.

## RJ5. Targeted general-ledger receipt

Read complete GL1--4, including formulas GL1--5, at SHA256
424d129ed87894729b7725af8900c8919e066ad8ee56fe98dbab365e8afcbca5.
Accepted GL2's algebra CONDITIONAL on the actual differentiated RD9
expansion: every v_T and b velocity acquires the two indicated Wick
factors. Its reflected specialization recovers the old ledger exactly.
An independent inline symbolic substitution of Euclidean A_yy,A_yx,V_y,
V_x,T_b,U into the Wick map gives ten zero residuals for GL2's five
value/five ordinary-velocity slots; current GL hash rechecked20:58:44.
Accepted the two-data chiral formula: Ward gives a_T=b_x, b_T=a_x,
with values(a0,b0) and dependent velocities(b0_x,a0_x).
Accepted gamma1=i gamma_y and the leading fractional U_tf velocity
G gamma1 z^Delta, G=Delta^2/4-1/3. Other Hessian components start at
Delta+1 or higher; their actual differences must remain in both remainders.
The two full-trace data in GL5 remain separate from that tracefree lift.
No new scalar propagation/domain theorem is certified by this algebraic
receipt. GL4 correctly retains the coefficient/secant regularity gate.

## RJ6. Decision and exact remaining claims

Proved: normalized paired-source reflection, its different common-chart
reflection surface, the material scalar/tensor first-jet formulas, and
failure of the finite-family whole-x source gap on an actual supported bank.
The original implementation explicitly uses bx tiled twice, by=(by,-by),
and weights tiled twice; same-center squares are paired, not replaced by
a square of the summed source. Individual ket rows have no such parity.
Source files checked: continuum_preparation.py, continuum_collar.py,
heat_preparation.py, plus the original image-integral B1--2.

Not proved here: nonvanishing of the actual extracted gamma1, nor a
nonzero finite-family P_com,zz boundary coefficient. A nonzero F trace
does not by itself prove the latter moment expression nonzero. If present,
its order-z^2 frame forcing would require a new scalar forced sector in
the global RD ledger; it cannot be discarded as merely exponentially small.
On the fixed compact local strip P vanishes for nearby n, and dot P
vanishes in the old strip at1. The far escaping defect does not invalidate
that local statement, but forbids the previous uniform whole-x argument.
No full LC4 replica extension, Lorentzian cap derivative, physical cut,
E/L or entropy claim is made.

Final receipt: physics stopped20:59:21UTC, before21:01. Direct guard50%;
watcher67327 inspected and stopped at20:59:21 (exit130). All own direct
guard intervals stayed below120seconds; largest approximately104seconds.
Only this new review file edited; no agents or research processes remain.
