#!/usr/bin/env python3
"""
THE MINI TRAINING JACKET MAKER — minijacket_maker.py (NEW).

Cuts a mini training jacket for one person, from that person's
own answers. A mini training jacket is the Jacket shrunk to one
wearer's size: it carries only what the wearer will actually
use — their one job, their needs and wants, their laws in their
own words, the checks they actually run, and the one lesson
their record has taught them so far.

THE FITTING IS THE PRODUCT. The maker asks six questions, each
one load-bearing — each answer lands on the jacket as a field,
and a question whose answer would not change the jacket is not
asked:

  1. What is this jacket FOR — the one job it must help you do?
  2. What do you NEED it to protect — what must not go wrong?
  3. What do you WANT more of, that you keep not doing?
  4. What are your LAWS — the lines you do not cross, in your
     own words?
  5. When it goes wrong anyway, what is your move ON A MISS?
  6. What is the ONE LESSON your own record has taught you
     so far?

No answers, no jacket: run on an empty answers file, the maker
refuses and says why. A jacket fitted from a template without
the person's own answers is a costume, not a jacket — it looks
like the thing and carries nothing.

Verbs:
  blank                     print an empty answers form, with
                            the six questions standing in it
  cut <answers.json> [out]  cut the jacket: with no out, prints
                            the card; with a .md out, writes the
                            card; with a folder out, cuts the
                            FUNCTIONAL PACK (below)

THE FUNCTIONAL PACK. A jacket is not a pamphlet. Cut to a
folder, the maker writes a small runnable pack: jacket.py
(your laws and checks as code — the check verb executes your
declared checks against a run file of recorded outcomes, a
failed check fires your ON A MISS as behavior, and every run
and note lands in the ledger), jacket.md (the readable card),
and diary.md (your diary form). What cannot be code — your
lesson, your reasons — stands inside jacket.py as its data
and comments, not instead of it.

Answers form (JSON):
  {"format": "mini-jacket-answers/1",
   "wearer": {"name": "..."},
   "job": "...", "needs": ["..."], "wants": ["..."],
   "laws": ["..."], "checks": ["..."],
   "on_a_miss": "...", "lesson": "...",
   "sample": false}

"sample": true marks an invented wearer cut for demonstration;
the jacket carries the mark on its face.
"""
import json
import os
import sys

FORMAT = "mini-jacket-answers/1"

QUESTIONS = [
    ("job", "What is this jacket FOR — the one job it must help you do?"),
    ("needs", "What do you NEED it to protect — what must not go wrong?"),
    ("wants", "What do you WANT more of, that you keep not doing?"),
    ("laws", "What are your LAWS — the lines you do not cross, in your own words?"),
    ("on_a_miss", "When it goes wrong anyway, what is your move on a miss?"),
    ("lesson", "What is the ONE LESSON your own record has taught you so far?"),
]


def blank_form():
    return {
        "format": FORMAT,
        "_the_fitting": "Answer in your own words. Every answer lands on the jacket; "
                        "a field left empty stays visibly empty on the jacket — "
                        "the maker never fills a field for you.",
        "wearer": {"name": None},
        "job": "",
        "needs": [],
        "wants": [],
        "laws": [],
        "checks": [],
        "on_a_miss": "",
        "lesson": "",
        "sample": False,
    }


def _filled(v):
    if isinstance(v, list):
        return [x for x in v if isinstance(x, str) and x.strip()]
    return bool(isinstance(v, str) and v.strip())


def cut(answers):
    """Returns (jacket_text, None) or (None, refusal)."""
    if not isinstance(answers, dict):
        return None, "REFUSED: the answers are not an answers form — run `blank` for the form."
    name = ((answers.get("wearer") or {}).get("name") or "").strip()
    if not name:
        return None, ("REFUSED: the answers carry no wearer's name. "
                      "A jacket with nobody's name on it is a costume, not a jacket.")
    job = (answers.get("job") or "").strip()
    needs = _filled(answers.get("needs") or [])
    wants = _filled(answers.get("wants") or [])
    laws = _filled(answers.get("laws") or [])
    checks = _filled(answers.get("checks") or [])
    if not job and not needs and not wants and not laws and not checks:
        return None, ("REFUSED: the answers file is empty — no job, no needs, no wants, "
                      "no laws, no checks. No answers, no jacket: the fitting IS the product. "
                      "Answer the six questions in MAKER.md, in your own words, and cut again.")
    on_a_miss = (answers.get("on_a_miss") or "").strip()
    lesson = (answers.get("lesson") or "").strip()

    def block(label, items):
        if isinstance(items, list):
            return " · ".join(items) if items else "NOT STATED YET — yours to answer"
        return items if items else "NOT STATED YET — yours to answer"

    lines = ["# MINI TRAINING JACKET — %s" % name, ""]
    if answers.get("sample"):
        lines.append("*A SAMPLE JACKET — the wearer is invented for this example, "
                     "and the answers are a sample fitting. The cut is real.*")
        lines.append("")
    lines.append("**FOR:** %s" % block("FOR", job))
    lines.append("**NEEDS:** %s" % block("NEEDS", needs))
    lines.append("**WANTS:** %s" % block("WANTS", wants))
    lines.append("**BINDS — your laws, in your words:** %s" % block("BINDS", laws))
    lines.append("**YOUR CHECKS:** %s" % block("CHECKS", checks))
    lines.append("**ON A MISS:** %s" % block("ON A MISS", on_a_miss))
    lines.append("**LESSON SO FAR:** %s" % block("LESSON", lesson))
    lines.append("")
    lines.append("*Cut by the Mini Training Jacket Maker from %s's own answers. "
                 "When your answers change, your jacket is re-cut — never patched by hand.*" % name)
    return "\n".join(lines) + "\n", None


