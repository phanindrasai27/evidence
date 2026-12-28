# What to count, and what the count decides

**This is a framework and a calculator, not an instrument.** It measures nothing. Every number in it comes from your own week, and the calculator's only job is to stop you from concluding more than those numbers support.

## Why this page exists

The [six questions](six-questions.md) put Adopt first and Decide last, and this family answers neither. That was honest, and it left the two ends of the ladder empty while the middle was full of tools.

Two things are true about those ends, and together they are the argument for this page.

Adopt is the rung where a wrong answer is cheapest to fix and least often asked. A team that skips it starts at Optimize, buys a cheaper model, and never finds out whether the work moved at all. The number that would have told them costs an afternoon.

Decide is the rung where the arithmetic is trivial and the inputs are not. Nothing in a repository can see a team's hours, its loaded cost, or how many defects escaped last month. A tool that pretended to measure those would be inventing them.

So the product is not a tool. It is one page saying which numbers to capture, one calculator that turns them into a verdict, and the decision rule written down before any number arrives, so the rule cannot be chosen to fit the result.

## The trap, and the three rules that keep this out of it

A framework that looks like an instrument is worse than no framework. If a calculator accepts a plausible set of numbers and returns a confident verdict, a reader will treat the verdict as measured, and the whole point of asking was to avoid that.

Three rules keep this one on the right side of that line.

1. **It refuses.** An input missing means no verdict, exit code 3, and the missing input named with the reason it is needed. Not a default, not a zero, not a range invented to fill the hole.
2. **It names what flipped the answer.** When the sign of the decision depends on one number, the calculator says which number and at what value. "It pays" is not an answer; "it pays while review stays under 3.2 minutes a unit, and you measured 3" is.
3. **It reports a range.** Every verdict carries the net at its best and worst end across the ranges the sheet declares. A single number with no range is a bug, not a summary.

A fourth rule is about the page rather than the code: the stop conditions are written here, before the reader has numbers, so they are not negotiable afterwards.

## The protocol: two sheets, the same fields

A **unit** is the thing the team already counts: a ticket, a reply, a document, a call. Not a token, not a request, not a "task". If the unit is not something a person was already doing by hand, Adopt has nothing to measure.

Capture these on the **before** sheet over a stated window, four weeks by default.

| # | The number | In your units | Where it already lives | What breaks if you skip it |
|---|---|---|---|---|
| 1 | `units_per_week` | units the team handles a week | one tracker query | the saving has no denominator, so it cannot be per anything |
| 2 | `before.minutes_per_unit` | minutes of human time per unit | stopwatch on ten units, or timesheets | the whole comparison |
| 3 | `before.review_minutes_per_unit` | minutes spent checking or reworking a unit | the same ten, timed separately | you compare the AI's output time to the old total and claim a saving that was always there |
| 4 | `before.escaped_defects_per_100` | defects per 100 units that got past review | reopens, corrections, incident log | a faster path that ships more defects reads as a win |
| 5 | `loaded_hourly_cost` | cost of one hour of the role doing the work | payroll | hours cannot become money, and the decision is about money |

Then the **after** sheet, the same fields, once the work is actually running.

| # | The number | In your units | Where it already lives | What breaks if you skip it |
|---|---|---|---|---|
| 6 | `after.adoption` | share of units that went through the AI path, 0 to 1 | usage log | a tool nobody uses looks free instead of unused |
| 7 | `after.minutes_per_unit` | minutes of human time per unit on the AI path | stopwatch on ten units | the cost side of the comparison |
| 8 | `after.review_minutes_per_unit` | minutes spent reviewing or reworking AI output, per unit | the same ten, timed separately | the most common way an AI saving turns out to be a transfer |
| 9 | `after.escaped_defects_per_100` | defects per 100 units that got past review | same source as 4 | the quality half of the decision disappears |

Two money fields: `cost_per_month` is the invoice, subscription plus tokens plus anything you had to run. `cost_per_escaped_defect` is needed only when defects rise, and the calculator asks for it in exactly that case.

### An afternoon, not a project

- **Units and defects:** one query each, over the same four weeks, before and after.
- **Minutes:** a stopwatch on ten units. Ten is enough to tell six minutes from twenty. It is not enough to tell five percent, and nothing here needs five percent.
- **Adoption:** the usage log the vendor already gives you.
- **Loaded cost:** payroll has it. Add overhead if your finance team does; say which you used.
- **Cost per defect:** the incident log, or leave it out and the sheet says it was left out.

If one number takes more than an hour to find, it is the wrong number. Take the closest thing you can count and write down what you counted instead. A sheet with a proxy in it and the proxy named is worth more than a sheet with a hole in it and a verdict on top.

## The decision rule, in order

The calculator applies these in this order, and the first one that fires sets the verdict. The order matters: quality is checked before money, because a positive number bought with defects is not a saving, it is a cost moved to whoever finds the defect.

