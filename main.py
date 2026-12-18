"""Cat's Out-of-Office — a one-line auto-reply left by the cat.

The brief asks for the funniest single-line out-of-office message a cat
would leave while its owner is on vacation. It should fit the subject,
land as humour, and unmistakably sound like a cat rather than a generic
office worker, with enough punch and freshness to survive pairwise
comparison against other one-liners.

Candidates I weighed before settling:

1. "Out of office until the human returns; the sunbeam moves at noon,
   the bowl empties at six, and I accept no meetings that interrupt
   either."
   Charming, and the sunbeam-versus-bowl diary is very cat, but it reads
   like a schedule rather than a joke. The last clause explains instead
   of snapping shut.

2. "For urgent matters, stare at the empty food bowl and reconsider
   your priorities; I will respond at 3 a.m. by sprinting across your
   face."
   The 3 a.m. sprint is a strong image, yet the setup is long, the
   empty bowl points at neglect rather than authority, and "your face"
   only works if the reader is the absent owner.

3. "I am unavailable until further notice, currently supervising the
   house from inside a cardboard box that is definitely too small
   for me."
   The too-small box is fresh and visual, but "supervising" is doing
   quiet work and there is no consequence for anyone who writes in.
   It is a portrait, not an auto-reply.

4. "The human is on vacation, so I am temporarily in charge: all
   requests will be ignored from the warm spot on the sofa, exactly
   as before."
   Close. "Exactly as before" is the right deadpan twist — nothing has
   actually changed. But "warm spot on the sofa" is soft, and ignoring
   requests is what every out-of-office joke already promises.

5. "Out of office: the human is on vacation, the bowl is only half
   full, and I will be conducting all further business at 3 a.m.
   across the hallway at full speed."
   Two good cat details, but they compete. Half-full bowl plus zoomies
   splits the laugh instead of stacking it.

The winner keeps candidate 4's power grab, swaps the sofa for the
owner's own pillow — a small, specific act of occupation every cat
owner recognises — and ends on a threat with a picture attached:
urgent things get knocked off the counter. Three beats, one breath:
vacation, promotion, consequences. It never mentions email, meetings,
or returning on Monday, so it cannot be mistaken for a human worker
wearing cat ears, and the final clause is the punch rather than an
explanation trailing after it.
"""

import os
from pathlib import Path

LINE = (
    "Out of office: the human is on vacation, so I'm in charge — "
    "asleep on their pillow, and all urgent matters will be knocked "
    "off the counter and reviewed from the floor."
)


def main() -> None:
    # Format rules from the brief: exactly one line, at most 280 chars.
    assert LINE.strip() == LINE, "line must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 0 < len(LINE) <= 280, f"line is {len(LINE)} chars, limit is 280"

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
