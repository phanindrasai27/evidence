# Is the AI spend worth it

Six questions, in the order a person meets them, and for each one what in this family answers it and what does not.

The six come from [a post by Shen Sean Chen](https://x.com/ShenSeanChen/status/2137254839877038508) in December 2026, which argues that evals are about to become what dashboards were ten years ago: the people who can ask the right questions about AI spend will make better decisions than the ones who cannot. The argument is his. The ladder is a good one because each step can only be asked after the one below it: you cannot decide whether the spend paid off until you know whether last month's fix held, and you cannot ask that until something checks the work.

Three of the six are answered by something in this family. Three are not, and those three are named as plainly as the other three, because a page that softened them would be worth less than no page.

## The ladder, one line each

| # | The question | What answers it here |
|---|---|---|
| 1 | Adopt: how much manual work does this take off my team | nothing here |
| 2 | Optimize: can a cheaper model do the same job | nothing here, and it is a choice |
| 3 | Control: can I see what the agent did, and what it should never do | partly: `github-talker` for what it read, `basis` for what a claim rests on |
| 4 | Verify: if an AI grades the work, who checks the grader | `undone`, `swarmtest` |
| 5 | Improve: did the problem fixed last month stay fixed | `precedent`, `trueline` |
| 6 | Decide: is the investment worth it | nothing here |

## 1. Adopt

Nothing here measures work taken off a team. Every repository in this family measures whether a result holds up, and none of them can know how long the same task took a person before.

That is not a gap we intend to fill later. The number lives in the customer's own week, in timesheets, tickets or a stopwatch, and no repository can reach it. The most anything here can do is hold the number once somebody has it: `basis` takes a claim that carries a figure, what it was measured over, and what it cannot see. Obtaining the figure is the customer's work, and a framework is the whole of what is possible on this step.

## 2. Optimize

Nothing here runs one job through two models and compares the results, and that is deliberate.

The rule this family is built on is that a check has to be auditable: keyless, no model, standard library where it can be, so a reader can re-run a result with nothing but the repository. A cheaper-model comparison needs a key and two models, and a number that came out of two paid models cannot be re-run by anyone who is not paying for them. So this step is missing because of the design rule rather than through oversight.

What closing it would take: a tool that puts one case set through two models and reports the difference with an interval, and says in its own README that its result is only re-runnable by someone holding the same two keys. That is a day or two of work and it would be the first thing in the family that needs a key. Whether that trade is worth making is a separate decision, and it has not been made.

## 3. Control

Two halves of this question have something behind them, and neither is an audit log.

`github-talker` answers a question about a repository and cites the lines it read, so what it saw is on the page rather than implied. `basis` records, per claim, what the result rests on, what it covered and what it cannot see, so a green result has to say what it proved.

The other half has nothing: no repository here records what an agent did across a session, and none of them states what an agent should never do. A policy is not a claim, and this family has no place to put one.

## 4. Verify

The strongest ground here, for a plain reason: a grader is a checker, and a checker can be tested like any other.

`undone` is a set of changes that real projects merged and later reverted, with a control set that nothing reverted. Point a grader at the reverted changes, then at the controls, and count both: it tells you what the grader stopped and what it let through. `swarmtest` asks the same of a grader that writes tests, by measuring whether each candidate test fails against deliberate small code changes before it is accepted.

Neither says the grader is right. They say what it caught and what it missed on a fixed set, which is the question being asked.

## 5. Improve

`precedent` takes one turn where the agent was wrong, freezes it as a case, and replays it against the agent on every change, so a failure that was fixed stays fixed. Its validity has a condition and the repository states it: the corpus has to stay frozen, and it is a regression harness rather than a correctness oracle.

`trueline` records a baseline of the questions a corpus can answer, re-runs them on every change, and exits 1 with the cause and the fix when one stops working. It scores retrieval rather than answers, which is the limit it prints.

Between them, this step is answered with its conditions attached.

## 6. Decide

Nothing here does the arithmetic, and nothing here could.

The decision needs three inputs: what the agent removed from a team's week (step 1), what it costs to run (step 2), and whether the checks that justify the rest still hold (steps 3 to 5). Only the last of those is in this family. The page that turns them into a return is a spreadsheet, and it belongs to whoever is paying.

## What this page is not

It is not a roadmap. The three missing steps are not queued work: two of them cannot be closed by a repository at all, and the third is a design decision nobody has made.

It carries no numbers and no status, like the [entry page](README.md). Every count and rate lives in the repository that measured it.

## If your question is one of the three that are answered

The [entry page](README.md) has a path for each: retrieval that got worse, a checker you want to test, a failure you want to keep dead. If your question is one of the other three, this family is not the thing you need, and saying so is the point of the page.
