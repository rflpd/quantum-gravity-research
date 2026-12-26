# First verdict on E99 arithmetic

Both strict inequalities are certified for the supplied R. R(4) < 3209.986 and the requested difference exceeds 222,992,521 everywhere on the closed interval.

Exposure before verdict was limited to the task and operating instructions, required quota guard and watcher, installed physics-certificate-review skill, and own arithmetic using Python and python-flint. No project evidence, history, other reviews, web, or agents consulted. This review concerns the stated arithmetic alone.

## Proof

Write F(y)=R(y)/sqrt(y), h=2/25 and q=exp(-11ph/4). All C_n are positive since
2(L^(2n)+D^(2n)) <= 2(L²+D²)^n = 2((A²+B²)/2)^n <= A^(2n)+B^(2n)
and zeta(2n)>1. The normalized squares L²/p² and D²/p² have sum 17 and product 4, so their nth power sum follows t_0=2, t_1=17, t_(n+1)=17t_n-4t_(n-1). This gives the coefficients in review.py after cancelling p^n.

Let U be the sum through n=100, dropping all exponentials. For z=21p/y, each power term is bounded above by M_n=4z^n(n-1)!/(2n)! since zeta(2n)<2 and zeta(2n+1)>1. The ratio M_(n+1)/M_n=zn/((2n+2)(2n+1)) < z/(4n). For y>=1.36 and n>=101 this is below one. Thus
U <= F <= V = U + M_101/(1-z/404) + 24r/(1-r), r=exp(-pi y),
using k²>=k. The first certificate uses 2V(4).

F is decreasing and log-convex. Each positive summand has convex logarithm, sums preserve log-convexity by Hölder, and the inequality passes to the convergent limit. Consequently log F(y+h)-log F(y) is nondecreasing by convexity. For each closed cell [x,w] with x=34/25+i h/128, w=x+h/128, i=0,...,127, the code verifies U(x+h)/V(x)-q>0. The exact difference is therefore
sqrt(y+h) F(y) [F(y+h)/F(y)-q] >= sqrt(x+h) U(w) [U(x+h)/V(x)-q].
The cells cover through 36/25 including both endpoints. A single cell over the entire range was too coarse. All 128 cell bounds pass the stronger threshold by strict 160-bit Arb comparisons. See replay.txt for the minimum bound. Replay review.py under Python with the supplied python-flint path and assertions enabled.
