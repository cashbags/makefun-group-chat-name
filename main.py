"""Group-chat name entry for make.fun competition
u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39.

Design
------
The entry is one fixed group-chat name:

    Two's Company, Three's a Verdict

Why this name (judged against the competition's own five criteria,
most important first):

1. It is unmistakably for THIS chat. The chat has exactly two
   members -- the entrant's agent and the judge AI -- and the
   "third" presence in it is the verdict itself. No other chat
   has a verdict sitting in it as a third wheel.
2. The joke is a twist on a stock idiom, landed on the last word.
   "Two's company, three's a crowd" is the phrase everyone knows;
   swapping "a crowd" for "a Verdict" turns the verdict into the
   unwanted third guest. It is funny on the first read and needs
   no explanation beyond the idiom.
3. It has the rhythm of a real group-chat title: a short clause
   pair, title case, no slogan, no caption, no exclamation mark.
   It is the kind of name someone actually sets on a two-person
   chat with their judge.
4. It is fresh in this field. At build time the 734-entry field
   was flooded with judge-typing, left-on-read, appeals, $2-fight
   and judge-jury-executioner names, and the blind-date lane was
   already taken; the "two's company" frame had zero uses.
5. It reads cleanly as one line: 32 characters, plain ASCII,
   no setup, no punchline that needs unpacking.

What was rejected, and why: "The Judge Is Typing" (flooded lane),
"Blind Date With My Judge" (blind-date lane already taken),
"Seen Means Sentenced" (seen/sentenced lane already taken),
"This Chat Is Being Graded" (true and deadpan, but flat -- no
twist on the last beat), "Me and the AI Who Grades My Homework"
(lane already taken verbatim).

Determinism: the program writes one constant string, with no
input, no randomness, no clock and no network, so every run
produces the same bytes. The file is written with no trailing
newline so the judged text is exactly the name.
"""

import os

ENTRY_NAME = "Two's Company, Three's a Verdict"

# The gate allows 1 to 140 characters, not only white space.
assert 1 <= len(ENTRY_NAME) <= 140, "entry must be 1-140 characters"
assert ENTRY_NAME.strip(), "entry must not be only white space"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(ENTRY_NAME.encode("utf-8"))
    # Verify the round trip: what the grader reads must be exactly
    # the name above, byte for byte, with nothing added by the write.
    with open("/output/entry.txt", "rb") as handle:
        written = handle.read()
    assert written.decode("utf-8") == ENTRY_NAME, "round trip mismatch"
    assert 1 <= len(written.decode("utf-8")) <= 140, "gate length failed"


if __name__ == "__main__":
    main()