1. **A required input is missing.** No verdict. Exit 3, the input named, and the reason it is needed. Nothing else is computed.
2. **Too few units ran through the AI path.** Below `adoption_floor`, 10% by default, the per-unit minutes and defects are one person's week rather than a rate, so there is nothing to price. No verdict, and the output says the question is adoption rather than value. The floor is the sheet's to set, and a team that runs three units a week legitimately sets it lower.
3. **Nothing moved.** If minutes after plus review after is not below minutes before plus review before, the verdict is STOP. The AI path is not faster per unit, and no price makes that a saving. This is the cheapest failure to find and the one most often measured too late.
4. **Quality gate.** If escaped defects rise by more than `tolerance_defects_per_100`, the verdict is STOP, whatever the money says. The tolerance is the team's own line and the calculator does not choose it; zero means any rise stops the case. The output prints the money anyway, so the trade is visible rather than hidden.
5. **KILL** when the net is below zero even at the best end of every range the sheet declares. There is no set of plausible inputs that makes this pay.
6. **UNDECIDED** when the net is positive at one end and negative at the other. The verdict names the input that flips it and the value where the net reaches zero. The action is not "decide", it is "capture that one number", and the sheet can carry the date to do it.
7. **KEEP** when the net is positive across the whole range. **SCALE** when it is positive and adoption is below 80% with review under half the time that is left, because then the binding constraint is coverage rather than value.

Every rule that fires is printed, not only the first. A case where the work did not move and defects also rose is stopped for the first and told about the second, because the reason a reader sees is the reason they act on, and a case that failed twice teaches something a case that failed once does not.

Written as the sentence a reader needs: this framework says stop when the tool is not being used, stop when the work did not move, stop when defects rose past the line the team set, kill when even the optimistic case loses money, and refuse to answer when the sign depends on a number nobody measured.

## What the output looks like

From `examples/triage.json`, a sheet where the money is positive at the declared values and the range straddles zero:

```
first-line triage of inbound support tickets
verdict: UNDECIDED
  the sign turns on review minutes per unit after and adoption after: the range you gave
  straddles zero, so capture those numbers before deciding

the arithmetic, per month
  human minutes a unit     7.0 before -> 4.5 after (2.5 removed)
  hours removed a week     10.0
  labour value             INR 39,000
  cost to run             -INR 20,000
  defect cost             -INR 15,600
  net                      INR 3,400

the range, one input at a time
  net between -INR 27,800 and INR 19,000
  review minutes per unit after at 3.218
  adoption after at 0.513
```

The honest reading of that is not "it pays INR 3,400 a month". It is "it pays while review stays under 3.2 minutes a unit, you measured 3, and you think it could be 5". That is a question a stopwatch can answer this week, and the calculator's refusal is the useful part of its answer.

## What this does not claim

- **It does not measure.** It is arithmetic over numbers you supply. If the sheet is wrong, the verdict is wrong, and the calculator cannot tell.
- **One input at a time, not all at once.** The range is what one wrong number can do to the answer. It does not model ten wrong numbers together, and the output says so where it prints the range.
- **No setup, no ramp.** Migration hours and the weeks before people trust the tool are not in the sheet. A case that pays by a small margin may not pay back its setup, and this page will not pretend to know.
- **Escaped defects are one signal.** They are what a team already records. They are not quality, and a case can pass this gate and still be worse to work with.
- **Hours are not capacity.** Saved hours are money only if the team stops doing the work or does something else with the time. A case that saves 30 hours a week and fills them with meetings has saved nothing, and no arithmetic here can see that.
- **The adoption floor is a parameter, not a finding.** Ten percent is a default, not a measurement. A team with a low volume sets it lower and says so, and a team at 6% adoption learns its case is too thin to price, which is the useful answer.
- **The tolerance is a choice, not a finding.** The framework gives it a place and a default of zero. It cannot tell a team what quality is worth to them.
- **It cannot say whether the work should exist.** Adopt asks whether AI removed work. It does not ask whether the work was worth doing, and a cheaper way to do the wrong thing is still the wrong thing.
- **It does not compare two tools.** That is two after sheets against one before sheet, run separately. The calculator decides a case; it does not rank vendors.

## Running it

```
python3 decide.py examples/triage.json      # a verdict, or a refusal that names the hole
python3 decide.py examples/triage.json --json
python3 test_decide.py                      # 24 checks, no key, no network
```

Exit codes: 0 a verdict was produced, 2 the sheet is invalid, 3 no verdict because an input is missing. A pipeline can tell a refusal from a failure, which matters when the refusal is the correct answer.

It is standard library Python and it reads one JSON file. It could have been a spreadsheet, and in a team that lives in spreadsheets it should be one. It is code here because a spreadsheet cannot refuse, and refusing is the feature.

The examples are the outcomes that matter: [`examples/triage.json`](adopt-decide/examples/triage.json) is undecided on review time, [`examples/assistant-kill.json`](adopt-decide/examples/assistant-kill.json) is a case that loses money at every plausible input, [`examples/scale.json`](adopt-decide/examples/scale.json) pays and is only half adopted, and [`examples/missing.json`](adopt-decide/examples/missing.json) is a sheet with two holes that gets no verdict at all.

## Where this sits

The family still answers two of the six questions with instruments, Verify and Improve. This page does not raise that ceiling. It puts a floor under the other four: a team that uses it knows which numbers it does not have, and that is the difference between a decision and a guess with a dashboard on top.
