# START HERE — GETTING YOUR MINI TRAINING JACKET CUT

*Five steps. You do them in order, and the jacket is yours.*

## STEP 1 — READ THE CORE

**You read MAKER.md end to end, once.** It is the whole method: the six questions and why each one earns its place, the shrinking discipline, the costume rule, and the limits of a mini jacket (source: ~/workspace/your_files/the-jacket-mini/MAKER.md — "how a mini training jacket is fitted").

## STEP 2 — FILL YOUR CONFIG

**You copy wearer-config.template.json to wearer-config.json and put your own specifics in it.** Your name, and where you keep your answers file and your cut jackets. Nothing in the core changes; your work goes in the config (source: ~/workspace/your_files/the-jacket-mini/wearer-config.template.json — "This is where your work goes in the config").

## STEP 3 — ANSWER THE SIX QUESTIONS

**You print the blank form and answer it in your own words:** `python3 tools/minijacket_maker.py blank > my-answers.json`. One job. Your needs, your wants, your laws as you would say them out loud, the checks you actually run, your move on a miss, and the one lesson your record has taught you. An answer you leave open stays open on the jacket — the maker never fills a field for you (source: ~/workspace/your_files/the-jacket-mini/tools/minijacket_maker.py — "the maker never fills a field for you.").

## STEP 4 — CUT YOUR JACKET, AND WALK THE EXAMPLE FIRST IF YOU WANT THE SHAPE

**You cut it:** `python3 tools/minijacket_maker.py cut my-answers.json my-jacket.md`. If the maker refuses, it tells you why — an empty file is a costume, and it will not dress one up as a jacket. The example/ folder holds a complete fitting for an invented wearer, marked as one, so you can see the finished shape before your own answers are in (source: ~/workspace/your_files/the-jacket-mini/example/mini-jacket.md — "A SAMPLE JACKET").

## STEP 5 — WEAR IT, AND RE-CUT IT WHEN YOU CHANGE

**You run the jacket: your checks before the work, your laws at the moment of pressure, your move on a miss when the miss comes.** And when your answers change, you answer again and re-cut whole — never patch the card by hand (source: ~/workspace/your_files/the-jacket-mini/MAKER.md — "and the maker re-cuts it whole").

## CREDITS

The Mini Training Jacket Maker is part of the Jacket, by Loner (figuredave) — his page: https://github.com/figuredave · the hub: https://github.com/figuredave/the-jacket-muse — and stands under the LICENSE in this package, where the full attribution and terms live.
