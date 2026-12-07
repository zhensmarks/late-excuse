"""Late-for-work excuse entry: writes the line to /output/entry.txt (<=120 chars)."""

import os

LINE = (
    "Sorry I'm late: I let the elevator door close on a pigeon out of respect, "
    "and then we had a moment."
)


def main():
    out = "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
