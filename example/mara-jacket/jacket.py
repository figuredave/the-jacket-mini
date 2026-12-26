#!/usr/bin/env python3
"""
MY MINI TRAINING JACKET (FUNCTIONAL) — Mara Ellison
Cut by the Mini Training Jacket Maker from my own answers —
regenerated, never hand-edited.

Carried prose (inside the code, as its data — a lesson and a
reason cannot be code, and this jacket does not pretend they
are): my lesson so far is in LESSON; my laws stand in LAWS as
the words I gave, and as the standard my checks are read
against.
"""
import json
import os
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(HERE, "ledger.jsonl")
ANSWERS = {'_about': "A SAMPLE FITTING. Mara Ellison is invented for this example — she is not a real wearer. Her answers show the form filled in a wearer's own words; the jacket in mini-jacket.md was cut from this file by tools/minijacket_maker.py, not written by hand.", 'checks': ['Order sheet against the bake list, out loud, before the first tray goes in', 'Oven timer is set before the tray, never after', 'Till and sheet agree before the door locks'], 'format': 'mini-jacket-answers/1', 'job': "Run my two-person bakery's morning bake without a single missed order.", 'laws': ['Nothing leaves the bench I would not serve at my own table', "If I would not say it to the customer's face, it does not go in the email either", "The day's numbers get written the same day — never from memory on Friday"], 'lesson': 'Every bad morning I have had started the night before — the order I did not read twice at close is the order that is wrong at dawn.', 'needs': ['The wholesale orders must never go out short — a café that runs out at 9 a.m. does not order twice', 'The ovens must never be left loaded and unwatched'], 'on_a_miss': 'I say it to the customer before they find it: what went wrong, what I am sending instead, and when. Then it goes in the book the same day, with what changes so it does not happen twice.', 'sample': True, 'wants': ['To cost every recipe before it goes on the board, not after the month ends', 'To teach my one employee the full bake, so a sick day is not a closed day'], 'wearer': {'name': 'Mara Ellison'}}
NAME = ANSWERS["wearer"]["name"]
LAWS = ANSWERS.get("laws") or []
CHECKS = ANSWERS.get("checks") or []
ON_A_MISS = ANSWERS.get("on_a_miss") or ""
LESSON = ANSWERS.get("lesson") or ""


def _stamp(entry):
    entry["at"] = datetime.now().isoformat(timespec="seconds")
    with open(LEDGER, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


def card():
    lines = ["# MINI TRAINING JACKET — " + NAME, ""]
    lines.append("FOR: " + (ANSWERS.get("job") or "NOT STATED YET"))
    for label, key in (("NEEDS", "needs"), ("WANTS", "wants"), ("BINDS — my laws", "laws"), ("MY CHECKS", "checks")):
        vals = ANSWERS.get(key) or []
        lines.append("%s: %s" % (label, " · ".join(vals) if vals else "NOT STATED YET"))
    lines.append("ON A MISS: " + (ON_A_MISS or "NOT STATED YET"))
    lines.append("LESSON SO FAR: " + (LESSON or "NOT STATED YET"))
    return "\n".join(lines) + "\n"


def run_checks(outcomes):
    """Execute my declared checks against recorded outcomes
    ({check text: "pass"/"fail"} or {"1": "pass", ...} by
    position). A check with no recorded outcome is NOT-RUN,
    named — never silently passed."""
    rows = []
    for i, c in enumerate(CHECKS, 1):
        verdict = outcomes.get(c, outcomes.get(str(i)))
        rows.append((c, (verdict or "NOT-RUN").upper()))
    return rows


def miss(failed):
    print("ON A MISS — " + NAME + ": " + (ON_A_MISS or "no move stated yet"))
    _stamp({"kind": "miss", "failed": failed})
    return 1


def main(argv):
    if len(argv) < 2 or argv[1] == "state":
        print(card(), end="")
        return 0
    if argv[1] == "check" and len(argv) == 3:
        try:
            outcomes = json.load(open(argv[2], encoding="utf-8"))
        except Exception as e:
            print("NOT-RUN: the run file does not read (%s)" % e)
            return 2
        rows = run_checks(outcomes)
        for c, v in rows:
            print("%s %s" % (v, c))
        _stamp({"kind": "check-run", "results": {c: v for c, v in rows}})
        failed = [c for c, v in rows if v == "FAIL"]
        if failed:
            return miss(failed)
        if any(v == "NOT-RUN" for _, v in rows):
            print("NOT-RUN: a check carries no recorded outcome — named above, never passed in silence")
            return 2
        return 0
    if argv[1] == "note" and len(argv) >= 3:
        _stamp({"kind": "note", "text": " ".join(argv[2:])})
        print("NOTED")
        return 0
    if argv[1] == "miss":
        return miss([])
    print("NOT-RUN: usage — state | check <run.json> | note <text> | miss")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
