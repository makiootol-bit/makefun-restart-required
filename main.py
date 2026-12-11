#!/usr/bin/env python3
"""Make.fun entry: Restart Required to Update: The Honest One-Line Popup.

Writes exactly one brutally honest restart popup, one line, to
output/entry.txt. Runs twice must produce identical bytes: fixed string
only, no random, no time, no network, no environment input.

Why this wording works:
- The popup voice stays polite and reassuring ("lovingly restore"),
  which makes the quiet betrayal in the second half land harder.
- Concrete numbers do the scene-setting: 40 unsaved tabs is a
  believable, slightly embarrassing browser, and 9:03 a.m. is the
  oddly specific hour when the loss is actually discovered.
- The half-finished visa application is the one tab that mattered,
  so losing exactly that one — while everything trivial survives —
  is the absurd-but-true twist.
- The punchline is withheld until the final two words, 'New Tab.',
  quoted exactly as the browser would label the empty replacement.
"""
import os

POPUP = "Restart required: we will lovingly restore all 40 of your unsaved tabs afterward \u2014 except the half-finished visa application, which will return at 9:03 a.m. as 'New Tab.'"
# 170 characters, 1 line, within the 199-character gate; one concrete scene
# (40 unsaved tabs, a half-finished visa application) plus one exact hour
# (9:03 a.m.) and the punchline saved for the end ('New Tab.').
# The em dash is written as a unicode escape so the source stays plain
# ASCII while the emitted text keeps the exact dash and single quotes.


def main():
    # make.fun grading expects /output/entry.txt; also support a local
    # ./output/entry.txt when /output is not writable in local testing.
    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "output", "entry.txt")]
    written = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(POPUP + "\n")
            os.chmod(path, 0o644)
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt to any output path")
    print(written)

if __name__ == "__main__":
    main()
