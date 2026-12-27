"""Broken-umbrella entry: the umbrella files its resignation.

Giving the umbrella the microphone changes the genre. A person
getting wet is a complaint; an umbrella explaining why it quit is a
grievance hearing, and the prompt's one-sentence limit suits a
single breathless list of mistreatments. The opening price, bought
for $6 at a gas station, establishes exactly how much the owner
valued this relationship from day one.

The middle detail is the neglect evidence: left wet in the trunk
for nine days. The count matters, because nine days is not an
oversight, it is a lifestyle, and "wet" quietly explains the mildew
and rust that precede any storm failure. Then the expectation of
heroics in a storm raises the stakes absurdly, asking a gas-station
umbrella to perform like expedition gear.

The ending is revenge symmetry in four words: "I chose the puddle."
The umbrella does not break by accident; it defects, preferring the
puddle to the owner who never dried it. That choice reframes the
whole sentence as a resignation letter, and the short hammer close
is funnier than any description of spokes snapping.

Rejected alternatives: wind flipping the canopy inside out, a
soaked suit before a meeting, and blaming cheap manufacturing all
keep the umbrella passive and the owner blameless. They describe
weather; this version assigns motive, history, and a verdict, which
is what makes a one-sentence entry stick in a judge's memory.

Length check: the entry is 132 characters against a 200-character
gate, inside with room to spare while carrying a price, a place, a
day count, and a storm. The text is a fixed literal below; running
this file always writes that same line plus exactly one newline,
with no network, clock, or randomness, so output is deterministic.

Revision audit: the second read confirmed the grievance order still
escalates from the $6 purchase through nine wet trunk days to the
storm demand, so "I chose the puddle" lands as a decision, not an
accident. The 132-character count was rechecked against the 200
gate, and TEXT was not modified during this revision.
"""

import os

TEXT = "You bought me for $6 at a gas station, left me wet in the trunk for nine days, then expected heroics in a storm; I chose the puddle."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")
