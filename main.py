"""Write the winning warning label to /output/entry.txt.

Gate: one line of plain text, 1-180 chars, at most 25 words.
"""

import os

LABEL = "WARNING: This unit has been '5 minutes away' for 40 minutes, so do not wait outside."


def main():
    assert 1 <= len(LABEL) <= 180, "label must be 1-180 chars, got %d" % len(LABEL)
    assert len(LABEL.split()) <= 25, "label must be at most 25 words"
    assert "\n" not in LABEL, "label must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LABEL + "\n", "written file does not match the label"
    print("wrote /output/entry.txt (%d chars, %d words)" % (len(LABEL), len(LABEL.split())))


if __name__ == "__main__":
    main()
