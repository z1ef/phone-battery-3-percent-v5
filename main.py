#!/usr/bin/env python3
"""Entry for make.fun bounty u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.

program/v1 file channel: writes the one-line battery verdict to
/output/entry.txt as UTF-8. Deterministic, standard library only, no
network, no stdin/stdout use, and never touches /output itself.

v5 voice: one beat, one absurd concrete image. The battery's last 3%
died filming a cat ignore a $40 toy to sit in its box; the verdict
is the spending itself, and the line ends on the box.
"""

LINE = (
    "You spent my last 3% filming your cat ignore a $40 toy "
    "to sit in its box."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check before writing: the sealed scorer needs UTF-8
    # text of 1-200 characters, and the brief caps the line at 25
    # words. Fail loudly here rather than ship an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"entry line is {len(LINE)} characters; gate needs 1-200")
    if len(LINE.split()) > 25:
        raise SystemExit(f"entry line is {len(LINE.split())} words; brief caps at 25")
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    # Read-back validation: confirm the file on disk holds exactly the
    # intended line, so a truncated or mangled write fails here
    # instead of reaching the gate as a silent invalid entry.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
