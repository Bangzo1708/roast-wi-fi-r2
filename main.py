"""One Line, No Mercy: Roast Your Wi-Fi -- round-2 rebuild.

Writes the chosen roast line to /output/entry.txt.

Creative choice
--------------
Three candidates were drafted, each from a different angle, then judged
against the brief's own criteria (hardest hit, surprise, worth repeating):

A. Full bars that lie (122 chars):
   "My Wi-Fi shows full bars and loads nothing -- it's not a connection,
   it's a museum exhibit of a signal that died years ago."
   Hits the brief's "lies about full bars" head-on and the museum
   comparison is fresh, but the sting lands on an abstract image rather
   than a lived moment.

B. The router as an ex (125 chars):
   "My Wi-Fi is the only ex that still lives in my house: it ignores me
   all day, then reconnects at 3 a.m. just to update itself."
   Strong personification and a very repeatable opener, but the betrayal
   (ignoring, then updating) is passive; the reader smiles more than
   winces.

C. Dropout mid-sentence (144 chars) -- CHOSEN:
   "My Wi-Fi drops out mid-sentence on every call, like it's too polite
   to hear me finish -- the only thing it streams reliably is my
   disappointment."
   The winner on every criterion: the complaint is the most precise and
   recognisable betrayal in the brief (a dropout at the worst possible
   second, not generic "slow Wi-Fi"); the personification turns the
   router hostile rather than merely broken; and the punchline turns the
   Wi-Fi's own verb against it -- it "streams" nothing but the owner's
   disappointment. Revised after the first test run: "too polite to hear
   me finish" replaced "can't stand hearing me finish", because
   fake-polite betrayal is the fresher, funnier personification -- the
   router does not rage-quit, it politely walks out mid-sentence. It fits one breath, needs no setup, and the last
   clause is the part a stranger repeats at dinner the next night.
   No "slower than..." cliche anywhere.

The program is deterministic: one fixed constant, no randomness, no
network, no input. It validates the line (1-180 characters, not blank,
single line) and writes it exactly, with no trailing newline, so the
file is byte-identical on every run.
"""

import os

ENTRY = (
    "My Wi-Fi drops out mid-sentence on every call, like it's too polite "
    "to hear me finish \u2014 the only thing it streams reliably is my "
    "disappointment."
)

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must not be blank or whitespace only")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY)} characters, over the {MAX_CHARS} limit"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
