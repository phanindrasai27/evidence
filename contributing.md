# Contributing

One habit across every repository here: a result says what it measured, over what, and what it cannot see. This page is the menu of what each one is asking for now, and the path from reading an ask to opening a pull request. It carries no roadmap: if a repository has nothing open, it is not asking for that kind of help today.

**First time here, and twenty minutes to spare:** [undone #7](https://github.com/phanindrasai27/undone/issues/7) is one reverted commit, a lint that names the rule you broke, and your name in the corpus. It is the shortest real contribution in this family, and a maintainer answers before you write anything.

## Three steps

1. Read the issue and the document it links to. Every ask below names the command that tells you it is done.
2. Comment with one line on what you plan to do, before you write anything. It stops two people writing the same patch, and it is the only coordination this family uses.
3. Open the pull request. The repository's own checks run on it, and they are the commands you already ran.

If an issue carries `needs: owner`, a maintainer answers your comment before you start. Those are real asks that wait for a person. Do not begin until they answer.

## What to pick

| if you | take | done when |
| ------- | ---- | --------- |
| have twenty minutes and want your name on a dataset | [undone #7](https://github.com/phanindrasai27/undone/issues/7), one reverted commit as a fixture | `python3 corpus/verify.py --lint` passes and `fixture-guard` comments green on the pull request |
| have an evening and a note format that breaks | [trueline](https://github.com/phanindrasai27/trueline/issues), one fixture and one test | `make test` passes and the new fixture fails before your change |
| have an agent that once gave a fluent wrong answer | [precedent](https://github.com/phanindrasai27/precedent/issues), one case | the case replays with the verdict you expect, and `make test` passes |
| want to judge generated tests | [swarmtest](https://github.com/phanindrasai27/swarmtest/issues), a fixture project the planner must find | `python -m pytest` passes and `swarmtest plan` lists exactly the functions you added |
| read codebases by asking questions | [github-talker](https://github.com/phanindrasai27/github-talker/issues), one retrieval case | `npm test` passes and the case fails before your change |
| disagree with a health claim | [cadence](https://github.com/phanindrasai27/cadence/issues), a challenge to one protocol claim | the challenge workflow is green on your pull request and `./gradlew :core:test` passes |
| save links to your phone and read them back | [vault-bookmarks](https://github.com/phanindrasai27/vault-bookmarks/issues), one capture case | `./gradlew testDebugUnitTest` passes and the case fails before your change |
| measured something and want it written down | [basis](https://github.com/phanindrasai27/basis/issues), an emitter or a conformance fixture | `make test` passes, and a new rule has a test that fails without it |
| read answers for a living and want to disagree with a crowd | [two-answers](https://github.com/phanindrasai27/two-answers/issues), a label, a checker or a run | `agreement.py` prints your kappa, or `paired.py` exits 0, or the run log is committed and scored |
| want the drill before the contribution | [forward-deployed-engineer](https://github.com/phanindrasai27/forward-deployed-engineer/issues), a check or an exercise | `python3 -m range prove <exercise>` prints `the manifest matches the naive solution` |

## What each repository takes

- **[basis](https://github.com/phanindrasai27/basis)**: a record. An emitter for a tool you own, a conformance fixture, a correction to the spec. Six open asks in [issues](https://github.com/phanindrasai27/basis/issues), each with a done condition.
- **[two-answers](https://github.com/phanindrasai27/two-answers)**: a label, a checker or a run. A third reader on the blind sample, a checker for the comparison, and the comparison run once against a model.
- **[precedent](https://github.com/phanindrasai27/precedent)**: a case. One turn where an agent was wrong, frozen and replayed on every change.
- **[trueline](https://github.com/phanindrasai27/trueline)**: a check or a fixture. A note format the extractor meets, a regression the gate should catch.
- **[undone](https://github.com/phanindrasai27/undone)**: a fixture. One reverted commit, its control, and the rule it exercises.
- **[swarmtest](https://github.com/phanindrasai27/swarmtest)**: a review. A project run through the harness, or a fixture the planner must find.
- **[github-talker](https://github.com/phanindrasai27/github-talker)**: a retrieval case, with the chunk it should have found.
- **[cadence](https://github.com/phanindrasai27/cadence)**: a challenge to one protocol claim, with its source, its tier, and the paper's conflicts of interest.
- **[vault-bookmarks](https://github.com/phanindrasai27/vault-bookmarks)**: a capture case. A link whose title, page or redirect breaks the reader.
- **[forward-deployed-engineer](https://github.com/phanindrasai27/forward-deployed-engineer)**: a check, an exercise, a broken check, a second solution. Eleven open asks. It is the practice range rather than a family member, and it is where to go if you want the drill before the contribution.

## What the labels mean

- `good first issue`: one sitting, a done condition written on the issue, and no decision needed from a maintainer.
- `kind: ...` says what the contribution is: `fixture`, `case`, `check`, `record`, `review`, `protocol`, `capture`, `docs`, `tooling`.
- `size: evening` or `size: day` says how long it should take. If it takes you much longer, the issue is wrong and worth a comment.
- `needs: owner`: a maintainer has to answer before you start. The first line of the issue says so.

An issue with no `good first issue` label and no `size:` is not ready. Tell us and it will be fixed rather than left to waste your evening.

## [two-answers](https://github.com/phanindrasai27/two-answers): a label, a checker, a run

A corpus of questions with more than one correct answer, built to measure whether a checker accepts
an answer it did not write. Its construction rules are committed in `PROTOCOL.md` and were fixed
before the corpus was built, so it takes items now: a label on the blind sample, a checker for the
comparison, the comparison run once against a model, and answers written for the stratum that has
only a pilot.

[CONTRIBUTING.md](https://github.com/phanindrasai27/two-answers/blob/main/CONTRIBUTING.md) names
the file and the command for each, and what a correct contribution looks like. This page carries no
counts; the repository does, and every one of them is printed by a command in it.

## What this page does not claim

- It is not a roadmap. The open asks are the work that is ready, not the work that matters most.
- It does not promise a merge. Each repository's checks decide that, and the checks are in the repository.
- It carries no counts or status. Those live in the repository that measured them.
