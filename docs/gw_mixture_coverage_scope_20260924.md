# Mixture expression coverage scope

No real-data fit or new acquisition. Before simulation:100,000 repeated
campaigns, seed20260924, four categorical designs. Nominal95% normal intervals
use1.959963984540054 standard deviations, no tuning or weight clipping.

1. Fixed2000 draws, two equally probable source types, target equal proposal,
   detection probability0.2 for both. Constant recovered ratios.
2. Fixed2000 draws, proposal(0.5,0.5), target(0.8,0.2), detection(0.2,0.8).
3. Same proposal/target/detection, but stop at500 accepted injections; acceptance
   probabilities(0.4,0.8). Detection is a subset of acceptance. Generated count
   follows500+negative_binomial(500,0.6). Accepted outcome categories are sampled
   independently from their conditional law. This is a synthetic stopping rule,
   not a claim that it reconstructs the actual LVK workflow.
4. Two disjoint fixed-count periods: generated counts(1000,2000), durations
   fractions(0.3,0.7), proposals(0.2,0.8)/(0.8,0.2), target(0.6,0.4), detection
   probabilities(0.2,0.8)/(0.7,0.3). Mixture weights=t_j*M/n_j, ratio=target/q_j.

Compare empirical variance with the Eq13 transcription's average expression.
Measure interval coverage, bias and count variation. Fixed-count designs also
have exact analytic variance and an all-generated/stratum sample-variance check.
For design2 additionally hold recovered count1000 fixed to isolate conditional
ratio fluctuations; label this separate from unconditional campaign coverage.
Replay identical output. Do not reinterpret failed coverage as new physics or a
published-analysis bug; applicability of the approximation is the question.
