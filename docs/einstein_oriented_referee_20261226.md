# Isolated first verdict

Verified exclusion of an empty positive-spin-one window under the assumptions supplied. The lower bound on total primary weight for J=+1 and 8 ≤ Δ < 8.25 is strictly greater than 560981058062066096.1946780. For integer multiplicities this requires at least **560981058062066097** primaries counted with multiplicity. Arbitrary positive real weights alone force presence and the weight bound. They do not bound the number of distinct dimensions beyond presence.

Standalone verifier in scripts/einstein_oriented_referee.py. Run from the repository root with assertions enabled.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$PWD/.venv-bootstrap/lib/python3.14/site-packages python scripts/einstein_oriented_referee.py
```

Only the supplied coefficients, two specified zero lists, quota checks, neutral brief and certificate skills were used as research inputs. No feedback, earlier solutions or review history.

## Crossing

Let β_L, β_R be chiral inverse temperatures with q_i=exp(−2πβ_i). Full S gives simultaneous inversion, continued to independent temperatures locally at 1. Thermal convergence bounds the differentiated sums by sums at slightly smaller temperatures. Multiplying each chiral factor by β_i^(1/4) η(iβ_i) preserves the inversion relation. Write β=(1+z)/(1−z) and multiply further by the even factor (1−z²)^(−1/4) on each side. With X=4π(h−21/8) this gives

    exp(−X/2) (1−z)^(−1/2) exp(−Xz/(1−z))
      = exp(−X/2) Σ_a L_a^(−1/2)(X) z^a.

Use Y=4π(hbar−21/8) for the right. All products with odd total index have vanishing signed sums weighted by exp(−2πt), by simultaneous z reversal. The vacuum factors (1−q_L)(1−q_R) insert four terms with h=l, hbar=r, l,r in {0,1}, sign (−1)^(l+r). Thus t=l+r−21/4 and J=l−r. No parity identification is made.

Here is an independent check of the angular sector. Set s=X+Y, H_m=s^m T_m((X−Y)/s). Expanding Re[(sqrt(X)+i sqrt(Y))^(2m)] gives H_m, including its orientation at odd m, as a polynomial identity. Harmonicity in the square roots gives D0 H_m=0 where D0 is the sum over u=X,Y of u ∂_u² + (1/2)∂_u. Subtract the Euler operator to form D. Direct product differentiation gives

    D(H_m f(s)) = H_m [s f'' + (2m+1−s) f' − m f].

For f=L_n^(2m), the eigenvalue is −(m+n). The product Laguerres above form a polynomial basis diagonalizing D with eigenvalues −(a+b), by their triangular leading terms and differential equations. Hence only a+b=m+n occur. Dividing by (4π)^m gives the requested angular normalization. The verifier multiplies by the supplied sign for each m, and evaluates the polynomial extension even at negative vacuum energies.

## Enclosures

Arb solves the common double-zero system in the first 2N columns for N prescribed roots. Each remaining column gives a null vector with last nonzero index 2N+k, using zero-based indices. Successive elimination at earlier simple nodes and normalization gives the unique requested combinations. The exceptional combination is the k=0 vector minus its value at 3 times the ordinary k=1 vector. Successful interval LU and nonzero normalization pivots certify existence and uniqueness. For interpolation the forward Laguerre recurrence uses t times slope equal to n L_n − (n+2m)L_(n−1). The combined polynomial uses a backward Clenshaw recurrence.

For each integer J from −15 through 15 the verifier checks [max(11/4,|J|),16], starting at 3 for J=+1. It recursively certifies positivity on [a,b] by positive coefficients of (1+y)^d p(a+(b−a)/(1+y)), including the leading and constant coefficients. This covers both endpoints. For t ≥ 16 use u=J/t across [−1,1]. Each group has its own exact square divisor by construction. After division, all coefficients in powers of t−16 are strictly positive polynomials on that angular interval by the same test. The low group has no divisor, so strict positivity remains even at roots of the other groups.

Write p(t)=P(t,+1) for the combined unweighted polynomial. On [11/4,3], p' is strictly positive, p(11/4) is negative and p(3) is positive. Thus exp(−2πt)p(t) is bounded below by exp(−2πg)p(g) throughout the target. The signed vacuum sum V is positive. Crossing implies 0 ≥ V + W exp(−2πg)p(g) for target primary weight W. The verifier encloses V/[−exp(−2πg)p(g)] strictly between consecutive integers.

## Standalone replay enclosures

Each line begins with elapsed process CPU seconds. Tail columns give group, degree after division, and total certified angular subintervals. The unique target zero also permits restricting the same lower bound to 8 ≤ Δ < 8.249923155355285.

    76.63 vacuum 0 0 [70807046539.6213118 +/- 4.56e-8]
    76.63 vacuum 1 0 [-8409613924.70018776 +/- 2.56e-9]
    76.63 vacuum 0 1 [-51074721612.5290154 +/- 4.69e-8]
    76.63 vacuum 1 1 [404632413.317936923 +/- 1.69e-10]
    76.64 V [11727343415.71004547293170 +/- 1.49e-15] p(g) [-0.66730041021352125759 +/- 3.92e-21] ratio [560981058062066096.1946781 +/- 4.39e-8] p(3) [0.000109456514214186 +/- 1.28e-19]
    76.64 tail 0 13 34
    76.7 tail 1 109 597
    76.8 tail 2 201 994
    83.19 finite total 227
    83.2 increasing 1
    83.2 lower bound 560981058062066097
    83.21 unique target zero in t [2.9999231553552843099 +/- 1.98e-20] [2.9999231553552845320 +/- 3.57e-20]
