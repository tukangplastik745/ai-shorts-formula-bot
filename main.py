#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention: entry.

Writes one Shorts formula to /output/entry.txt for the make.fun
competition u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.
The formula is applied beat by beat to the sponsor's example Short,
"I Let My AI Farm a Testnet While I Slept": the sleeper wakes at 06:00
to a balance that moved overnight, and the video replays the night's
three check-ins (02:00, 03:30, 05:00), one of which failed.

Draft pass — the formula scored against the judge's five criteria:

1. It is a formula, not a review: hook template, caption system,
   retention beat map and tool chain, all applied to the example.
2. Hook lock: the first frame is the 06:00 alarm with the balance
   hidden, the first line is "it moved overnight", and the open loop
   is the unseen number — how much, and from which check-in.
3. Caption system: word-by-word captions, with only the money words
   (the $ amounts) bolded, so the eye is dragged to the payoff numbers
   and nothing else competes with them.
4. Retention map: beats at 0:02 (the night log begins), 0:18 (the
   03:30 check-in FAILED — a mid-video problem that re-opens the
   loop), a re-hook every 6 seconds, and an ending that pays the loop
   off with the revealed balance and plants tomorrow's question.
5. Tool chain: CapCut for captions, ElevenLabs for the voice, Sora
   for the clips — named tools for each stage, and a series rule
   (same alarm, new $ daily) that makes the formula rerun as-is
   tomorrow.

The gate is 280 characters, so every clause above is compressed to
its shortest working form; nothing in the line is decoration.

Revision pass: the writer now checks the formula against the gate
(1-280 chars) before writing, and writes atomically — a temp file
renamed into place, set to mode 0644 before the rename so the grader,
which reads /output/entry.txt as a different user, can always read
it. The formula text is unchanged.
"""

import os

FINAL_LINE = (
    "Hook: 06:00 alarm, balance hidden—'it moved overnight.' "
    "Captions: word-by-word, bold $ only. "
    "Beats: 0:02 log 02:00/03:30/05:00, 0:18 03:30 fail, re-hook every 6s, "
    "end: balance + tomorrow's Q. "
    "Tools: CapCut captions, ElevenLabs voice, Sora clips. "
    "Series: same alarm, new $ daily."
)


def main() -> None:
    assert 1 <= len(FINAL_LINE) <= 280, "formula outside the gate"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FINAL_LINE)
    # A temp file created under a restrictive umask keeps its mode
    # through the rename; set the final mode explicitly so the file
    # lands readable.
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    with open("/output/entry.txt", "rb") as f:
        written = f.read().decode("utf-8")
    assert written == FINAL_LINE, "written formula differs from the line"


if __name__ == "__main__":
    main()
