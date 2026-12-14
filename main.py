#!/usr/bin/env python3
"""A dying battery delivers its verdict in a single sentence.

This program exists for make.fun's phone-battery bounty. When the
grader runs it, the whole job is deliberately small: place one
fixed line of text into the output file the scorer reads, and do
nothing else that could surprise a sealed, offline environment.

The sentence is told from the battery's point of view. At three
percent, a battery is past polite small talk. Its owner burned
that final sliver of charge on video of a cat snubbing a pricey
toy in favor of the cardboard box it shipped in, and the battery
has kept the receipt. The comedy lands because the accusation is
specific: the amount, the percentage, and the box.

Everything here uses only the Python standard library. There is
no network access, no reading from standard input, and nothing is
printed for a human. The output directory itself is treated as
read-only infrastructure owned by the grader; this code opens
only the entry file inside it, writes UTF-8 bytes, and then reads
the file back to prove the bytes on disk match the intended line.
"""

# The one line this entry submits. Keep it as a single literal so
# the byte count and word count below stay easy to audit by eye.
ENTRY_TEXT = "You spent my last 3% filming your cat ignore a $40 toy to sit in its box."

# The scorer for this bounty reads exactly this path. It is a
# constant rather than an argument because the grader launches the
# program with no arguments and a closed stdin.
DESTINATION = "/output/entry.txt"

# Bounds taken from the bounty rules: the line must be non-empty,
# at most two hundred characters, and no longer than twenty-five
# words. Naming them keeps the checks readable and self-documenting.
MIN_CHARS = 1
MAX_CHARS = 200
MAX_WORDS = 25


def check_gate(text):
    """Raise SystemExit unless *text* satisfies the bounty gate.

    Running this first, before opening any file, means a bad line
    can never reach disk. The messages quote the measured counts
    so a failure is diagnosable from the exit text alone, without
    needing to reproduce the run locally to see what went wrong.
    """
    char_count = len(text)
    if char_count < MIN_CHARS or char_count > MAX_CHARS:
        raise SystemExit(
            "entry has %d characters; allowed range is %d-%d"
            % (char_count, MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("entry is blank after stripping whitespace")
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        raise SystemExit(
            "entry has %d words; the brief allows at most %d"
            % (word_count, MAX_WORDS)
        )


def write_entry(text, path):
    """Write *text* to *path* as UTF-8 with no trailing newline."""
    handle = open(path, "w", encoding="utf-8", newline="")
    try:
        handle.write(text)
    finally:
        handle.close()


def confirm_on_disk(text, path):
    """Re-read *path* and require an exact byte-for-byte match.

    Comparing raw bytes rather than decoded text catches encoding
    surprises, partial writes, and stray newline translation.
    """
    handle = open(path, "rb")
    try:
        stored = handle.read()
    finally:
        handle.close()
    expected = text.encode("utf-8")
    if stored != expected:
        raise SystemExit("read-back mismatch: file does not hold the entry line")


def main():
    """Validate the line, write it out, then prove it landed."""
    check_gate(ENTRY_TEXT)
    write_entry(ENTRY_TEXT, DESTINATION)
    confirm_on_disk(ENTRY_TEXT, DESTINATION)


if __name__ == "__main__":
    main()
