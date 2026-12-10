"""Phone Dies at 1%: One-Line Joke Contest - make.fun entry.

Writes one joke line to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only white space.
"""

import os

# The winning line, kept in two parts at its natural turn:
# the framed sunset (the height of the moment) and the death
# that turns the camera screen into a mirror instead of a photo.
LINE_PARTS = [
    "At 1%, I frame the sunset perfectly,",
    " then my phone dies and the camera becomes a mirror.",
]


def build_entry():
    # Join without adding spacing: part two carries its leading space,
    # so the assembled line keeps exactly one space after the comma.
    return "".join(LINE_PARTS).strip()


def check_entry(entry):
    assert entry.strip(), "entry must not be only whitespace"
    assert 1 <= len(entry) <= 140, "entry must be 1-140 characters"
    assert entry.isascii(), "plain ASCII so char and byte counts agree"
    assert len(entry.encode("utf-8")) == len(entry)
    assert "\n" not in entry, "entry must be one line"
    for phrase in ("At 1%", "frame the sunset", "becomes a mirror"):
        assert phrase in entry, phrase


def main():
    entry = build_entry()
    check_entry(entry)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
