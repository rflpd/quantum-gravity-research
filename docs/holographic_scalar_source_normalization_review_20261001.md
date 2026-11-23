# Scalar source normalization review, 2026-10-01

Not ready for reuse without review. [PDF-confirmed](https://arxiv.org/pdf/2107.07516v3#page=7) internal mismatch: [(1.3), L274](/home/rfl/jwst/data/derived/holographic-citation-audit-v1/2107.07516v3.txt:274) has \(24h^2-2\delta h\); [(2.31)/(2.33)/(2.37), L646](/home/rfl/jwst/data/derived/holographic-citation-audit-v1/2107.07516v3.txt:646) imply \(24h^2-4\delta h\). [(2.22), L534](/home/rfl/jwst/data/derived/holographic-citation-audit-v1/2107.07516v3.txt:534) fixes the chiral convention.

Inferred normalization issue: [(2.21), L524](/home/rfl/jwst/data/derived/holographic-citation-audit-v1/2107.07516v3.txt:524) and [(2.24), L572](/home/rfl/jwst/data/derived/holographic-citation-audit-v1/2107.07516v3.txt:572) imply half [(2.32), L664](/home/rfl/jwst/data/derived/holographic-citation-audit-v1/2107.07516v3.txt:664)'s amplitude correction, under additive normalization. A relative convention requires translating definitions.

[Scope, L726](/home/rfl/jwst/data/derived/holographic-citation-audit-v1/2107.07516v3.txt:726): leading small-interval boundary terms; bulk scalar entropy is deferred. Generalization remains unestablished. The [OPE extraction](https://arxiv.org/pdf/2107.07516v3#page=13) is not independently verified here.

## Independent normalization derivation

Let \(s=\sin(\theta/2)\), and define

\[
F(\Delta)=s^{2\Delta}\frac{\Gamma(3/2)\Gamma(\Delta+1)}{\Gamma(\Delta+3/2)},
\qquad A(h)=\frac{\Gamma(3/2)\Gamma(4h+1)}{\Gamma(4h+3/2)}.
\]

For a unit-normalized scalar \(X\), two OPE insertions supply \(C_{OOX}^2\). Counting unordered replica pairs gives

\[
\sum_{i<j}f(i-j)=\frac n2\sum_{k=1}^{n-1}f(k).
\]

At leading exchange order the normalized replica correlator therefore contains

\[
R_n^{(X)}=\frac{C_{OOX}^2}{2}
\left(\sin\frac{\theta}{2n}\right)^{2\Delta_X}
n\sum_{k=1}^{n-1}\left(\sin\frac{\pi k}{n}\right)^{-2\Delta_X}.
\]

The identity prefactor equals one at \(n=1\); its derivative multiplies a vanishing replica sum. With the replica continuation assumed in (2.21), the sum is
\((n-1)\Gamma(3/2)\Gamma(\Delta_X+1)/\Gamma(\Delta_X+3/2)+O((n-1)^2)\).
In the full correlator \(R_n=1+R_n^{(X)}+\cdots\), this gives the exchange contribution to \(-\partial_n\log R_n|_1\):

\[
S_X=-\frac{C_{OOX}^2}{2}F(\Delta_X),\qquad
S_X^{(0)}=-A(h)s^{8h}.
\]

Set \(a=a_{0,0}\), \(C_{OOX}^2=2+a/c\), \(q=\gamma_{0,0}+4\delta h\), and \(\Delta_X=4h+q/c\). Taylor expansion gives

\[
B=2\log s+\psi(4h+1)-\psi(4h+3/2),\qquad
\delta S_X=-\frac{A(h)s^{8h}}{c}\left(qB+\frac a2\right).
\]

The \(4\delta h\) is also forced by differentiating the leading term with respect to \(h\): \(\partial_h F(4h)=4F(4h)B\). For \(\gamma_{0,0}=-24h^2\), this gives \((24h^2-4\delta h)B/c\). Redefining \(\delta\Delta_O=2\delta h\) changes this to \((24h^2-2\delta\Delta_O)B/c\), but would also change the identity term's coefficient from \(2\delta h/c\) to \(\delta\Delta_O/c\). It cannot repair only (1.3)'s bracket. Setting \(\delta h=0\) merely hides the discrepancy.

For \(D=\Delta\langle K\rangle-\Delta S\), this scalar exchange has the opposite sign: its amplitude correction is \(+aA(h)s^{8h}/(2c)\). A convention \(C^2=2(1+a_{\rm rel}/c)\) gives \(-a_{\rm rel}F/c\) in entropy, but requires \(a_{\rm rel}=a/2\).

If \(a=-96h^2\) is the additive scalar coefficient, the amplitude becomes \(+48h^2A(h)s^{8h}/c\) in entropy. This conditional result does not determine whether the coefficient extraction or its convention should instead change. Nor does differentiating a single exchange determine a full bulk entropy correction or justify extension to other states.
