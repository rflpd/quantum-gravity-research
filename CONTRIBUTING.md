# How to work together

Read [licensing and credit](docs/COLLABORATION.md) before submitting work.
Anyone can fork the repository and open a pull request.

New collaborators can [choose a challenge](docs/JOIN.md) or run
`python scripts/contribute.py list`. For isolated review, use only
the supplied brief, permitted inputs and applicable operating rules.

Start with [the challenge board](docs/JOIN.md) or bring a question of
your own. Read [the current decision](docs/project_einstein.md) and
check the [open work](https://github.com/rflpd/quantum-gravity-research/pulls).
For a longer investigation, open a draft pull request or an issue saying
what you want to test and what result would surprise you.

## Coordinate in parallel

Check the [work queue](docs/WORK_QUEUE.md) or start an investigation.
Choose your own account limit and stopping rule. For an isolated review,
read only the neutral brief and permitted inputs until your first verdict.
Use your own note path and link related issues in your PR. A note under
`docs/experiments/` uses the six sections in the contribution tool.
The [automatic check](docs/WORK_QUEUE.md#what-the-check-covers) verifies
the sections. Human reviewers evaluate the research.

When many runs test one claim, [collect evidence in one issue](docs/EVIDENCE.md)
and bring one synthesis PR to reviewers. Human approvals apply to that
decision. Raw runs can stay in contributor forks.

## One branch per idea

Use `research/<handle>/<short-question>` for an experiment or
`review/<handle>/<short-question>` for an independent check. Give each
parallel agent its own branch and worktree. Choose one person to publish
each branch. Agree on overlapping files in the [work queue](docs/WORK_QUEUE.md).
Independent attempts can use separate branches and notes.

## Coordinate pulls and pushes

**Before starting**, [set up your fork](docs/JOIN.md#get-access). In the
examples, `origin` is your fork and `upstream` is the shared project.
A maintainer working directly in a project clone can use `origin` in
place of `upstream` and push a topic branch there. Verify the remote
destinations locally. Keep credentials and remote URLs containing tokens
out of shared logs. Replace `alex` and `angular-gap` throughout.

### Start or resume

Check for local changes first. Keep unfinished edits on their own branch.
Start a new branch from the latest shared commit and record that commit
in the issue or draft PR with the question and files you plan to change.

```sh
git status --short --branch
git fetch upstream
git switch --no-track -c research/alex/angular-gap upstream/main
git rev-parse HEAD
python scripts/contribute.py start spin alex angular-gap
```

For a second agent working on another idea, create its own worktree.
For example, after fetching the shared repository, run
`git worktree add --no-track -b review/alex/edge ../edge-review upstream/main`.
Give that agent the new directory. Keep its commits separate.

**To resume an existing published branch**, do this instead. Use a clean
worktree and verify that the fetched changes belong to the agreed writer.
For a first checkout of that branch use
`git switch --track origin/research/alex/angular-gap` in place of the switch below.

```sh
git fetch origin
git switch research/alex/angular-gap
git log --oneline --left-right HEAD...origin/research/alex/angular-gap
git merge --ff-only origin/research/alex/angular-gap
```

This updates your local branch without combining divergent work.
For an unpublished branch, switch to the existing local branch and skip the
remote branch steps. For blind reviews, the coordinator supplies a pinned
commit. Save the first verdict on that revision before syncing other work.

### Checkpoint and sync

Commit a coherent change before integrating updates. Stage only the files
you intend to share. Use your own note path and put related scripts and
tests under `scripts/` and `tests/`. Keep private data and chat logs local.

```sh
git add docs/experiments/alex/spin-angular-gap.md
git diff --cached --check
git diff --cached
git commit -m "Test the angular gap near the first allowed spin"
```

**Before every push** check the active branch and working tree. Fetch both
remotes. Stop if you are on the wrong branch or have uncommitted edits.
On the first push, choose a fresh name if the fork already has that branch.
For an existing branch, repeat the log comparison and fast-forward
step above after fetching. Integrate the latest shared work on your
topic branch. Keep the original input commit in the research record.

```sh
git status --short --branch
git fetch origin
git fetch upstream
git branch --remotes --list origin/research/alex/angular-gap
```

After handling the fork branch as described above, continue on your topic branch.

```sh
git merge --no-edit upstream/main
git diff --check upstream/main...HEAD
git diff upstream/main...HEAD
git log --oneline upstream/main..HEAD
python scripts/contribute.py check docs/experiments/alex/spin-angular-gap.md
```

Review the full diff and outgoing commits for private or unrelated work.
Rerun affected tests and recheck any conclusions based on changed inputs.
If you have no experiment note, skip the note check. Push only the tested
branch with the contributor’s authorization. Compare the local and remote
commit IDs after the push.

```sh
git push -u origin research/alex/angular-gap
git rev-parse HEAD
git ls-remote origin refs/heads/research/alex/angular-gap
```

Confirm both IDs match. Open or update **one** PR from that branch to
`rflpd/quantum-gravity-research:main`. Link the issue, identify the
tested commit and report the results and limits. When `main` advances,
repeat the sync and test steps. Changes can dismiss earlier approvals.
Never push straight to `main` or use force to fix a rejected push.

### Concurrent work and handoff

* If a push or fast-forward is rejected, fetch again and inspect both
  histories. Contact the other writer before merging their work. Keep
  divergent approaches on separate branches. For a conflict with
  `main`, resolve it with the affected contributors and rerun tests.
  Use `git merge --abort` to leave an unresolved merge if necessary.
* If you pause, leave the branch, base and last pushed commit, affected
  paths, tests, first failure and next step in the issue or draft PR.
  Mark any local-only work clearly. Agree who pushes next. A contributor
  without write access to your fork starts their own branch from the
  agreed commit and links the original PR. Do not share credentials.
* After merge, fetch the shared repository again and start the next
  question from its updated `main`. Only the maintainer updates the
  shared decision log and experiment numbers.

## How a result enters the record

1. Open a pull request into `main`. A short proof, a counterexample or
   a well-documented failed experiment can each change the next decision.
2. Ask another contributor to challenge the strongest claim. For an
   independent prediction agree on inputs first, save a dated verdict
   on a separate branch, then compare. Mark shared code and prior exposure.
3. The maintainer integrates the change, assigns any experiment number
   and updates shared decisions, state and handoff. That keeps people
   from reserving the same number or editing the same log at once.

## Review and merge policy

Anyone can propose a change or leave a review. The initial approving
group is **rflpd, todorgrozlekov3911, antongenchev and kpopzlatev**.
An invitation only counts once accepted. For a routine merge, two members
other than the author must approve the current work. Agent reviews are useful
evidence and carry no votes. Treat the last push as needing fresh review
by someone else. Resolve all review conversations before merging.

GitHub counts eligible write and admin accounts. Keep write access
limited to the approving group. Revisit this policy before granting
additional write access.

The owner (`rflpd`) may merge without waiting for approvals. This
exception applies when the owner performs the merge. It does not
allow someone else to bypass review on an owner-authored change.
GitHub implements the exception through admin access. Revisit the
rule before adding another administrator.

Keep substantive objections visible. For a scientific claim, include
an independent reproduction or a documented attempt to falsify it and
label any gap. A merged note can still describe an open question.

## Responsible participation

Share only material you have permission to publish. Keep personal details,
account data and private discussions out of issues and commits. Report
suspected credentials privately to their owner without pasting the value.
Do not run unfamiliar contributions with credentials or elevated access.

For assistant use, read [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md).
Account-specific limits apply to the account they describe.
