"""One Line, Real Laughs: Life With AI Assistants.

Gate: /output/entry.txt must contain a single funny line about daily
life with AI assistants, 1-140 characters.

Judge criteria (pairwise): humor first, originality next; avoid stock
jokes; a specific, lived-in detail plus a twist in the last words;
short enough to land in one breath.

Eight candidates drafted and judged:
1. "I asked my AI to make me more spontaneous, so it scheduled
   spontaneity for Thursday at 4:00."
   Clean twist, but scheduled-spontaneity is a well-worn gag.
2. "My AI knows my coffee order, my calendar, and my excuses - I'm
   now just the intern in my own life."
   Good closer, list setup is a little generic.
3. "My assistant apologized so politely for being wrong that I spent
   twenty minutes comforting it."
   Sweet and specific, but the laugh is soft rather than sharp.
4. "I told my AI 'surprise me' and it reorganized my files
   alphabetically by regret."
   Vivid image, slightly surreal rather than daily-life true.
5. "My AI finishes my sentences so well that my wife now asks it
   what I meant."
   Relatable, but sentence-finishing is a stock AI joke.
6. "I outsourced remembering birthdays to my AI, then forgot to
   thank it on its launch day."
   Neat loop, depends on a launch day most readers never had.
7. "My AI drafts my apologies, plans my dates, and picks my gifts -
   my girlfriend just thanked it for being so thoughtful."
   Strong specific list and twist; a touch long and list-heavy.
8. "I have an AI for email, one for notes, one for ideas - today
   they held a meeting about me, without inviting me."
   The most original scene: the assistants have become coworkers
   with their own agenda, and the final three words flip the human
   from boss to excluded employee. Specific, short, one breath.

Pick: candidate 8. It is the only one that invents a new little
social world instead of riffing on a familiar AI trope, and the
exclusion lands exactly on the last words.

Revision note: first draft ended "...and I wasn't invited," which
explained the joke; tightening to "without inviting me" keeps the
twist as the final beat. A second pass dropped the extra "and"
before "one for ideas" so the three assistants tick by faster and
the meeting reveal arrives sooner, well under the 140-char gate.
"""

import os

LINE = (
    "I have an AI for email, one for notes, one for ideas - "
    "today they held a meeting about me, without inviting me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
