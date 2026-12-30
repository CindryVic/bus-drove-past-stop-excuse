"""One-sentence excuse, spoken by the bus itself.

The joke has to land in a single line, so the sentence stacks three
specific, everyday details a bus would actually care about: a passenger
doing something alarming in seat four, a traffic light the driver is
racing, and brakes that have mentally clocked off for the depot.
It stays in the bus's own voice the whole way through, because an
excuse told from the rider's side would sink the entry.
"""

import os

SENTENCE = (
    "Sorry, I saw you, but seat four just opened a durian, my driver "
    "was chasing the last green light, and my brakes had already "
    "clocked off and gone home to the depot."
)


def check(sentence):
    """Guard the one-sentence contract before anything is written."""
    assert 1 <= len(sentence) <= 200, len(sentence)
    assert sentence.endswith("."), "must end with a full stop"
    body = sentence[:-1]
    assert "." not in body, "exactly one sentence, no extra full stops"
    assert "!" not in sentence and "?" not in sentence
    assert "\n" not in sentence, "one line only"
    return sentence


def main():
    line = check(SENTENCE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
