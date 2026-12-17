"""What Your Smart Fridge Judges You For at 2 AM — make.fun entry.

Task: exactly ONE short sentence (1-180 characters) written to
/output/entry.txt — the message a smart fridge sends to the family
group chat after watching someone open its door for the FOURTH time
at 2 AM. Clean, family-friendly English. Judge (late-night comedy
writer, pairwise): instant punchline timing, relatable 2 AM
specificity, originality, quotable in a group chat, stays on premise
(fridge voice, fourth opening, 2 AM).

Three candidates drafted (each one sentence, <=180 chars):

A. "Family update, 2 AM: Dad just opened me for the fourth time, and
   the leftover chicken is requesting a restraining order."
B. "Family group chat, 2 AM: Dad's fourth visit — the cheese has now
   seen him in his underwear more tonight than Mom has."
C. "Fourth time at 2 AM, sir: I am a fridge, not a slot machine —
   yanking my door again will not make cheesecake appear."

Pairwise comparison against the judge criteria:
- A vs B: B is cheekier and very quotable, but the underwear gag
  flirts with the clean/family-friendly edge and the fridge itself
  barely speaks. A keeps the fridge as narrator ("opened me"),
  names the fourth opening outright, and lands its punchline on the
  last two words — better timing, safer, more on-premise.
- A vs C: C's slot-machine metaphor is original and specific
  (cheesecake), but it reads like a scolding to one person, not a
  broadcast to the family group chat, and "sir" is generic. A's
  "Family update" framing is exactly how a fridge would rat someone
  out to the group chat, and leftover chicken is peak 2 AM fridge
  contents. A wins on premise and relatability.
- B vs C: B is more group-chat quotable; C is cleaner and more
  fridge-voiced. Neither beats A's combination.

Winner: A. It hits every premise element in one breath — fridge
voice, fourth opening, 2 AM, family group chat — with a specific,
visual, original punchline (the chicken filing paperwork) instead of
the generic "the food hasn't changed" angle, and it is clean enough
to screenshot into any family chat.

Revision pass: added "officially" before "requesting" — one beat of
bureaucratic deadpan that makes the chicken sound like it has already
consulted a lawyer, sharpening the punchline timing without adding
a second sentence or breaking the character limit.
"""

import os

ENTRY = (
    "Family update, 2 AM: Dad just opened me for the fourth time, "
    "and the leftover chicken is officially requesting a restraining order."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
