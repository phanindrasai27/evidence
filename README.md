# Where to start

Eight repositories, one line of work: when a system that answers questions changes, how do you know it did not get worse, and what evidence do you have for that? Six of them are about that question directly. The other two are Android apps built to the same habit on a different subject.

Three are the centre. `basis` is the record a result is written into. `precedent` fills that record for one captured agent failure. `trueline` is the gate that fails a build when retrieval regresses. Three are adjacent: `undone` gives you something to test a checker against, `swarmtest` builds and judges generated tests, `github-talker` answers questions about a repository with citations. The last two are phone apps.

They are not a monorepo, a framework or a shared release. Each repository has its own tests, its own licence and its own history, and each one states its limits in its own README. What they share is a habit: a result says what was measured, over what, and what it cannot see.

## The centre

### basis, the record

[basis](https://github.com/phanindrasai27/basis) is one JSON file per claim: what it rests on, what it covered, and what it cannot see, plus a reader that answers `holds`, `refuted` or `incomplete` across a set of them.

For anyone who wants a green result to say what it proves, and for anyone writing a tool that should say it in the same words.

Start at [SPEC.md](https://github.com/phanindrasai27/basis/blob/main/SPEC.md) and the [walkthrough](https://github.com/phanindrasai27/basis/blob/main/walkthrough/README.md), six commands from a public agent trace to a verdict.

### precedent, the harness

[precedent](https://github.com/phanindrasai27/precedent) takes one turn where an agent was wrong, freezes it as a case, and replays that case against the agent on every change. Keyless, no model, standard library only.

For someone whose agent gave a fluent, cited, wrong answer once, and who wants that particular failure to stay dead.

Start at the [README](https://github.com/phanindrasai27/precedent) and [docs/research.md](https://github.com/phanindrasai27/precedent/blob/main/docs/research.md), which has the experiments and the bar each was measured against.

### trueline, the gate

[trueline](https://github.com/phanindrasai27/trueline) records a baseline of the questions your corpus can answer, re-runs them on every change, and exits 1 with the cause and the fix when one stops working. `pip install trueline-gate`.

For someone whose search got quietly worse after an import, a chunker change, or a week of new notes.

Start at the [README](https://github.com/phanindrasai27/trueline) and [docs/precision.md](https://github.com/phanindrasai27/trueline/blob/main/docs/precision.md).

## Adjacent, and why

### undone, the corpus

[undone](https://github.com/phanindrasai27/undone) is a set of changes that real projects merged and later reverted, with a control set of changes that nothing reverted. The project's own history is the label.

For someone testing a linter, a review agent or a grader: would it have stopped this change at merge time, and would it have stayed quiet on the controls?

Start at [docs/guide.md](https://github.com/phanindrasai27/undone/blob/main/docs/guide.md).

### swarmtest, the harness for generated tests

[swarmtest](https://github.com/phanindrasai27/swarmtest) plans the work, runs each candidate test in its own worktree, checks it with the combined suite, and measures whether it fails against deliberate small code changes. It records an accept or a reject per ticket.

For a maintainer who wants evidence before accepting a generated test.

Start at the [README](https://github.com/phanindrasai27/swarmtest) and the [sanitized demo report](https://github.com/phanindrasai27/swarmtest/blob/main/evidence/offline-demo.json).

### github-talker, the app

[github-talker](https://github.com/phanindrasai27/github-talker) answers questions about any public repository, with hybrid retrieval and line-level citations.

For someone who wants to read a codebase by asking. It is also the subject of one of basis's instruments: the citation check runs over its chunker output.

### cadence, the phone

[cadence](https://github.com/phanindrasai27/cadence) plans the day and the training session on the phone, offline, with no account and no network permission. Its protocol library carries an evidence tier per protocol, and says which tier each one has.

For one person's phone.

### vault-bookmarks, the phone

[vault-bookmarks](https://github.com/phanindrasai27/vault-bookmarks) saves what you share into a searchable library on the phone, and writes links out as Markdown notes in a repository you own.

For one person's phone.

`twice` is not in this list. basis tracks it in [docs/instruments.md](https://github.com/phanindrasai27/basis/blob/main/docs/instruments.md) as the closest of its tools to a native emitter, and it checks whether a reported repeat-run result is inside the interval its own repeats support.

## Start here if

- **you are deciding whether the AI spend was worth it.** [Six questions](six-questions.md) takes the ladder a leader is asked to climb, and says which of the six this family answers and which three it does not, and why.
- **your retrieval got worse after a change.** [trueline](https://github.com/phanindrasai27/trueline): build a baseline, gate the change, read the cause it names. The gate compares questions that already come back to the note that answers them, so on a corpus where nothing is found yet it has nothing to catch, and it says so only after you have built the baseline. If the failure is a wrong answer rather than a missing note, take the case to [precedent](https://github.com/phanindrasai27/precedent). If you want to publish what you measured, write it in [basis](https://github.com/phanindrasai27/basis).
- **you want to test a checker.** [undone](https://github.com/phanindrasai27/undone): point your linter, review agent or grader at the reverted changes, then at the controls, and count both. Seeing one fixture costs a clone and no install; scoring your own checker needs the 11 repositories cloned locally, which undone's README covers under Getting the clones. If the checker produces tests, [swarmtest](https://github.com/phanindrasai27/swarmtest) is the harness for deciding which of them to keep.
- **you have to decide whether to adopt AI for a job, or whether to keep what you adopted.** [adopt-decide.md](adopt-decide.md): the numbers to capture before and after, in units a team already counts, and a calculator that returns keep, scale, kill or no verdict. It is a framework, not an instrument: it measures nothing, it refuses when an input is missing, and it names the input that flips the answer. The decision rule, including what would mean stop, is written on the page before any number is entered.
- **you want the research, not the tool.** [precedent/docs/research.md](https://github.com/phanindrasai27/precedent/blob/main/docs/research.md), [trueline/docs/precision.md](https://github.com/phanindrasai27/trueline/blob/main/docs/precision.md) and [docs/positioning.md](https://github.com/phanindrasai27/trueline/blob/main/docs/positioning.md), [undone/paper/paper.md](https://github.com/phanindrasai27/undone/blob/main/paper/paper.md), and the [basis walkthrough](https://github.com/phanindrasai27/basis/blob/main/walkthrough/README.md), which runs the pair on a public trace and lists the six places the path still does not work.
- **you want to contribute.** [contributing.md](contributing.md) is the menu: what each repository is asking for now, the command that tells you a contribution is done, and how to claim one. Twenty minutes gets you a fixture in [undone](https://github.com/phanindrasai27/undone); an evening gets you a case in [precedent](https://github.com/phanindrasai27/precedent) or a check in [trueline](https://github.com/phanindrasai27/trueline). The practice range, if you want the drill first, is [forward-deployed-engineer](https://github.com/phanindrasai27/forward-deployed-engineer).
- **you want something for your phone.** [cadence](https://github.com/phanindrasai27/cadence) and [vault-bookmarks](https://github.com/phanindrasai27/vault-bookmarks). Both build from a clone with the Gradle wrapper, needing JDK 17 and the Android SDK. That build was not run while this page was written, so it is the one path here that is unchecked.

## What this page does not claim

- It carries no numbers, no versions and no status. Every count and rate lives in the repository that measured it, and the repository is the place to change it.
- basis is written natively by one tool today. Five more are bridged by emitters that live in basis's own repository, and two are not bridged at all: [docs/instruments.md](https://github.com/phanindrasai27/basis/blob/main/docs/instruments.md).
- precedent is a regression harness, not a correctness oracle. It can tell whether an answer still rests on what its case was built on, and it is valid while the corpus is frozen: [docs/research.md](https://github.com/phanindrasai27/precedent/blob/main/docs/research.md).
- trueline scores retrieval, not answers. On a machine with no embedding backend it gates the lexical arm only, and its paired test needs five one-way flips before it can fail anything: [docs/precision.md](https://github.com/phanindrasai27/trueline/blob/main/docs/precision.md).
- undone's unit is a reverted change, not an agent run, and every repository in it is Python: [docs/limits.md](https://github.com/phanindrasai27/undone/blob/main/docs/limits.md).
- swarmtest's checked-in demo tests the harness's mechanics. It does not show that mutation gates improve real test suites: [README](https://github.com/phanindrasai27/swarmtest).
- cadence does not watch you move, and vault-bookmarks has no instrumented test. Their READMEs say so.

## How this page stays true

When something changes, the change belongs in the repository that owns it, and this page keeps pointing there. If a line here stops matching the repository it links to, the line is wrong and the repository is right.
