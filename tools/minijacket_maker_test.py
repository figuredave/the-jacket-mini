#!/usr/bin/env python3
"""Suite for minijacket_maker.py — the Mini Training Jacket Maker."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import minijacket_maker as mk

FAILS = []


def check(label, cond):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILS.append(label)


# the blank form is the fitting: six questions, nobody's answers in it
form = mk.blank_form()
check("blank form carries the format", form["format"] == "mini-jacket-answers/1")
check("blank form has nobody's name", form["wearer"]["name"] is None)
check("six fitting questions stand", len(mk.QUESTIONS) == 6)
text, refusal = mk.cut(form)
check("the blank form is refused, with the reason", refusal is not None and "costume" in refusal)

# an empty answers file is refused: no answers, no jacket
empty = {"format": mk.FORMAT, "wearer": {"name": "Test Wearer"}}
text, refusal = mk.cut(empty)
check("empty answers refused", text is None and "No answers, no jacket" in refusal)

# a partial fitting cuts, and the unanswered field stands visibly open
partial = {"format": mk.FORMAT, "wearer": {"name": "Test Wearer"},
           "job": "Keep the shop's books true.", "laws": ["Every figure carries its source."]}
text, refusal = mk.cut(partial)
check("partial fitting cuts", text is not None)
check("unanswered field stands open, never filled", "NOT STATED YET" in text)
check("the wearer's law lands in their words", "Every figure carries its source." in text)

# the shipped example: a complete fitting, marked as a sample
here = os.path.dirname(os.path.abspath(__file__))
answers = json.load(open(os.path.join(here, "..", "example", "answers.json"), encoding="utf-8"))
text, refusal = mk.cut(answers)
check("example answers cut clean", text is not None)
check("example jacket names its wearer", "Mara Ellison" in text)
check("example jacket carries the sample mark on its face", "SAMPLE JACKET" in text)
check("example jacket carries her lesson", "started the night before" in text)
check("example jacket carries her miss move", "before they find it" in text)

# the cut is deterministic — same answers, same jacket
text2, _ = mk.cut(answers)
check("re-cut is identical", text == text2)

# the functional pack RUNS (David, 2026-12-26 15:06): the maker's
# output is code — checks execute, a failed check fires the miss
# as behavior, notes and runs land in a ledger
import subprocess
import tempfile

with tempfile.TemporaryDirectory() as td:
    pack_dir = os.path.join(td, "pack")
    r = subprocess.run([sys.executable, os.path.join(here, "minijacket_maker.py"),
                        "cut", os.path.join(here, "..", "example", "answers.json"), pack_dir],
                       capture_output=True, text=True)
    check("pack cuts", r.returncode == 0 and os.path.exists(os.path.join(pack_dir, "jacket.py")))
    run_file = os.path.join(here, "..", "example", "run.json")
    r = subprocess.run([sys.executable, os.path.join(pack_dir, "jacket.py"), "check", run_file],
                       capture_output=True, text=True)
    check("the example's checks execute clean", r.returncode == 0 and r.stdout.count("PASS") == 3)
    ledger = open(os.path.join(pack_dir, "ledger.jsonl"), encoding="utf-8").read()
    check("the run lands in the ledger", '"check-run"' in ledger)
    bad = os.path.join(td, "bad.json")
    json.dump({"Oven timer is set before the tray, never after": "fail"}, open(bad, "w"))
    r = subprocess.run([sys.executable, os.path.join(pack_dir, "jacket.py"), "check", bad],
                       capture_output=True, text=True)
    check("a failed check fires the miss as behavior", r.returncode == 1 and "before they find it" in r.stdout)
    ledger = open(os.path.join(pack_dir, "ledger.jsonl"), encoding="utf-8").read()
    check("the miss is stamped in the ledger", '"miss"' in ledger)

print("FAILURES: %d" % len(FAILS))
sys.exit(1 if FAILS else 0)
