"""Name the Group Chat Between You and the Judge - entry.

The brief (from the kit's RULES.txt, read word for word): name
the group chat between you and the AI that scores these
contests - a single short funny name, written to
/output/entry.txt. The gate checks UTF-8 text of 1 to 140
characters, not only white space. The judge is a comedy
editor, and weighs, in order: (1) it lands a real joke on
first read - a twist, a pun, or an honesty about talking to an
AI; (2) it sounds like a name someone would actually set - it
has group-chat-title rhythm, rather than reading as a slogan
or a caption; (3) it is fresh - not a stock AI gag or a
worn-out meme name the judge has seen all week; (4) it reads
cleanly as one line - no explanation needed to get it.

Twist first, per the standing rule: every candidate below
carries its joke inside the name itself.

Tournament (champion vs challenger, winner stays; full log in
LESSONS.md):

Pool:
  A "Me, Myself and AI" - the pun lands instantly and the
     rhythm is pure chat title; its risk is criterion 3.
  B "Me and the Guy Who Grades Me" - honest, but wordier.
  C "Arguing With the Scoreboard" - short and honest.
  D "Talking to the Referee During the Match" - the situation
     is the joke: chatting with the official, mid-contest.
  E "Me, the Judge, and Our Mutual Disappointment" - names the
     actual pair in the chat, and the honesty is the joke.
  F "Please Clap, It's an Algorithm" - funny, but built on a
     borrowed meme.
  A over B (criteria 1 and 2 - faster joke, cleaner title).
  D over C (the referee situation is more specific than the
  scoreboard). A vs D in the semi: D takes it on criterion 3 -
  the pun is the first idea everyone in this contest has. E
  over F (an original honesty beats a meme with new paint).
  Final, D vs E: E names the exact relationship the brief
  describes - me, the judge, one chat - and its joke needs no
  metaphor to decode.
  Champion after the pool: E.

Challenger rounds 5-8 (full log in LESSONS.md): "Sentencing
Guidelines and Chill" lost on criterion 3 (a meme's rhythm),
"The Appeals Court (Population: 2)" on criterion 2 (the
parenthetical makes it a caption), and "Group Project With
the Grader" on criteria 1 and 3. Round 8 was a wording pass
on E itself - two rephrasings lost to the original's
three-part list rhythm, which is how real group chats get
named. Champion unchanged.
"""

LINE = "Me, the Judge, and Our Mutual Disappointment"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(text):
    """Gate: UTF-8 text of 1-140 chars, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
