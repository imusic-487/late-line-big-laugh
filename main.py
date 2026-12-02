"""Late Line, Big Laugh: write one funny late-to-work excuse to /output/entry.txt.

Candidates considered (judged on the 5 published criteria, in order):
1. "My alarm went off, I hit snooze, and my bed filed a counter-offer I couldn't refuse."
   - On-subject and fresh, but the bed-as-negotiator twist is a familiar gag.
2. "Traffic was fine - my car just decided to take a mental health day without telling me."
   - Punchy, but "mental health day" for a car is a retold office joke.
3. "I left on time, but my GPS took the scenic route through my own bad decisions."
   - Decent twist, but GPS jokes are stock.
4. "My shower ran long because the water and I needed to have a serious talk about my life choices."
   - Too long and wordy; the joke arrives late.
5. "I got stuck behind a school bus, a funeral procession, and my own poor life choices, in that order."
   - CHOSEN. On-subject, straight-faced and believable (a boss has heard the
     first two), the third item escalates the list into self-blame, the
     "in that order" kicker lands the twist in the line itself, and at
     99 characters it reads in one breath.
"""

import os

ENTRY = "I got stuck behind a school bus, a funeral procession, and my own poor life choices, in that order."


def get_entry() -> str:
    """Return the chosen one-line late-to-work excuse."""
    return ENTRY


def validate_entry(text: str) -> str:
    """Enforce the gate: UTF-8 text, 1-140 chars, not only whitespace."""
    if not text or text != text.strip() or not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 non-whitespace characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    entry = validate_entry(get_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
