# adopt-decide

The calculator behind [adopt-decide.md](../adopt-decide.md). Read that page first: it carries the argument, the protocol and the decision rule. This directory is only the code.

```
python3 decide.py examples/triage.json      # a verdict, or a refusal that names the hole
python3 decide.py examples/triage.json --json
python3 test_decide.py                      # 18 checks, no key, no network
```

Exit codes: 0 a verdict was produced, 2 the sheet is invalid, 3 no verdict because an input is missing.

The four examples are the four outcomes: `triage.json` is undecided on review time, `assistant-kill.json` loses money at every plausible input, `scale.json` pays and is only half adopted, `missing.json` has two holes and gets no verdict.

What it is not: an instrument. It does no measuring, it cannot check an input, and the range it prints is one input at a time. Every limit is listed under "What this does not claim" in the page.
