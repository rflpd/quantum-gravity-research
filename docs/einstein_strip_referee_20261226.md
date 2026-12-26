**First verdict** — forced conditionally on the stated hypotheses, separately for each sign. No parity symmetry or existence of a theory inferred. No prior results consulted.

Run `python scripts/einstein_strip_referee.py` with mpmath. The interval certificate gives at least
28922998144915241172848205410299782205562466263450188197529526598310432126
primary copies per sign. The simpler `python scripts/einstein_strip_baseline.py` uses diagonal domination alone for the four auxiliary traces and gives more than 1.24945998880568e73 copies per sign.

Thermal convergence and nonnegative x=t+J,y=t-J give local normal convergence in both chiral right half planes. S continues from the conjugate slice by uniqueness (independent complexification of two real parameters). Stripping both etas gives N(L,R)=lower(L,R)+N(1/L,1/R)/sqrt(LR) with lower the inverse vacuum difference in the script. N sums exp(-pi(Lx+Ry)) with primary multiplicity. T gives integral spin. The vacuum product and its four terms agree. No other null subtraction enters under the support assumptions.

The same numeric bound U holds separately for both orientations of (.24,2.25) by diagonal domination, then induction. For b=1/R below B, f=(B-b)/(B-.24), the inverse kernel is bounded by the geometric mean with exponents f and 1-f of the (2.25,.24) and (B,B) kernels, since x>=0. Holder gives the trace bound in dual(). Exchange both roles for the other sign.

Subtract the four positively scaled auxiliary traces from the central trace. Its residual is bounded below by net. Each copy contributes W(1-F), where W is the central kernel and F the weighted kernel ratio. For J<=44 and J>=130 the script checks the full tails analytically. For each other integer spin the exterior follows from outward endpoint slopes of convex F. Interior tangents certify F+M/W>=1, so each counted copy contributes at most M. The positive residual divided by M gives the count. No claim of optimality.
