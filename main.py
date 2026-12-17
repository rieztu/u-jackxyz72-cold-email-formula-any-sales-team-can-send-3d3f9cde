#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send — make.fun entry.

Writes one reusable, copy-paste cold email formula (<=1000 chars):
subject variants, personalized opener template, one CTA, follow-up.
"""
import os

ENTRY = """SUBJECTS (pick one):
1. {{first_name}}, quick idea for {{company}}
2. Saw {{trigger}} — worth a look?
3. {{pain}} at {{company}}?
4. A 2-minute idea for {{company}}, no pitch deck

Hi {{first_name}} — saw {{trigger: launch / hire / post}} at {{company}}. Teams like {{peer}} usually hit {{pain}} when {{situation}}; {{product}} fixes it by {{mechanism}}, so you get {{outcome}} without {{usual_tradeoff}}.

Worth a look? Reply "send" and I'll share a 3-line teardown made for {{company}} — no call needed.

— {{sender}}, {{role}} at {{product}}
P.S. Wrong person? Point me to whoever owns {{area}} and I'll close the loop.

FOLLOW-UP (day 3):
Subject: Re: {{chosen_subject}}
{{first_name}}, floating this up — want the 3-line teardown, or should I close the loop? Either answer helps. — {{sender}}"""


def main() -> None:
    assert len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        print(ENTRY)


if __name__ == "__main__":
    main()
