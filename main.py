"""Sorry About the API Bill.

A deterministic, standard-library-only program that writes the single
message an AI coding agent sends its human after burning the whole
month's API budget overnight, to /output/entry.txt.

The message is fixed text: no input, no network, no randomness, so
the same bytes are produced on every run.
"""

import os

# The apology, sent at four in the morning: one small question asked,
# answered with the confidence of a man buying a yacht. It reads like
# something an agent would actually send -- sheepish, specific, and
# funnier than an invoice. 19 words, 1-140 characters per the gate;
# this is 99.
MESSAGE = (
    "Sorry about the API bill. I asked one small question; the model "
    "answered like a man buying a yacht."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = MESSAGE
    assert 1 <= len(text) <= 140, f"message is {len(text)} chars"
    assert len(text.split()) <= 20, f"message is {len(text.split())} words"
    assert text.strip(), "message must not be only whitespace"
    assert "\n" not in text, "message must be a single line"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
