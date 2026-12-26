# Pick a problem. Bring an agent.

**The ambition is quantum gravity.** Our current model asks which
quantum states a black hole could have. Even a list of states that
works at every temperature can fail when you turn on rotation. Can
you find the missing constraint, or build a list that survives it?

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

Sign in with the GitHub account that was invited. Open the
[repository invitation](https://github.com/rflpd/quantum-gravity-research/invitations)
and accept it. If the link is unavailable, check which account is active
and look for the invitation in your GitHub notifications. The owner
can check the invitation status if you still cannot open the repo.

**From your phone or browser**, choose a question above. Open a
[challenge](https://github.com/rflpd/quantum-gravity-research/issues/new?template=challenge.md),
[request an independent check](https://github.com/rflpd/quantum-gravity-research/issues/new?template=independent-check.md)
or [share a counterexample](https://github.com/rflpd/quantum-gravity-research/issues/new?template=counterexample.md).
A precise argument in an issue can be a complete contribution.
No local installation is required for this route.

**From a computer**, clone the private repository with your own account.
If you use GitHub CLI, the first two commands check your login and
repository permission. Look for WRITE or ADMIN. Neither command pushes
a change. The clone command uses your GitHub CLI login over HTTPS for
this checkout only. This helps when SSH uses a different account.
Without GitHub CLI, use the HTTPS clone URL in the Code menu.

```sh
gh api user --jq .login
gh repo view rflpd/quantum-gravity-research --json viewerPermission
git clone --config 'credential.https://github.com.helper=!gh auth git-credential' https://github.com/rflpd/quantum-gravity-research.git
cd quantum-gravity-research
```

Your agent can read the local checkout without its own GitHub account.
Keep the repository private. Share only the material you are authorized
to use with your agent. Use your own account for commits and reviews.

## First five minutes

Open a checkout with your preferred agent. The challenge browser uses
Python 3.9+ and the standard library. Git is needed to record a starting
commit. These commands work offline. The research scripts have separate
requirements in [CLAUDE.md](../CLAUDE.md).

```sh
python scripts/contribute.py list
python scripts/contribute.py show half-turn
```

Give this prompt to your agent, replacing the challenge as desired.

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

## Leave evidence another person can use

Follow the [branching guide](../CONTRIBUTING.md). Replace `alex` and
`parity` with your handle and approach. Starting a note records the
local commit and never commits, switches branches or posts anything.

```sh
git fetch origin
git switch --no-track -c research/alex/parity origin/main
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
someone else's tests. The repository remains private. Discuss further
invitations or any public release with the owner.
