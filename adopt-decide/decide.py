#!/usr/bin/env python3
"""Turn a before-and-after sheet into a decision: keep, scale, kill, or nothing yet.

This is a calculator over numbers a team captured itself. It does not measure
anything, it cannot tell you whether your inputs are true, and it refuses to
answer when one is missing. Read adopt-decide.md before using it.

    python3 decide.py examples/triage.json
    python3 decide.py examples/triage.json --json
    python3 test_decide.py

Exit codes: 0 a verdict was produced (any verdict), 2 the sheet is invalid,
3 no verdict, because an input is missing and the sheet names which.
"""

import json
import sys

WEEKS_PER_MONTH = 52 / 12
EPS = 1e-9

# Every input the arithmetic reads, with the unit it is counted in. Anything
# not here is not read, so a typo in a key is an error rather than a silent zero.
FIELDS = {
    "units_per_week": "units of work per week",
    "loaded_hourly_cost": "cost of one hour of the role doing the work",
    "before.minutes_per_unit": "minutes of human time per unit, before",
    "before.review_minutes_per_unit": "minutes spent reviewing or reworking a unit, before",
    "before.escaped_defects_per_100": "defects per 100 units that escaped, before",
    "after.adoption": "share of units that went through the AI path, 0 to 1",
    "after.minutes_per_unit": "minutes of human time per unit on the AI path",
    "after.review_minutes_per_unit": "minutes spent reviewing or reworking AI output, per unit",
    "after.escaped_defects_per_100": "defects per 100 units that escaped, after",
    "cost_per_month": "monthly cost to run the AI path",
    "cost_per_escaped_defect": "cost of one defect that escaped, in the same currency",
}

REQUIRED = [
    "units_per_week",
    "loaded_hourly_cost",
    "before.minutes_per_unit",
    "before.review_minutes_per_unit",
    "before.escaped_defects_per_100",
    "after.adoption",
    "after.minutes_per_unit",
    "after.review_minutes_per_unit",
    "after.escaped_defects_per_100",
    "cost_per_month",
]


def get(sheet, path):
    node = sheet
    for part in path.split("."):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def flat(sheet):
    out = {}
    for path in FIELDS:
        value = get(sheet, path)
        if value is not None:
            out[path] = value
    return out


def check_shape(sheet):
    """Structural errors: wrong types, impossible values, unknown keys."""
    errors = []
    if not isinstance(sheet, dict):
        return ["the sheet must be a JSON object"]
    if not str(sheet.get("job", "")).strip():
        errors.append("job: name the piece of work, so a later reader knows what this decides")
    window = sheet.get("window_weeks")
    if window is not None and (not isinstance(window, (int, float)) or window <= 0):
        errors.append("window_weeks: must be a positive number")
    values = flat(sheet)
    for path, value in values.items():
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            errors.append("%s: must be a number, got %r" % (path, value))
        elif value < 0:
            errors.append("%s: cannot be negative" % path)
    adoption = values.get("after.adoption")
    if adoption is not None and not (0 <= adoption <= 1):
        errors.append("after.adoption: must be between 0 and 1, it is a share")
    units = values.get("units_per_week")
    if units is not None and units == 0:
        errors.append("units_per_week: zero units a week is not a case to decide")
    for section in ("before", "after"):
        node = sheet.get(section)
        if node is not None and not isinstance(node, dict):
            errors.append("%s: must be an object" % section)
        elif isinstance(node, dict):
            for key in node:
                if "%s.%s" % (section, key) not in FIELDS:
                    errors.append("%s.%s: not an input this calculator reads" % (section, key))
    uncertain = sheet.get("uncertain", {})
    if not isinstance(uncertain, dict):
        errors.append("uncertain: must be an object of path -> [low, high]")
    else:
        for path, pair in uncertain.items():
            if path not in FIELDS:
                errors.append("uncertain.%s: not an input this calculator reads" % path)
                continue
            if not isinstance(pair, list) or len(pair) != 2:
                errors.append("uncertain.%s: give [low, high]" % path)
                continue
            low, high = pair
            if not all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in pair):
                errors.append("uncertain.%s: low and high must be numbers" % path)
            elif low > high:
                errors.append("uncertain.%s: low is above high" % path)
            elif path == "after.adoption" and (low < 0 or high > 1):
                errors.append("uncertain.after.adoption: the range must sit inside 0 to 1")
            elif low < 0:
                errors.append("uncertain.%s: low cannot be negative" % path)
    for key in sheet:
        if key in ("job", "window_weeks", "before", "after", "uncertain", "currency",
                   "cost_per_escaped_defect", "tolerance_defects_per_100", "review_on",
                   "setup_hours", "note", "adoption_floor"):
            continue
        if key in FIELDS:
            continue
        errors.append("%s: unknown key" % key)
    return errors


