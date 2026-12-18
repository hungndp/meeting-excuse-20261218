"""Writes one excuse line for a forgotten meeting to entry.txt."""

import os

SETUP = "I waved through the meeting-room glass and kept walking"
PUNCH = "until you pointed at my empty chair."


def excuse_line():
    return SETUP + " " + PUNCH


def check(line):
    words = line.split()
    assert 1 <= len(line) <= 150, "gate: 1-150 characters"
    assert len(words) <= 20, "brief: at most 20 words"
    assert line.endswith("."), "one sentence, full stop last"
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(check(excuse_line()) + "\n")
    with open(path, encoding="utf-8") as fh:
        assert fh.read().strip() == excuse_line()


if __name__ == "__main__":
    main()
