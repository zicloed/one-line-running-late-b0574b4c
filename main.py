"""One Line: The Funniest Reason You Are Running Late Today.

Writes one short, self-contained excuse line to /output/entry.txt
(the path the grader reads), falling back to ./entry.txt when
/output is not writable, and prints the same line.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my reflection blinked first this morning, "
    "and I wasn't leaving until I won the rematch."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200
    written = False
    for path in ("/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            written = True
            break
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt")
    print(text)


if __name__ == "__main__":
    main()
