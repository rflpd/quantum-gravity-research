First isolated verdict — verified under the stated hypotheses.

Both open intervals at every signed spin of magnitude 45 through 129
have the claimed distinct-dimension lower bounds, respectively 2 and 3.
The open interval (0,1/12) in t−|J| has at least one dimension at every
signed spin of magnitude 170 through 947. All statements are conditional
and give no existence result for the theory.

The independent 384-bit ball calculation passed with twice the analytic
error estimates. The weighted diagonal subtraction used weights
1/sqrt(e[2i]) for the localized entry error e. The positive alias shift
was sqrt(21/(8(M+J))) for J the positive magnitude. The complex modular
prefactor was bounded by its exact modulus. Only the neutral brief, the
two permitted skills and quota instructions/scripts informed this review.
No feedback, external research, other results or delegation.

# Independent proof of the signed-spin bounds

All conclusions are conditional on the hypotheses in the neutral brief.
The computational inputs consist of the three parameter tuples there and
the two or one open intervals to be tested. Run from the project root with

    .venv-bootstrap/bin/python -I scripts/einstein_twist_referee.py

The script uses python-flint 0.9.0, no project imports and no data files.
The second replay below changes 384 to 512 in ctx.prec.

## Reduced trace and convergence

Choose an orientation $\epsilon=1$ or $-1$ and write $m=\epsilon J$.
Use the physical ordering of chiral variables for the first choice and
exchange the variables for the second. Multiplication by both eta factors
removes the ordinary descendants. In the variables with chiral nomes
$e^{-2\pi z},e^{-2\pi w}$ the result is
\[
 R(z,w)=v(z)v(w)+P(z,w),\quad
 v(z)=e^{21\pi z/4}(1-e^{-2\pi z}),\quad
 P(z,w)=\sum d\,e^{-\pi[z(t+m)+w(t-m)]}.
\]
Indeed $(c-1)/24=21/8$ and the vacuum has one null at level one on
each side. The signed contributions at levels $(0,0),(1,0),(0,1),(1,1)$
are $+,-,-,+$. There are no single-sided vacuum sectors.

On any domain with both real parts at least $\delta>0$, the absolute
tail at $t>T$ is at most $e^{-\pi\delta T}P(\delta/2,\delta/2)$ since
$t\pm m\ge0$. This applies on compact subsets of the product of right
half-planes and also their reciprocal images. The trace is holomorphic
there and all finite projections below may be interchanged with the sum.
Positive integral counts and convergence imply local finiteness. The rank
argument also works with arbitrary positive atomic weights.

By the eta S law and full invariance,
\[
 R(z,w)=\frac{R(1/z,1/w)}{\sqrt z\,\sqrt w}
\]
with roots positive on the real axis. The physical slice $w=\bar z$
suffices by uniqueness. In coordinates $(z+w)/2,(z-w)/(2i)$ this slice
contains an open real rectangle, so apply the one-variable identity
theorem successively, then analytic continuation. Exchange of variables
preserves the equation. The two orientations may have different $P$.
Every estimate below applies separately to either one.

## Uniform absolute errors

Let $g=11/4$. On the real diagonal
$P(1/2,1/2)\ge e^{\pi g}P(1,1)$ and
$P(2,2)\le e^{-2\pi g}P(1,1)$. Apply S at $1/2$ and discard the
positive original vacuum to obtain
\[
 P(1,1)\le C=\frac{2v(2)^2}{e^{\pi g}-2e^{-2\pi g}}.
\]
By S and coordinatewise monotonicity, for $0<a,b\le1$,
\[
 P(a,b)\le U(a,b)=\frac{v(1/a)v(1/b)+C}{\sqrt{ab}}.
\]

Fix positive magnitude $j$, $r_i=r_0+ih$ with integer index $0\le i\le2n$,
and $x=k/M$ with $-M/2<k\le M/2$. Put
$z=l-\mathrm i x$, $w=r_i+\mathrm i x$. The original phase of a primary
is $e^{2\pi\mathrm i xm}$. Take the **unnormalized** DFT at $j$, using
$e^{-2\pi\mathrm i xj}$. Its value on the original vacuum vanishes because
the only frequencies are $0,\pm1$ and $1<j<M-1$. It selects exactly
$m\equiv j\bmod M$ by the spin lattice. This remains true above Nyquist.

