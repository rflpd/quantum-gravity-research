# Physics research operating instructions

New collaborators can [choose a challenge](docs/JOIN.md) or run
`python scripts/contribute.py list`. For isolated review, use only
the supplied brief, permitted inputs and applicable operating rules.

## Weekly allowance reserve — updated user instruction, 2026-11-23

The user explicitly changed the research stopping threshold to **10% of the
weekly usage allowance remaining**, replacing the previous 30% reserve and
35% stopping threshold. This applies to all physics research in this project,
including subagents, and overrides earlier instructions to keep going.
It concerns the weekly allowance, not context size, lifetime tokens, or credits.

- Run `python scripts/research_quota_guard.py` before research, before launching
  agents or another substantial batch, and at least every two minutes during
  active research. The command reads the account meter without making a model
  request. Do not spend an entire long turn between checks.
- During long derivations, run `python -u scripts/research_quota_watch.py`
  as a background tool session and inspect its results before further work.
  It reads the guard every45seconds and exits on pause/unknown; it does not
  itself stop agents or pause the goal. The calling agent must do that.
  Confirm the monitor is live, and stop it at the checkpoint. This supplements
  the mandatory pre-batch checks rather than authorizing work on stale data.
- Stop physics at **10% remaining or less**, as explicitly requested.
  There is no additional five percentage point buffer under this revised rule.
  Close research agents, save only the essential continuation state, then use
  `update_goal(status="paused")` and report the pause. Do not start another
  research calculation or review while closing out.
- If the meter is unavailable, invalid, or lacks an identifiable weekly window,
  stop launching research and report that the reserve cannot be verified.
  Never infer allowance from tokens used, elapsed time, or an old snapshot.
- Check the meter on every resumed run. A generic "resume" does not revoke
  this reserve; only an explicit change to the reserve does. Do not switch to
  purchased credits or another account to bypass it.
- This is an operational research rule, not an account-wide billing cap.
  Shared-account activity and delayed/rounded telemetry prevent an exact
  real-time guarantee. Keep batches short near the threshold.

The lead reads `AGENT_HANDOFF.md` and `docs/RESEARCH_STATE.md` for the research
checkpoint. An isolated referee observes the same quota rules and uses
only the neutral brief and permitted inputs until the first verdict.

## Choosing research work

For strategy reviews, costly new branches and claims of discovery, use
[physics-research-triage](docs/skills/physics-research-triage/SKILL.md)
and the short [decision record](docs/RESEARCH_DECISIONS.md). Keep the
current user request first. Separate implementation evidence from changes
to physical conclusions. Keep reviews bounded and preserve prior exposure.

For a bootstrap claim, use the
[certificate review skill](docs/skills/physics-certificate-review/SKILL.md).
Consult [review lessons](docs/REVIEW_LESSONS.md) as lead. Use a fresh
reviewer when delegated review is requested. Keep answer keys, optimizer
metadata and the review history out of the first brief.