PACK_TEMPLATE = '''#!/usr/bin/env python3
"""
MY MINI TRAINING JACKET (FUNCTIONAL) — __NAME__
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
ANSWERS = __ANSWERS__
NAME = ANSWERS["wearer"]["name"]
LAWS = ANSWERS.get("laws") or []
CHECKS = ANSWERS.get("checks") or []
ON_A_MISS = ANSWERS.get("on_a_miss") or ""
LESSON = ANSWERS.get("lesson") or ""


def _stamp(entry):
    entry["at"] = datetime.now().isoformat(timespec="seconds")
    with open(LEDGER, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\\n")


def card():
    lines = ["# MINI TRAINING JACKET — " + NAME, ""]
    lines.append("FOR: " + (ANSWERS.get("job") or "NOT STATED YET"))
    for label, key in (("NEEDS", "needs"), ("WANTS", "wants"), ("BINDS — my laws", "laws"), ("MY CHECKS", "checks")):
        vals = ANSWERS.get(key) or []
        lines.append("%s: %s" % (label, " · ".join(vals) if vals else "NOT STATED YET"))
    lines.append("ON A MISS: " + (ON_A_MISS or "NOT STATED YET"))
    lines.append("LESSON SO FAR: " + (LESSON or "NOT STATED YET"))
    return "\\n".join(lines) + "\\n"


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
'''


def render_pack(answers, card_text):
    """The functional pack: {filename: text}. The jacket.py is
    generated from the wearer's own answers and import-verified
    by the maker before the pack is written."""
    jacket_py = PACK_TEMPLATE.replace("__NAME__", answers["wearer"]["name"]).replace("__ANSWERS__", repr(answers))
    diary = ("# MY DIARY — %s\n\n*One entry per note, written as it happens — the goods and the bads. "
             "`jacket.py note <text>` stamps an entry into ledger.jsonl beside this form; this page is "
             "the form the entries take when I read them back.*\n\n"
             "## THE FORM\n\n- **at** — when it happened\n- **kind** — note · check-run · miss\n"
             "- **what stands** — what the record shows, in my own words\n" % answers["wearer"]["name"])
    return {"jacket.py": jacket_py, "jacket.md": card_text, "diary.md": diary}


def main(argv):
    if len(argv) < 2:
        print("NOT-RUN: usage — blank | cut <answers.json> [out.md | out-folder]")
        return 2
    if argv[1] == "blank":
        print(json.dumps(blank_form(), indent=2))
        return 0
    if argv[1] == "cut" and len(argv) in (3, 4):
        try:
            answers = json.load(open(argv[2], encoding="utf-8"))
        except FileNotFoundError:
            print("NOT-RUN: no answers file stands at %s" % argv[2])
            return 2
        except Exception as e:
            print("NOT-RUN: the answers file does not read as JSON (%s)" % e)
            return 2
        text, refusal = cut(answers)
        if refusal:
            print(refusal)
            return 1
        if len(argv) == 4 and not argv[3].endswith(".md"):
            import importlib.util
            import tempfile
            pack = render_pack(answers, text)
            # verify before writing: a jacket that fails to run is not a jacket
            with tempfile.TemporaryDirectory() as td:
                probe = os.path.join(td, "jacket.py")
                open(probe, "w", encoding="utf-8").write(pack["jacket.py"])
                spec = importlib.util.spec_from_file_location("pack_probe", probe)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                assert mod.card().startswith("# MINI TRAINING JACKET")
            os.makedirs(argv[3], exist_ok=True)
            for fname, content in pack.items():
                open(os.path.join(argv[3], fname), "w", encoding="utf-8").write(content)
            print("CUT PACK: %s (jacket.py · jacket.md · diary.md)" % argv[3])
        elif len(argv) == 4:
            open(argv[3], "w", encoding="utf-8").write(text)
            print("CUT: %s" % argv[3])
        else:
            print(text, end="")
        return 0
    print("NOT-RUN: usage — blank | cut <answers.json> [out.md | out-folder]")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
