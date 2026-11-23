# Research Agents: Precedents And Lessons

Recorded: 2026-09-14. Purpose: inform this project's experiments, not advertise
an agent's capabilities. This is a targeted source review, not a systematic
survey of every public or private agent run.

## Has Comparable Work Been Attempted?

Yes. Gravity-Bench-v1 asks agents to infer hidden gravitational physics through
simulated observations, including deliberately modified force laws and limited
observation budgets. It supplies expert reference solutions. It is a controlled
discovery benchmark, not a new measurement of gravity in the real universe.
The authors identify poor observation planning and unjustified assumptions as
failure modes in their evaluated agents.
[Paper, v2 (2025)](https://arxiv.org/abs/2501.18411v2),
[authors' results](https://gravitybench.github.io/).

Stargazer evaluates iterative orbital model fitting on 120 radial-velocity tasks,
including 20 archival cases. Its authors report that good numerical fits often
fail to recover the intended physical parameters, and extra test-time compute
can prolong unproductive loops. Benchmark success requires multiple criteria;
failure does not mean an agent cannot perform any useful part of the workflow.
These results apply to the tested agents, budgets, tools and grading criteria.
[Paper, v2 (2026)](https://arxiv.org/abs/2604.15664v2),
[implementation and evaluated models](https://github.com/AIPS-UofT/Stargazer).

CMBEvolve/CosmoEvolve describe preliminary agentic cosmology workflows, including
quantitative code optimization and ACT DR6 analysis. This is a useful example of
bounded research workflows, but the authors' preliminary demonstrations do not
establish a final theory or independently replicated fundamental-physics discovery.
[Authors' paper (2026)](https://arxiv.org/abs/2605.14791).

## Astra And The Configuration Distinction

The local Codex configuration was inspected narrowly and contains
`model = "gpt-6-astra"` and `model_reasoning_effort = "xhigh"`.
OpenAI's official model page documents GPT-6 Astra and support for `xhigh`.
[Official model documentation](https://developers.openai.com/api/docs/models/gpt-6-astra).

The assistant initially mistook the user's "Astra xhigh" reference for a possible
astronomy-agent project. That interpretation was corrected. An astronomy project
named ASTRA is not the same thing as this configured OpenAI model. The config
file records requested local defaults; it is not an independently attested log
of the backend used for every historical response.

No published evaluation of this exact Astra/xhigh configuration on our specific
MESSENGER reduction was established by this review. Older model results do not
set Astra's capability ceiling. Conversely, a newer model name or greater
reasoning budget is not empirical evidence that our workflow can identify
new physics. Do not invent access to private runs or other users' conversations.

## Changes To Our Evaluation

The following are project decisions inferred from the sources, not results
already demonstrated locally:

1. Require recovery of known physical parameters, not only a lower residual RMS.
2. Test no-anomaly controls and injected effects after refitting nuisance parameters.
3. Evaluate equations on chronological arcs and observing groups not used for tuning.
4. Record units, clock conventions, coordinate origins and observing selection explicitly.
5. Stop or change strategy when a search repeats hypotheses without improving a
   declared validation metric. More tokens and more CPU threads alone are not progress.
6. Compare agent-assisted work to a conventional numerical baseline at the same
   data access and uncertainty assumptions; include independent review.
7. Call a test blinded only if the analyst genuinely lacks access to the hidden
   answer. A synthetic example whose parameters the same agent has inspected is
   a recovery check, not a blind discovery.

Our immediate positive evidence concerns measurement modelling: raw tracking
discontinuities and calibration artifacts have reproducible explanations.
We have not reproduced a full orbit fit or demonstrated held-out gravity
prediction. Those remain gates before a search for new forces or dilaton effects.

The core question for subsequent iterations is: **What independent observation
would distinguish our proposed explanation from GR plus known systematics?**
