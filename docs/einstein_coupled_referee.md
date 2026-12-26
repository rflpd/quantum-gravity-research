# Isolated interval check

Run `.venv-bootstrap/bin/python -I scripts/einstein_coupled_referee.py` from the workspace. The original verdict is reproduced below. The second run tightens the lower bound, uses 1152-bit Arb/Acb arithmetic, and checks the discrepancy by strict ball comparisons. Only the interval specified in the brief is tested. Q denotes the finite rule itself, with s=m+(1+z)/2 and w=v/2 for a standard Legendre node and weight (z,v) of order 77+m². There is no assumption that this rule accurately integrates any particular function.

Let C be the trace restricted to U−V=j at (l,r), including all multiplicities. Use M=32768 and −M/2<k≤M/2. Write θ=k/M, z=l−iθ, y=r+iθ. Average the real part of exp(−ipjθ)F(z,y). The direct vacuum has angular factors 1, exp(ipθ), exp(−ipθ), 1 with signed coefficients from the product. None survives. Each primary's phase before projection is exp(ipθ(U−V)). Orthogonality gives exactly C + H+ + H−, with H± the entire contribution at spins j±nM, n≥1. All are nonnegative. The convergent positive trace at (l,r) dominates absolutely and uniformly in θ.

Under crossing, let T be this real average with F replaced by W(1/z,1/y)/(√z √y). The code uses the principal roots separately. Terms at opposite θ are conjugates. The endpoint +1/2 occurs once, and only its real part enters. The two real parts of the inverse temperatures are at least l/(l²+1/4) and r/(r²+1/4), respectively, both greater than h=7/100. Hence the absolute transformed primary trace is uniformly dominated by P(h,h), including at the endpoints. The root factor has modulus at most 1/√(lr).

Set g=11/4, t=9/10. Positivity and the inclusive gap imply

    t exp(pg(1−t)) P(1,1) ≤ t F(t,t) = F(1/t,1/t) ≤ exp(pa/t)+P(1,1).

Thus B=exp(pa/t)/(t exp(pg(1−t))−1) bounds P(1,1) from above. For 0<b<1, crossing again gives F(b,b)≤G(b)=(exp(pa/b)+B)/b. It follows that

    |C + H+ + H− − T| ≤ E = G(h)/√(lr).

For u=3l/4 and v=r/2, the positive aliases require U≥j+M and the negative ones V≥M−j. Factoring the corresponding Boltzmann penalties from the entire sums gives

    H+ ≤ exp(−p(l−u)(j+M)) P(u,r)
       ≤ exp(−p(l−u)(j+M)) [exp((pa/2)(1/u+1))+B]/√u,
    H− ≤ exp(−p(r−v)(M−j)) P(l,v)
       ≤ exp(−p(r−v)(M−j)) G(l).

Here P(u,r)≤F(u,1)=F(1/u,1)/√u because r>1 and W(u,1)>0. Also v>l. These bounds use U,V≥0 and include both axes. All comparisons hold for the full positive sums. No cutoff in energy, integrality of multiplicities, or continuation from a finite spectrum is used.

The enclosures in replay.log give E/Q < 4.45e−93, H+/Q < 4.33e−183, H−/Q < 1e−280000. Substituting both bounds into the inequality yields

    −8.396168407 × 10^(−83) < C/Q − 1 < −8.396168405 × 10^(−83).

Even discarding both alias estimates and using only their nonnegativity, the upper endpoint excludes the proposed ±10^(−160). This says nothing about the source of the discrepancy or the existence of spectra without this interval.

## First verdict

Incompatible. For Q the specified positive finite sum and C the J=2047 contribution, C/Q - 1 < -8.39616e-83, already from the upper bound alone. The tolerance is 1e-160. This conditionally excludes the proposed interval, without an existence claim about the spectrum. No external evidence or feedback used. First calculation preserved in first.py and first.log with python-flint 0.9.0 at 896 bits.

M=32768. Average F(l-i theta,r+i theta) times exp(-2 pi i j theta) on theta=k/M reduced to [-1/2,1/2]. The direct vacuum has only frequencies 0,+1,-1, all orthogonal. Integer spins and absolute convergence make the result C plus nonnegative aliases. The transformed vacuum gives T in first.py. Both transformed real parts exceed h=.07 over the full grid. The remaining absolute error is at most F(h,h)/sqrt(l r) by positivity. Bound P(1,1) by B=exp(p a/t)/(t exp(p gap (1-t))-1) from diagonal crossing at t=.9, since P(t,t)>=exp(p gap (1-t))P(1,1), P(1/t,1/t)<=P(1,1). Then F(h,h)<=(exp(p a/h)+B)/h by crossing. The resulting error divided by Q is below 4.45e-93. Thus C<=T+error suffices. First lower bound is deliberately unused as the positive alias estimate there is very loose.
