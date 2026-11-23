# Final bounded stopping-rule control

Freeze before simulation: seed20260925,100000 repetitions each at acceptance
counts K=20,100,500. Two source types have proposal(0.5,0.5), target(0.8,0.2),
acceptance probabilities(0.4,0.8), and detection probabilities(0.2,0.8).
Detection is a subset of acceptance. All trial outcomes are independent.
Stop at K acceptances; accepted marks independent of waiting times. No mixture.

Validate inverse-binomial count correction and product variance against numerical
summation of the known stopping-time law, not only a second simulation. Report
normal95% coverage without tuning; include small-K failures. Then close this
toy branch and decide whether real campaign assumptions are established.
No downloads, package installation, physical fit, or real-data precision claim.
