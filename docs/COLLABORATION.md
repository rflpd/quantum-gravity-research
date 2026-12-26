# Contributing research to Project Einstein

Anyone can study the work, propose a correction or try a different approach.
[Choose a problem](JOIN.md), open an issue with a precise question, or
fork the repository, make a topic branch and submit a pull request.
A minimal counterexample or a documented failed experiment is welcome.

## What to include

1. State the claim, assumptions, scope and what could disprove it.
2. Give a reproducible argument or commands with the input commit, software
   versions, precision, cutoffs, expected output and approximate cost.
3. Identify what you wrote and any external sources. Submit original work
   under the applicable [project license](../LICENSE.md). Confirm you have
   authority to do so, including any relevant employer permissions.
4. Explain how an agent helped, which steps a person checked, and what
   evidence a reviewer can inspect. The submitting human takes responsibility.
   Keep credentials, private inputs and chat histories out of the repository.
5. State how you wish to be credited. A GitHub handle is fine. Do not
   publish someone else's personal details without their agreement.

## Reproducibility and review

Anyone can challenge a result. For scientific work, aim for one reviewer to
reproduce the result and another to challenge its assumptions. Preserve a
first verdict before revealing expected answers when practical. Disclose
shared inputs, code and prior exposure. Record disagreements and what
would resolve them. Never give untrusted code access to credentials.

Label the evidence in the result itself. A numerical observation, conditional
proof, replication and experimental measurement answer different questions.
A merge records the work. It does not establish scientific validity.
Follow the [branch and review process](../CONTRIBUTING.md). Two eligible
human approvals are required for routine merges to `main`.

## Data and existing work

For each collection record the provider, persistent identifier or URL,
version, retrieval date, checksum, transformations, attribution and terms
for both source and output. If permission to redistribute is unclear, share
retrieval instructions instead of the material. Keep existing notices.
Use [SPDX identifiers](https://spdx.org/licenses/) in new files or sidecars
when the default [REUSE mapping](../REUSE.toml) does not apply.
For exceptions, update the mapping and the license guide in the same PR.

## Credit and citation

Retain the contributor's chosen credit and role in the research note.
Use [CRediT](https://credit.niso.org/) roles such as conceptualization,
software, formal analysis, validation and writing. Credit a correction or
failed replication as carefully as an original idea. Record agent assistance
separately. Discuss paper authorship and order with the people involved
before submission. Neither commit counts nor repository permissions decide
authorship.

Use [CITATION.cff](../CITATION.cff) for the project, plus a permanent link
to the exact revision of each result. Cite the original sources and use
the authors' recommended citation for each external dataset or publication.