Let $f_i$ be the real part of this DFT applied to
$v(1/z)v(1/w)/(\sqrt z\sqrt w)$ alone. The error relative to the full
projection is at most
\[
 E_i=\sum_k\frac{U(1/s,1/u)}
                  {[(l^2+x^2)(r_i^2+x^2)]^{1/4}},
 \qquad s=\max(1,l+x^2/l),\qquad u=r_i+x^2/r_i.
\]
Indeed, take absolute values inside the nonvacuum sum at the S image.
The real reciprocal arguments are $l/(l^2+x^2)$ and $1/u$.
Lowering the former to $1/s$ can only increase the bound. Here $u\ge1$.
Pairs of vacuum samples at opposite phases are conjugates, and the
unpaired half-period is included once. Taking the real part is legitimate
since the full projection is real, even for an asymmetric spectrum.

Let $\lambda=\sqrt{21/[8(M+j)]}<l$. For aliases $m\ge M+j$ one has
$t+m\ge2(M+j)$. Shift $l$ to $\lambda$ and lower $r_i$ to 1.
For $m\le j-M$, use $t-m\ge2(M-j)$ and shift $r_i$ to $1/2$.
Summing over the entire positive trace after each shift proves the joint
alias bound
\[
 B_j=M\left[e^{-2\pi(l-\lambda)(M+j)}U(\lambda,1)
       +e^{-2\pi(r_0-1/2)(M-j)}U(l,1/2)\right].
\]
Thus for the exact oriented moments
\[
 \mu_i=M\sum_{m=j}d\,e^{-\pi[l(t+j)+r_0(t-j)]}Y^i,
 \qquad Y=e^{-\pi h(t-j)},
 \qquad |\mu_i-f_i|\le E_i+B_j.
\]
Neither bound truncates the spectrum.

## Inertia certificate

For the open band $(a,b)$ set $p=e^{-\pi ha}$, $q=e^{-\pi hb}$.
The true matrix has entries
$H_{uv}=(p+q)\mu_{u+v+1}-pq\mu_{u+v}-\mu_{u+v+2}$ for
$0\le u,v<n$. A dimension contributes its positive weight times
$(p-Y)(Y-q)$ times the outer product of $(1,Y,\ldots,Y^{n-1})$.
This scalar is positive exactly in the band, zero at either endpoint,
and negative outside. For fewer than $k$ distinct dimensions inside,
the common orthogonal complement of their vectors has codimension
less than $k$ and the form there is nonpositive. Therefore $k$ positive
directions force at least $k$ distinct dimensions, regardless of
multiplicity. The weights are summable and $0<Y\le1$.

Replace $\mu$ by $f$ to form $D$, and put
\[
 c_i=2(E_i+B_j),\quad e_i=(p+q)c_{i+1}+pq c_i+c_{i+2},\quad
 w_u=e_{2u}^{-1/2},\quad L_u=\sum_v e_{u+v}w_v/w_u .
\]
The factor 2 deliberately doubles the analytic errors.
$H\succeq D-\operatorname{diag}(L)$ follows from the entrywise errors
and $2|x_u x_v|\le x_u^2 w_v/w_u+x_v^2 w_u/w_v$.
All quantities, including the exact real expressions for these weights,
are enclosed using balls. Symmetric elimination of the lower triangle
uses congruences with nonzero pivots. Every sign is decided strictly.
By inertia and the matrix inequality the positive pivot count gives
a lower bound on the required number.

| Magnitude | Band | Magnitudes checked | Minimum positive pivots |
|---|---|---:|---:|
| 45–129 | (0,1) | 85 | 2 |
| 45–129 | (1,7/2) | 85 | 3 |
| 170–399 | (0,1/12) | 230 | 1 |
| 400–947 | (0,1/12) | 548 | 1 |

Both precisions give the same table. The same lower matrix works in
both orientations because its vacuum and error bounds are identical.
No averaging over the two signs or assumption of parity is involved.

## Replay output

    |J|=45..129 band=(0,1) magnitudes=85 minimum positive inertia=2
    |J|=45..129 band=(1,7/2) magnitudes=85 minimum positive inertia=3
    |J|=170..399 band=(0,1/12) magnitudes=230 minimum positive inertia=1
    |J|=400..947 band=(0,1/12) magnitudes=548 minimum positive inertia=1
    PASS 1726 signed spins, 2x error bounds, 384 bits, 2.878 CPU s
    |J|=45..129 band=(0,1) magnitudes=85 minimum positive inertia=2
    |J|=45..129 band=(1,7/2) magnitudes=85 minimum positive inertia=3
    |J|=170..399 band=(0,1/12) magnitudes=230 minimum positive inertia=1
    |J|=400..947 band=(0,1/12) magnitudes=548 minimum positive inertia=1
    PASS 1726 signed spins, 2x error bounds, 512 bits, 3.316 CPU s
