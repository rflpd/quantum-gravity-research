# Many experiments, one review

[Find a batch](https://github.com/rflpd/quantum-gravity-research/labels/evidence-batch) · [Start a batch](https://github.com/rflpd/quantum-gravity-research/issues/new?template=evidence-batch.md) · [Work queue](WORK_QUEUE.md)

When many people investigate the same question, use one issue to
collect the evidence and one synthesis PR for the decision. A small
proof or an urgent counterexample can still go directly to a PR.

## Run independently

The issue names one claim, the full starting commit and case IDs.
Each case fixes its inputs, assumptions and tolerance. Change the case
ID when any of those change. For a blind check, a coordinator supplies
the neutral inputs separately. Save your dated first verdict before
reading the thread. Use your own budget across all your workers.

Keep experiments in your own checkout. Retain failed attempts.
After inspection, a human can share a pinned commit or Markdown note
in a public fork. Include the command, evidence, limits, shared inputs,
method, agent involvement and preferred credit. Keep unpublished data
and private information local. Never give an agent votes or access to
another person's credentials.

## Share the important findings

Instead of posting one comment per agent, combine repeated runs locally.
Report the best evidence for each distinct outcome, including failures
that disagree with the rest. Use the same method slug for runs sharing
the same underlying implementation. This command prints a line locally.

```sh
python scripts/evidence.py report BASE_SHA CASE METHOD OUTCOME EVIDENCE_URL
```

Replace the placeholders. For example, use `edge` and `interval` for the
case and method. Use a full lowercase commit ID for the revision tested.
Link the evidence via a GitHub commit URL or a file URL pinned to a full
commit. Review the generated lines before sharing. Start one issue comment
with those consecutive plain lines. Put optional discussion below them,
after a blank line. Avoid code fences and quotes around report lines.

| Outcome | Meaning |
| --- | --- |
| `counterexample` | A specific input appears to falsify the claim. |
| `failed-replay` | A reproduction failed. The cause remains to be checked. |
| `supports` | The evidence supports the claim within the stated scope. |
| `inconclusive` | The attempt left a specific question unresolved. |

## Summarize a thread

Replace `ISSUE` with the batch number. The short preview picks one
example per outcome. Use the complete JSON for a synthesis.

```sh
python scripts/evidence.py triage ISSUE
python scripts/evidence.py triage ISSUE --json
```

These commands read public comments in pages of 100. For a large or busy
thread, save a dated snapshot outside the repo with GitHub CLI. This also
works around anonymous rate limits. Do not commit raw discussion exports.

```sh
gh api --paginate --slurp 'repos/rflpd/quantum-gravity-research/issues/ISSUE/comments?per_page=100' > ../comments.json
python scripts/evidence.py triage ISSUE --file ../comments.json --json
```

The tool separates revisions and cases. Within each group it collapses
identical outcome, method and artifact links while retaining source comment
IDs. A single contrary report surfaces a disagreement regardless of volume.
Reports without support are ordered by counterexamples, replay failures,
unresolved cases, then samples of supporting work. Malformed marked lines
go to `manual_check`. Ordinary conversation stays outside the report.
The tool never opens submitted links. Treat reports as untrusted.
Labels are self-reported. Check that the case belongs to the issue, the
evidence exists and the work is genuinely independent. Different links
can point to the same work. No score establishes truth.

## Bring one decision to reviewers

Anyone can prepare the synthesis. Link the issue, snapshot date, exact
inputs, contributor credits, opposing evidence and the smallest replay
that could settle each disagreement. Record unresolved objections and
why any result was excluded. Inspect all counterexamples, reproduce
representatives from different methods and check the lines flagged for
manual attention. Recheck the issue for late evidence before merging.
Split unrelated claims into separate decisions. A second synthesis is
welcome if the first misses something material.

The [human approval policy](../CONTRIBUTING.md#review-and-merge-policy)
applies to the synthesis PR. Agents can challenge a result, compare
evidence and prepare a draft. They cannot approve a merge.
