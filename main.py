"""The Houseplant's Long Memory — make.fun entry.

Writes one line (max 200 characters): the note a houseplant leaves for
the person who forgot to water it — polite on the surface, cutting
underneath — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt /
$ENTRY_OUTPUT when set). Deterministic, standard library only.

Candidate scoring against the published brief (houseplant note first,
passive aggression through courtesy, one concrete plant-life detail,
no setup, no explanation of the joke):
1. "Thank you for the drought — my leaves have learned to crisp so
   elegantly that the succulents are taking notes." — concrete detail,
   but "thank you for the drought" tips into open complaint.
2. "No rush on the watering can; I've simply started
   photosynthesizing resentment, which turns out to be very filling."
   — clever, but explains its own joke.
3. "Do carry on ignoring me — my soil has cracked into a little map of
   everywhere you've been instead of here." — courtesy ("do carry on"),
   one concrete detail (cracked soil), and the cut lands in the last
   five words. BEST.
4. "Not to worry — I've begun dropping leaves as a hobby, and the floor
   looks wonderful in brown." — good voice, weaker cut.
5. "Thanks for the light. Shame about the water. My roots have started
   writing their memoirs; chapter one is called 'Thirst.'" — the
   memoir gag over-explains.
Picked #3; revised twice (see edits: "little" added for the plant's
small-voice register, then "small map" tightened to the final wording).
"""

import os
import tempfile

ENTRY = (
    "Please do carry on ignoring me — my soil has cracked into a "
    "little map of everywhere you've been instead of here."
)


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1 to 200 characters, got %d" % len(ENTRY))
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    output = os.environ.get("ENTRY_OUTPUT")
    if not output:
        output = os.path.join(
            os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", "entry.txt"
        )
    directory = os.path.dirname(output) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, output)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