def money(values):
    """The whole arithmetic, in one place, from a flat dict of the ten inputs."""
    units = values["units_per_week"]
    rate = values["loaded_hourly_cost"]
    adoption = values["after.adoption"]
    before_minutes = values["before.minutes_per_unit"] + values["before.review_minutes_per_unit"]
    after_minutes = values["after.minutes_per_unit"] + values["after.review_minutes_per_unit"]
    delta = before_minutes - after_minutes
    hours = units * adoption * delta / 60.0
    labour = hours * WEEKS_PER_MONTH * rate
    extra = values["after.escaped_defects_per_100"] - values["before.escaped_defects_per_100"]
    per_defect = values.get("cost_per_escaped_defect") or 0.0
    defects = extra / 100.0 * units * adoption * WEEKS_PER_MONTH * per_defect
    net = labour - values["cost_per_month"] - defects
    return {
        "delta_minutes_per_unit": delta,
        "cost_per_month": values["cost_per_month"],
        "before_minutes_per_unit": before_minutes,
        "after_minutes_per_unit": after_minutes,
        "hours_saved_per_week": hours,
        "labour_saved_per_month": labour,
        "defect_cost_per_month": defects,
        "extra_defects_per_100": extra,
        "net_per_month": net,
    }


def missing(sheet):
    """Required inputs that are absent, each with the reason it is required."""
    values = flat(sheet)
    out = []
    for path in REQUIRED:
        if path not in values:
            out.append((path, FIELDS[path]))
    if "cost_per_escaped_defect" not in sheet:
        after = get(sheet, "after.escaped_defects_per_100")
        before = get(sheet, "before.escaped_defects_per_100")
        if isinstance(after, (int, float)) and isinstance(before, (int, float)) and after > before:
            out.append(("cost_per_escaped_defect",
                        "defects rise in this sheet, so what one costs decides the money"))
    return out


def net_at(values, path, value):
    trial = dict(values)
    trial[path] = value
    return money(trial)["net_per_month"]


def flip_point(values, path):
    """The value of one input at which net is zero, holding the rest at midpoint."""
    base = values[path]
    mid = net_at(values, path, base)
    step = 1.0 if path.endswith("per_100") or path.endswith("per_week") or path in (
        "loaded_hourly_cost", "cost_per_month") else 0.1
    probe = base + step if base + step != base else base - step
    other = net_at(values, path, probe)
    slope = (other - mid) / (probe - base)
    if abs(slope) < EPS:
        return None
    return base - mid / slope


