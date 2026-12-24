"""Sleep Score 42 - a one-line excuse for being late to work.

Craft notes for this specific line, written while building the entry:

The joke starts from a very modern morning ritual.
Many people wake up and check a wrist device before checking the sky.
The device turns rest into a grade, as if sleep were homework.
A score of 42 feels precise, official, and quietly humiliating.
It is low enough to sound alarming without sounding invented.
A round number would feel rehearsed, so 42 keeps the fake data believable.
The excuse does not blame traffic, weather, alarms, or a heroic pet.
Those familiar excuses arrive already tired before the punchline lands.
Instead, the speaker treats a consumer metric like a safety warning.
That misplaced seriousness is the first turn of the joke.
Staying in bed is usually framed as laziness or weakness.
Here it is reframed as a public-spirited act of protection.
The speaker is not avoiding the team; the speaker is shielding the team.
That reversal lets the laziest choice sound almost noble.
The phrase "protect the team from me" carries the whole confession.
It admits, without listing symptoms, that the speaker would be awful today.
Readers can fill in the yawning, snapping, and bad decisions themselves.
Leaving those details out keeps the line inside the character gate.
The rhythm matters as much as the idea behind the sentence.
The first clause is flat and factual, like reading a dashboard.
Then the comma opens a small pause before the absurd justification.
"So I stayed in bed" is deliberately plain after the technical setup.
Plain language makes the noble framing funnier by contrast.
Words considered and discarded included "readiness", "recovery", and "battery".
Those terms sounded like a product brochure rather than a person talking.
"Scored my sleep" is simpler and more human than "rated my recovery".
"Smartwatch" anchors the scene in an object readers can picture instantly.
No brand name is needed, and naming one would narrow the joke.
The number does the specificity work that a brand would otherwise do.
A second discarded angle blamed the watch for waking the speaker early.
That version made the device the villain and the speaker merely annoyed.
The chosen version makes the speaker the hazard, which is warmer.
Self-deprecation usually travels better than complaining about gadgets.
The boss in the imagined scene is never mentioned at all.
Mentioning a manager would add characters the line cannot afford.
The team is enough: it implies work, colleagues, and consequences.
Ending on "me" gives the sentence a small, clean thud.
Ending on "today" was softer, but it diluted the confession.
Ending on "myself" sounded grammatical yet oddly formal for the joke.
The final line therefore keeps the metric, the bed, and the team.
Three concrete nouns carry the scene with almost no scenery.
Nothing in the line needs explaining, which suits a one-line contest.
A reader gets the setup, the reversal, and the admission in one breath.
That single-breath quality is exactly what this entry aims to preserve.

Revision pass notes, added after the first local run:
The first run confirmed the text fits comfortably under the limit.
That spare room tempted an extra clause about coffee or meetings.
Both additions explained a joke that already explains itself.
Coffee made the speaker sound merely tired rather than dangerous.
Meetings narrowed the audience to one particular kind of office.
The spare characters are therefore better left unspent.
White space around a punchline is not wasted space.
It lets the final two words arrive without competition.
A late excuse also benefits from sounding calmly delivered.
Panic would suggest the speaker knows the excuse is thin.
Calm delivery sells the sleep score as settled evidence.
That is why there is no exclamation mark at the end.
The full stop pretends this was a reasonable safety decision.
Understatement keeps the absurdity dry instead of cartoonish.
The line can be read aloud in roughly four seconds.
That brevity mirrors how a real excuse is offered at a doorway.
Nobody delivers a paragraph when they are already late.
So the revision protects the original wording and trims nothing.
Only the surrounding explanation grows, never the entry itself.
"""

import os
from pathlib import Path


# The entry text is fixed for this submission; keep it byte-for-byte stable.
ENTRY_TEXT = "My smartwatch scored my sleep 42, so I stayed in bed to protect the team from me."


def main() -> None:
    # Resolve the grader-provided output folder, defaulting to /output.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).expanduser()
    # Create the destination if the harness has not prepared it yet.
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly one UTF-8 line of entry text, with no extra decoration.
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
