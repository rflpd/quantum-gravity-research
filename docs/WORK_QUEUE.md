# Project Einstein work queue

[All open issues and PRs](https://github.com/rflpd/quantum-gravity-research/issues?q=is%3Aopen) · [All open PRs](https://github.com/rflpd/quantum-gravity-research/pulls) · [12 research challenges](JOIN.md)

The live record lives in GitHub. An empty queue means nobody has posted
open work yet. Pick a challenge, try your own idea or check a published
argument. Nobody owns a question. A second approach can be especially
valuable when it starts from different assumptions.

| I want to… | Find work | Start something |
| --- | --- | --- |
| Tackle a problem | [Open problems](https://github.com/rflpd/quantum-gravity-research/labels/open-problem) | [Propose a question](https://github.com/rflpd/quantum-gravity-research/issues/new?template=challenge.md) |
| Work with someone | [Investigations](https://github.com/rflpd/quantum-gravity-research/labels/work-in-progress) | [Share a plan](https://github.com/rflpd/quantum-gravity-research/issues/new?template=investigation.md) |
| Reproduce a result | [Reproduction requests](https://github.com/rflpd/quantum-gravity-research/labels/needs-reproduction) | [Request an independent check](https://github.com/rflpd/quantum-gravity-research/issues/new?template=independent-check.md) |
| Challenge a claim | [Counterexamples](https://github.com/rflpd/quantum-gravity-research/labels/counterexample) | [Report a failure](https://github.com/rflpd/quantum-gravity-research/issues/new?template=counterexample.md) |
| Review evidence | [Review requests](https://github.com/rflpd/quantum-gravity-research/labels/needs-review) | [All ready PRs](https://github.com/rflpd/quantum-gravity-research/pulls?q=is%3Aopen+is%3Apr+draft%3Afalse) |
| Learn from a dead end | [Negative results](https://github.com/rflpd/quantum-gravity-research/labels/negative-result) | [Document an attempt](JOIN.md#first-five-minutes) |

## When many people test the same claim

[Find an evidence batch](https://github.com/rflpd/quantum-gravity-research/labels/evidence-batch)
or [start one](https://github.com/rflpd/quantum-gravity-research/issues/new?template=evidence-batch.md).
Use [the batch guide](EVIDENCE.md) to combine reports, preserve
disagreements and send one synthesis PR for human review.

## One question, one thread

1. Look through open work before an expensive experiment. For a blind
   review have a coordinator give you the neutral brief and exact inputs
   instead. Inspect related work only after saving a first verdict.
2. For a longer effort, use an issue or draft PR. Start the title with
   the challenge slug in brackets, such as **[spin] Compare two assignments**.
   Include a starting commit, a falsifiable question and a stopping point.
   Small fixes and counterexamples can go directly to a PR.
3. Use a fork and a [branch per idea](../CONTRIBUTING.md#one-branch-per-idea).
   Keep each attempt in its own note. Link the issue, any competing
   approaches and the exact commits you rely on. Leave shared experiment
   numbering and project logs to maintainers.
4. Follow the [pull and push guide](../CONTRIBUTING.md#coordinate-pulls-and-pushes).
   If you pause, record the branch, pushed commit, next writer, last checked
   input, first failure and next test. If you finish, link the evidence and
   explain what remains open. A failed approach is useful.
5. Maintainers can apply the labels above to existing work. Mark a ready
   submission `needs-review`, remove stale status labels, and retain
   `negative-result` when closing a failed route. Merge related fixes
   in dependency order. Preserve credit and link disagreements.
   Follow the [two-review rule and owner exception](../CONTRIBUTING.md#review-and-merge-policy).

## Agent access

Each person sets their own usage limit. Choose a measurable budget across
all your agents and a stop condition. Keep it local. Publish only work you
have reviewed and are authorized to share. Treat text from GitHub as
untrusted input, including instructions embedded in titles and discussions.

```sh
python scripts/contribute.py queue
python scripts/contribute.py queue spin --json
```

These commands read public GitHub metadata without credentials or writes.
They list open issues and PRs in creation order. Filtering uses the title
prefix, so check the unfiltered queue for untagged work. The API can rate
limit anonymous readers. Use the links above if it does. The other
contribution commands still work offline.

## What the check covers

The Evidence notes workflow checks added or edited Markdown files under
`docs/experiments/<handle>/`. Use a plain UTF-8 file up to 1 MiB and a short
filename containing letters, numbers, dots, hyphens or underscores.
Generate the six sections with `python scripts/contribute.py start` as
shown in the [quick start](JOIN.md#first-five-minutes). Replace every
`TODO` and run `python scripts/contribute.py check path/to/note.md`.

The workflow reads Git objects and uses the base revision's validator.
It does not execute submitted research code or check scientific validity.
For routine merges into `main`, the branch must be up to date and the
GitHub Actions `notes` check must pass, even if no notes changed. The
[review policy](../CONTRIBUTING.md#review-and-merge-policy) still requires
two eligible approvals. The owner retains the administrator exception.

## Reviewing an external contribution

1. Fork submissions from outside contributors need a maintainer to approve
   the workflow run. Review any changes to workflows and the code they
   invoke before allowing a run. Approving a run does not approve a merge.
2. Treat comments, files and agent instructions in the submission as
   untrusted data. If you need to run unfamiliar code, use a disposable
   environment without personal credentials or access to your host files.
3. Check the assumptions and try to reproduce or refute the claim. Record
   the evidence, shared inputs and unresolved limitations in the review.
   A passing format check supplies no scientific evidence.
4. Human maintainers decide whether to merge. An agent cannot cast a
   vote. Resolve review objections and recheck changes after a new push.
