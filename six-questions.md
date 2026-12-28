# Is the AI spend worth it

Six questions, in the order a person meets them, and for each one what in this family answers it and what does not.

The six come from [a post by Shen Sean Chen](https://x.com/ShenSeanChen/status/2137254839877038508) in December 2026, which argues that evals are about to become what dashboards were ten years ago, and that the people who can ask the right questions about AI spend will make better decisions than the ones who cannot. The argument is his. The ladder is a good one because each step can only be asked after the one below it.

Here is what this page says before anything else: **the family is a two-rung product, Verify and Improve, presented as a six-rung ladder.** Adopt and Decide now have [a protocol and a calculator](adopt-decide.md), and that is a form rather than an instrument: it holds a customer's own numbers and refuses to answer without them. It does not move the ceiling, which is still two rungs of measured, re-runnable work. The rungs around it need things no repository can see. Adopt needs the customer's hours, Optimize needs the customer's spend, and Decide needs both plus the users. Only the middle two can be built, tested and handed over as code, and those are the two that exist here.

The three that are missing are named as plainly as the three that are not, because a page that softened them would be worth less than no page.

## The ladder, one line each

| # | The question | What answers it here |
|---|---|---|
| 1 | Adopt: how much manual work does this take off my team | a protocol for the numbers, not a measurement: [adopt-decide.md](adopt-decide.md) |
| 2 | Optimize: can a cheaper model do the same job | half of it: cost is countable, quality is not |
| 3 | Control: can I see what the agent did, and what it should never do | almost nothing: a citation check that found a real defect, and a refusal check that fails at a measured rate |
| 4 | Verify: if an AI grades the work, who checks the grader | `undone`, `swarmtest`, and the numbers below |
| 5 | Improve: did the problem fixed last month stay fixed | `precedent`, `trueline` |
| 6 | Decide: is the investment worth it | a calculator that refuses without your numbers: [adopt-decide.md](adopt-decide.md) |

## 1. Adopt

Nothing here measures work taken off a team. Every repository in this family measures whether a result holds up, and none of them can know how long the same task took a person before.

That is not a gap we intend to fill later. The number lives in the customer's own week, in timesheets, tickets or a stopwatch, and no repository can reach it. The most anything here can do is hold the figure once somebody has it: `basis` takes a claim that carries a number, what it was measured over, and what it cannot see. Obtaining the number is the customer's work, and a framework is the whole of what is possible on this step. [adopt-decide.md](adopt-decide.md) is that framework: five numbers to capture before a deployment, the same four after it, each one in a unit the team already counts, with where each already lives. It is a form and a stopwatch, not a measurement, and it says so in its first line.

## 2. Optimize

Half of this step is buildable without a key, and part of it is already built.

The cost half is arithmetic on a recorded run: tokens and dollars, latency, review minutes. `trueline` already records the median retrieval time per question, and every gate prints the ratio against the baseline. It is reported rather than enforced, because timing on a shared runner is noisy and a check that flaps is worse than no check.

What is missing is the join: a dated price table, and quality per unit of cost. The quality half is not a new tool. It is the graders in step 4, and the numbers there are the reason this step cannot be finished by writing a tool.

So Optimize is neither empty nor a tool. The cost is countable and partly counted, the quality is somebody else's unsolved problem, and a page that merged the two into one figure would be inventing it.

## 3. Control

Almost nothing, and what exists is weaker than it looks.

`github-talker` cites the lines it read, and `basis` has a check that holds it to that: every quoted chunk has to be the text at the lines it cites. Run over a corpus that is not that repository, the check found a real defect. 10 of 600 chunks were not the text at their cited lines, all of them chunks that stopped at a cap while claiming a longer range. The line-boundary fix took it to 2 of 461, and those two are the same case again, 3,000 characters quoted of a 3,105-character range. The controls are clean: 92 of 92 and 106 of 106 on the two sets that should pass. The claims, the run log and the commit for each are in [basis/examples](https://github.com/phanindrasai27/basis/tree/main/examples).

That is the family catching a real defect in its own code, which is worth more than a clean number. It is also not a control. The check runs afterwards, over an index, and it can say a citation is wrong; it cannot stop an agent. And it has a limit worth naming: it cannot read a partial-window declaration that is not a prefix, so a chunker that declares its partial windows honestly can score worse with no text lost.

`basis` records what a claim rests on and what it cannot see. That is a record of what was measured, not a limit on what an agent may do.

The only encoded prohibition anywhere in the family is `precedent`'s refusal check, and its own research page measures it failing in both directions: 23% of ordinary answers match one of its phrases by accident, and it caught 3 of the 5 real refusals it was tested on. A prohibition that fires on a quarter of normal work is not a control.

Nothing here records what an agent did across a session. No repository in this family has a place to state what an agent should never do.

## 4. Verify

The strongest ground here, and the numbers are the reason to trust it rather than the tool names.

`undone` is a set of changes that real projects merged and later reverted, with a control set that nothing reverted: point a grader at both and count what it stopped and what it let through. `swarmtest` asks the same of a grader that writes tests, by measuring whether each candidate test fails against deliberate small code changes before it is accepted.

Neither of those tells you what a grader is worth. `precedent`'s [research page](https://github.com/phanindrasai27/precedent/blob/main/docs/research.md) measured that directly, on the checks in this family, and it is the most useful page in the set:

- The vocabulary floor, which is the coverage half of a support check, passed meaning that had been **inverted 44 times out of 44**, and rejected 11% of faithful paraphrases. It is measuring which words are present.
- The case-facts check passed **1 of 20** correct alternative answers, so it can say whether an answer came back to the case's facts, not whether it is right.
- The refusal list matched **23%** of ordinary answers by accident and caught **60%** of real refusals.
- What survived without a model is the exact string check: **166 of 166** changed numbers caught, exactly, keyless. Numbers, ids, dates and names are decidable this way. Meaning is not.

That is the state of automated grading here, stated rather than implied: exact things can be checked exactly, and nothing that runs without a model can see meaning. A reader who wants a grader for meaning needs a model, and this family does not use one.

## 5. Improve

`precedent` takes one turn where the agent was wrong, freezes it as a case, and replays it against the agent on every change, so a failure that was fixed stays fixed. Its validity has a condition and the repository states it: the corpus has to stay frozen, and it is a regression harness rather than a correctness oracle.

`trueline` records a baseline of the questions a corpus can answer, re-runs them on every change, and exits 1 with the cause and the fix when one stops working. It scores retrieval rather than answers, and it prints that limit.

Between them, this step is answered, with its conditions attached.

## 6. Decide

Nothing here does the arithmetic, and nothing here could.

The decision needs three inputs: what the agent removed from a team's week (step 1), what it costs to run (step 2), and whether the checks that justify the rest still hold (steps 3 to 5). Only the last of those is in this family. The page that turns them into a return is a spreadsheet, and it belongs to whoever is paying. [adopt-decide.md](adopt-decide.md) is that spreadsheet with the arithmetic written down: it returns keep, scale, kill or no verdict, refuses when an input is missing, names the input that flips the answer, and reports a range rather than a point. The decision rule, including what would mean stop, is on the page before any number is entered.

## What this page does not claim

- **It does not claim agentic evaluation.** Nothing in this family sees a run that does three things and fails at the third. Every check here looks at an answer, a test, a diff or a corpus, not at a sequence of actions.
- **It does not claim a plan can be judged.** Whether a plan was sensible is not something a keyless check can do, and no repository here pretends to.
- **The calculator is not an instrument.** [adopt-decide.md](adopt-decide.md) does arithmetic on numbers a team captured itself. It measures nothing, it cannot check an input, and a verdict from it is only as good as the sheet. What it does add is a refusal: a missing input, a case where the work did not move, or a decision that turns on a number nobody measured all produce no verdict rather than a confident one.
- **It is not a roadmap.** The three missing steps are not queued work. Two of them cannot be closed by a repository at all, and the third needs a model, which would make it the first thing in the family that cannot be re-run by a reader with nothing but the code.
- **The numbers above are quoted, not owned.** Each one lives in the repository that measured it and is linked there. If a number here stops matching the repository, the repository is right.

## If your question is one of the three that are answered

The [entry page](README.md) has a path for each: retrieval that got worse, a checker you want to test, a failure you want to keep dead. If your question is Adopt, Optimize or Decide, this family is not the thing you need, and saying so is the point of the page.

If you want to help answer one of the three that are answered, [contributing.md](contributing.md) lists what is open in each repository, with the command that decides a contribution is done.