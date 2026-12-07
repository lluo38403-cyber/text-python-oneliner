"""Entry writer for the Best One Line of Python bounty.
One line, written exactly as given — no edits to the wording."""
import os

ENTRY = "print([x for x in range(2, 100) if all(x % d for d in range(2, int(x ** .5) + 1))])"

os.makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(ENTRY)
handle.close()
