# Pick a problem. Bring an agent.

**The ambition is quantum gravity.** Our current model asks which
quantum states a black hole could have. Even a list of states that
works at every temperature can fail when you turn on rotation. Can
you find the missing constraint, or build a list that survives it?

[See who's working on what](WORK_QUEUE.md) or
[open an investigation](https://github.com/rflpd/quantum-gravity-research/issues/new?template=investigation.md).
Parallel approaches are welcome. For a blind review, start with just the
neutral brief and the agreed inputs. Skip the board until you record a verdict.

| Challenge | Good fit | A contribution worth sharing |
| --- | --- | --- |
| [Spin allocation](challenges/spin.md) | Construction | A way to assign spins that survives an unseen angle |
| [Universal exclusion](challenges/exclusion.md) | Optimization | A sign certificate for every allowed energy and spin |
| [Half-turn](challenges/half-turn.md) | Mathematical physics | A parity bound that rules out an entire class of assignments |
| [Moving boundaries](challenges/limits.md) | Analysis | An independent proof or one escaping sequence |
| [Numerical challenge](challenges/thermal.md) | Scientific computing | A different calculation of the sign in the dangerous interval |
| [Black-hole entropy](challenges/entropy.md) | Statistical mechanics | Compare equal-width bands at finite spin |
| [Entanglement](challenges/entanglement.md) | Quantum information | Separate states with identical local data |
| [String scattering](challenges/strings.md) | String theory | A consistency test that resolves a continuum ambiguity |
| [Emergent geometry](challenges/geometry.md) | Gravitation | Distinguish two laws with the same background |
| [Ringdown](challenges/ringdown.md) | Signal processing | A blinded injection test against false alarms |
| [Mercury](challenges/mercury.md) | Orbital dynamics | Tell a gravity correction from tracking errors |
| [Wildcard](challenges/wildcard.md) | Theory or literature | A physical assumption we ought to change, with a discriminating test |

These are starting points. Add a new idea through [Issues](https://github.com/rflpd/quantum-gravity-research/issues).
Look at [current branches](https://github.com/rflpd/quantum-gravity-research/branches)
and [open reviews](https://github.com/rflpd/quantum-gravity-research/pulls)
before committing substantial time. Independent attempts are welcome.
If two teams take the same question, consider using different methods.

## Get access

Reading is open to everyone. Sign in to GitHub to discuss, fork or
submit changes. No collaborator invitation is required.

**From your phone or browser**, choose a question above. Open a
[challenge](https://github.com/rflpd/quantum-gravity-research/issues/new?template=challenge.md),
[request an independent check](https://github.com/rflpd/quantum-gravity-research/issues/new?template=independent-check.md)
or [share a counterexample](https://github.com/rflpd/quantum-gravity-research/issues/new?template=counterexample.md).
A precise argument in an issue can be a complete contribution.
No local installation is required for this route.

**From a computer**, [fork the repository](https://github.com/rflpd/quantum-gravity-research/fork).
Clone your fork using your GitHub handle in place of YOUR-HANDLE.
The remote named `origin` is your fork. The shared project is `upstream`.

```sh
git clone https://github.com/YOUR-HANDLE/quantum-gravity-research.git
cd quantum-gravity-research
git remote add upstream https://github.com/rflpd/quantum-gravity-research.git
git fetch upstream
```

You can also read and run the examples without a GitHub account.
For read-only use, clone the upstream URL directly. A local agent
does not need GitHub access to work in your checkout. Inspect its
changes before publishing them and keep private inputs local.

If several people are testing one claim, [combine reports](EVIDENCE.md)
and request human review on a single synthesis PR.

## First five minutes

Open a checkout with your preferred agent. The challenge browser uses
Python 3.9+ and the standard library. Git is needed to record a starting
commit. These commands work offline. The research scripts have separate
requirements in [CLAUDE.md](../CLAUDE.md).

```sh
python scripts/contribute.py list
python scripts/contribute.py show half-turn
```

You set your own agent budget. Pick a measurable limit and a stop
condition before starting a loop. Include all parallel agents. Keep
these settings local. The owner's Codex meter is specific to that account.

Give this prompt to your agent, replacing the challenge and limit as desired.

> Use at most 30 minutes of local computation in total. Stop earlier
> if you find a counterexample or need a new premise. Save a checkpoint
> with evidence and unresolved questions. Keep everything local.
>
> Read the project instructions and docs/challenges/half-turn.md. Before
> calculating, explain what could prove our idea wrong. Offer two genuinely
> different approaches and tell me which assumption separates them. Take
> my objections seriously. Preserve the first failure as well as the best
> evidence. Work locally, respect the applicable limits and ask before
> sharing anything. Keep the distinction between a spectrum, a CFT,
> a gravity dual and evidence for nature.

For an isolated check, give a fresh reviewer only the single neutral
brief, required operating instructions and permitted inputs. Avoid
loading the project handoff, automatic agent context that contains the
answer, older PRs or other verdicts. If that is impossible, describe the
exposure and call the check a replication. The structured export
`python scripts/contribute.py list --json` includes **every** brief.

## Pick a guide for your agent

Each guide is plain Markdown. Give your agent the one relevant to
the decision. You can read it directly without installing anything.
For an isolated review use only the material allowed in the brief.

| Decision | Guide |
| --- | --- |
| How can we turn a conjecture into a precise lemma? | [Lean proof discovery](skills/lean-proof-discovery/SKILL.md) |
| Where can we find an existing theorem? | [Lean Mathlib](skills/lean-mathlib/SKILL.md) |
| What did Lean actually verify? | [Lean proof review](skills/lean-proof-review/SKILL.md) · [Worked example](../formal/README.md) |
| Which proposed test could change our conclusion? | [Research triage](skills/physics-research-triage/SKILL.md) |
| Could a different construction escape the obstruction? | [Construction design](skills/physics-construction-design/SKILL.md) |
| Does the claimed sign hold everywhere? | [Certificate review](skills/physics-certificate-review/SKILL.md) |
| Does the infinite limit preserve the equations? | [Spectrum verification](skills/infinite-spectrum-verification/SKILL.md) |
| What would the result imply about gravity? | [Physical interpretation](skills/quantum-gravity-correspondence/SKILL.md) |
| Should we continue or redirect this line of work? | [Programme management](skills/research-programme-management/SKILL.md) |

For optional Codex discovery on a trusted local checkout, run this
from the repository root in a shell with symbolic link support.
It leaves existing entries alone. Links follow changes in this checkout,
so use a separate directory for untrusted branches and isolated reviews.

```sh
mkdir -p .agents/skills
for guide in docs/skills/*/SKILL.md; do
  folder=${guide%/SKILL.md}
  link=.agents/skills/${folder##*/}
  if [ -f "$guide" ] && [ ! -e "$link" ] && [ ! -L "$link" ]; then
    ln -s "../../$folder" "$link"
  fi
done
```

## Leave evidence another person can use

Follow the [pull and push guide](../CONTRIBUTING.md#coordinate-pulls-and-pushes)
to sync, publish and hand off your branch. Replace `alex` and
`parity` with your handle and approach. Starting a note records the
local commit and never commits, switches branches or posts anything.

```sh
git fetch upstream
git switch --no-track -c research/alex/parity upstream/main
python scripts/contribute.py start half-turn alex parity
python scripts/contribute.py check docs/experiments/alex/half-turn-parity.md
```

If someone else is already exploring parity, try another conjecture or
a genuinely independent review on a separate branch. Substitute your
own handle in both the branch and the note path.

The last command flags empty sections until you replace the placeholders.
It checks only the note structure. A concise counterexample in a PR is
equally welcome. If you use a different input commit or uncommitted data,
record that explicitly. Read any code you intend to run from a contribution.
Never share credentials, private chats or access to another person's account.

For a challenge on an unmerged branch, fetch it explicitly and branch
from its exact commit. If two results depend on each other, link them.
A reviewer should say what evidence would reverse the verdict. Resolve
differences by reducing them to one equation, input or counterexample.

## What success looks like

A new person and their agent independently reproduce a claim, find
where it breaks or change a research decision without needing the
founder's chat history. Record that change and the contributor's chosen
credit in the decision log when integrating. Credit the person who
found the failure as well as the person who fixed it. Mention model
and tool assistance separately. Keep authorship decisions with people.

We track useful corrections, independent checks and newly answerable
questions. There are no points for token volume, commits or passing
someone else's tests.
