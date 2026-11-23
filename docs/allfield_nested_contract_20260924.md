# Nested first-gradient integration contract

Complete selected PD.deltaD weighted proper-time integration, preserving both
gradient slots. Use the same F scales1e-6,1 and closed D/deltaD fixture as
the extraction test. Before production, projected scalar evaluation must
match full-matrix PD.deltaD at t=.7, order16, within1e-40 relative.

50-digit arithmetic; t panels[0,.01,.1,1,5,20,60]; frequency-dependent u
panels from the retained kernel. Separate order comparisons (t,u)=(16,24),
(24,16),(24,24); tail60..90 at(24,24). Eight independent tasks,8 process
workers and one native thread each. 100GiB disk reserve,1MiB output ceiling,
no new downloads/installations/deletions. Preserve failures without retuning.

Require separate t/u changes<1e-7 relative, tail fraction<1e-18, imaginary
fraction<1e-35, denominator max(|fine|,1e-40). Weak-scale integral must agree
with -D.deltaD/90 within1e-8 relative. This is a scalar response, not the
whole P tensor or full current. Finite tail and quadrature checks are empirical,
not rigorous infinite-tail, physical-truncation or EFT bounds. Store panel
values, source/contract hashes and decisions; refuse overwrite.
