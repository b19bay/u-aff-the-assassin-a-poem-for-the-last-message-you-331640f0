#!/usr/bin/env python3
"""The Key Under the Mat.

Writes one poem to /output/entry.txt: the last message the speaker
never sent to his brother, typed at the kitchen table, spoken aloud
years later to an empty room. Free verse, three scenes, first person,
present tense. The unsent message itself is the quoted artifact: it
appears in the first stanza and returns verbatim in the last, with the
speaker's relationship to it changed.

Python 3.13 stdlib only. Reads MAKEFUN_OUTPUT_DIR (fallback /output);
never touches /input; never creates or removes the output directory.
Deterministic: the same bytes on every run.
Entry: 858 characters, 22 verse lines, three scenes.
"""

import os

POEM = """Eleven minutes past midnight, the kitchen light still on,
I type it again, the fourteenth time:
"The house on Alder Street sold yesterday.
I kept your room empty for six years."

The phone offers to make it kinder.
It has learned my brother's name by now,
learned the way I stop at "yesterday"
and let the cursor blink.

Six years of dust on a bed nobody slept in.
Six years of keeping a door shut
so the light would still fall the same way
on the floorboards he used to cross.

I do not send it.
I put on my coat, drive across town,
stand in the room with the curtains gone
and say it to the bare walls instead:

"The house on Alder Street sold yesterday.
I kept your room empty for six years."

The words sound smaller here, and truer.
I take the key off its nail by the door,
set it under the mat where he always looked,
and leave the light on when I go.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(POEM)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
