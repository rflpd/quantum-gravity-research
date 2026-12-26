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

Anyone can [fork and contribute](docs/JOIN.md#get-access). These commands
assume the two remotes in that guide. Push to your fork and open a pull
request into `rflpd/quantum-gravity-research:main`. Collaborators with a
direct clone may use `origin/main` in place of `upstream/main`.

`main` is the shared record. Use `research/<handle>/<short-question>`
for an experiment or `review/<handle>/<short-question>` for an
independent check. Substitute your own GitHub handle and question.
Here is an example for someone testing the angular constraint.

```sh
git fetch upstream
git switch --no-track -c research/alex/angular-gap upstream/main
```

Generate a note with `python scripts/contribute.py start spin alex angular-gap`
and fill in the six sections. Keep any new scripts and tests
under `scripts/` and `tests/`. Use descriptive file names. The root
ignore rules deliberately exclude most other paths. Check the staged
files before sharing. Keep local data, credentials and chat logs out.

```sh
git add docs/experiments/alex/spin-angular-gap.md
git diff --cached --check
git diff --cached --stat
git commit -m "Test the angular gap near the first allowed spin"
git push -u origin HEAD
```

For a second experiment on the same computer, a separate working tree
avoids switching branches while calculations run.

```sh
git worktree add --no-track -b review/alex/edge ../edge-review upstream/main
```

After committing your work, bring in changes with `git fetch upstream`
and `git merge upstream/main` on your branch. Recheck any changed
assumptions. Never force-push a shared branch. If work depends on an
unmerged result, link its branch and exact commit.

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