def decide(sheet):
    errors = check_shape(sheet)
    if errors:
        return {"status": "invalid", "errors": errors}

    absent = missing(sheet)
    if absent:
        return {"status": "refused", "missing": [{"input": p, "unit": why} for p, why in absent]}

    # Too few units through the AI path and there is no case to price: the
    # per-unit minutes and defects would be one person's week, not a rate.
    values = flat(sheet)
    floor = sheet.get("adoption_floor", 0.1)
    if values["after.adoption"] < floor:
        return {"status": "refused", "missing": [], "note": (
            "only %d%% of units ran through the AI path, below the %.0f%% floor this sheet sets. "
            "There is no rate to price here: the question is whether it gets used, not whether it "
            "pays. Capture adoption again after the next full week."
            % (round(values["after.adoption"] * 100), floor * 100))}

    result = money(values)
    net = result["net_per_month"]
    extra = result["extra_defects_per_100"]
    tolerance = sheet.get("tolerance_defects_per_100", 0.0)

    uncertain = sheet.get("uncertain", {})
    # One input at a time, the others at their declared value. This is not a
    # joint range: it says what one wrong number can do, not what ten can.
    at = {path: net_at(values, path, pair[0]) for path, pair in uncertain.items()}
    at_high = {path: net_at(values, path, pair[1]) for path, pair in uncertain.items()}
    low = min([net] + list(at.values()) + list(at_high.values()))
    high = max([net] + list(at.values()) + list(at_high.values()))

    flips = []
    for path in uncertain:
        point = flip_point(values, path)
        inside = point is not None and uncertain[path][0] <= point <= uncertain[path][1]
        if point is not None:
            flips.append({"input": path, "at": point, "inside_range": inside})

    review_share = 0.0
    if result["after_minutes_per_unit"] > 0:
        review_share = values["after.review_minutes_per_unit"] / result["after_minutes_per_unit"]

    # Every rule that fires is collected, in the order the page states them. The
    # first one is the verdict; the rest are reported, because a reader acts on
    # the reason shown and one reason when two apply teaches the wrong lesson.
    firings = []
    if result["delta_minutes_per_unit"] <= 0:
        firings.append(("stop", "nothing moved: the AI path takes %.1f minutes a unit against "
                        "%.1f before, so there is no saving to weigh against the cost"
                        % (result["after_minutes_per_unit"], result["before_minutes_per_unit"])))
    if extra > tolerance:
        tail = ("The money says %s a month, and it is being bought with defects that land on "
                "someone else's week" % fmt(net, sheet.get("currency", ""))) if net > 0 else (
                "The money does not rescue it either: %s a month" % fmt(net, sheet.get("currency", "")))
        firings.append(("stop", "defects rose from %.1f to %.1f per 100 units, past the "
                        "tolerance of %.1f. %s"
                        % (values["before.escaped_defects_per_100"],
                           values["after.escaped_defects_per_100"], tolerance, tail)))
    if high < 0:
        firings.append(("kill", "even at the best end of the stated ranges the case loses %s a month"
                        % fmt(-high, sheet.get("currency", ""))))
    elif low < 0 <= high:
        names = [label(f["input"]) for f in flips if f["inside_range"]] or [label(p) for p in uncertain]
        firings.append(("undecided", "the sign turns on %s: the range you gave straddles zero, "
                        "so capture %s before deciding"
                        % (join_words(names), "that number" if len(names) == 1 else "those numbers")))
    elif values["after.adoption"] < 0.8 and review_share < 0.5:
        firings.append(("scale", "the case pays and only %d%% of units run through the AI path, "
                        "so the constraint is coverage rather than value"
                        % round(values["after.adoption"] * 100)))
    else:
        firings.append(("keep", "the case pays across the range you gave"))

    verdict, reason = firings[0]
    also = [{"verdict": v, "reason": r} for v, r in firings[1:]]

    return {
        "status": "verdict",
        "job": sheet.get("job", ""),
        "currency": sheet.get("currency", ""),
        "window_weeks": sheet.get("window_weeks"),
        "verdict": verdict,
        "reason": reason,
        "also_fired": also,
        "numbers": result,
        "range": {"low": low, "high": high, "method": "one input at a time"},
        "review_share_of_after_time": review_share,
        "flip_points": flips,
        "review_on": sheet.get("review_on"),
        "not_included": [
            "setup and migration hours, which the sheet does not carry",
            "units that never adopted the AI path, which still cost what they cost",
            "any effect on people's attention that does not show up as minutes",
        ],
    }


def label(path):
    """A field path as a reader says it: 'after.review_minutes_per_unit' -> 'review minutes per unit after'."""
    section, _, name = path.rpartition(".") if "." in path else ("", "", path)
    words = name.replace("_", " ")
    return words + (" " + section if section else "")


