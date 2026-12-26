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

## One branch per idea

`main` is the shared record. Use `research/<handle>/<short-question>`
for an experiment or `review/<handle>/<short-question>` for an
independent check. Substitute your own GitHub handle and question.
Here is an example for someone testing the angular constraint.

```sh
git fetch origin
git switch --no-track -c research/alex/angular-gap origin/main
```

Give the experiment its own note, for example
`docs/experiments/alex/angular-gap.md`. Keep any new scripts and tests
under `scripts/` and `tests/`. Use descriptive file names. The root
ignore rules deliberately exclude most other paths. Check the staged
files before sharing. Keep local data, credentials and chat logs out.

```sh
git add docs/experiments/alex/angular-gap.md
git diff --cached --check
git diff --cached --stat
git commit -m "Test the angular gap near the first allowed spin"
git push -u origin HEAD
```

For a second experiment on the same computer, a separate working tree
avoids switching branches while calculations run.

```sh
git worktree add --no-track -b review/alex/edge ../edge-review origin/main
```

After committing your work, bring in changes with `git fetch origin`
and `git merge origin/main` on your branch. Recheck any changed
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
   The maintainer can checkpoint work in progress on main with its
   review status explicit. A merge does not establish scientific validity.
4. Delete the topic branch after its evidence is merged. Keep rejected
   approaches discoverable with a brief reason and a condition for retrying.

This is a team convention. GitHub branch protection is a separate setting.
Private access is by invitation. When the team grows, give each newcomer
a question and a review partner. Keep a list of live questions in Issues
and link the relevant pull requests. Avoid assigning everyone to a single
shared feature branch. Discuss external sharing with the owner first.

For assistant use, follow [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md).
The Git commands illustrate the human workflow. They do not authorize an
assistant to publish work or contact other contributors.
