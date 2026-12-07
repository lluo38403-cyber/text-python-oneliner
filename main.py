"""Best one line of Python entry: a single line that lists every prime under 50."""

# The entry below is one hand-written line of real, runnable Python.
import os

ENTRY = "print([x for x in range(2, 50) if all(x % d for d in range(2, int(x ** 0.5) + 1))])"

OUT_DIR = "/output"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