def join_words(words):
    if len(words) <= 1:
        return "".join(words)
    return ", ".join(words[:-1]) + " and " + words[-1]


def fmt(amount, currency):
    sign = "-" if amount < 0 else ""
    body = "{:,.0f}".format(abs(amount))
    return "%s%s%s" % (sign, currency + " " if currency else "", body)


def render(result):
    if result["status"] == "invalid":
        lines = ["invalid sheet:"]
        lines += ["  - %s" % e for e in result["errors"]]
        return "\n".join(lines)
    if result["status"] == "refused" and not result["missing"]:
        return "no verdict. %s" % result["note"]
    if result["status"] == "refused":
        lines = ["no verdict. %d input%s missing:" % (
            len(result["missing"]), "" if len(result["missing"]) == 1 else "s")]
        for item in result["missing"]:
            lines.append("  - %s: %s" % (item["input"], item["unit"]))
        lines.append("")
        lines.append("Capture those, and run this again. A verdict from a sheet with a hole "
                     "in it would be a guess wearing a number.")
        return "\n".join(lines)

    n = result["numbers"]
    c = result["currency"]
    out = []
    out.append("%s" % result["job"])
    out.append("verdict: %s" % result["verdict"].upper())
    out.append("  %s" % result["reason"])
    out.append("")
    if result["also_fired"]:
        out.append("also true of this case, and it would matter on its own")
        for other in result["also_fired"]:
            out.append("  %s: %s" % (other["verdict"], other["reason"]))
    out.append("")
    out.append("the arithmetic, per month")
    out.append("  human minutes a unit     %.1f before -> %.1f after (%.1f %s)"
               % (n["before_minutes_per_unit"], n["after_minutes_per_unit"],
                  abs(n["delta_minutes_per_unit"]),
                  "removed" if n["delta_minutes_per_unit"] >= 0 else "added"))
    out.append("  hours removed a week     %.1f" % n["hours_saved_per_week"])
    out.append("  labour value             %s" % fmt(n["labour_saved_per_month"], c))
    out.append("  cost to run             -%s" % fmt(n["cost_per_month"], c))
    out.append("  defect cost            %s%s" % ("-" if n["defect_cost_per_month"] > 0 else "",
                                                fmt(n["defect_cost_per_month"], c)))
    out.append("  net                      %s" % fmt(n["net_per_month"], c))
    out.append("")
    out.append("the range, one input at a time")
    out.append("  net between %s and %s" % (fmt(result["range"]["low"], c),
                                         fmt(result["range"]["high"], c)))
    if result["flip_points"]:
        for flip in result["flip_points"]:
            out.append("  %s at %s%s" % (label(flip["input"]), round(flip["at"], 3),
                                         "" if flip["inside_range"] else " (outside the range given)"))
    else:
        out.append("  no input you called uncertain can move the answer")
    out.append("")
    out.append("what the sheet does not carry")
    for line in result["not_included"]:
        out.append("  - %s" % line)
    if result["review_on"]:
        out.append("")
        out.append("re-run this sheet on %s" % result["review_on"])
    return "\n".join(out)


def main(argv):
    flags = [a for a in argv[1:] if a.startswith("--")]
    paths = [a for a in argv[1:] if not a.startswith("--")]
    if len(paths) != 1 or any(f != "--json" for f in flags):
        print(__doc__.strip().splitlines()[0])
        print("usage: decide.py SHEET.json [--json]")
        return 2
    path = paths[0]
    as_json = "--json" in flags
    try:
        with open(path) as handle:
            sheet = json.load(handle)
    except (OSError, ValueError) as error:
        print("cannot read %s: %s" % (path, error))
        return 2
    result = decide(sheet)
    if as_json:
        print(json.dumps(result, indent=2))
    else:
        print(render(result))
    if result["status"] == "invalid":
        return 2
    if result["status"] == "refused":
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
