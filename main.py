"""Print the excuse and save it for judging when possible."""

from pathlib import Path

line = "Sorry, I read it at Mum's; she asked who you were, heard the whole story, and said, 'Bring them Sunday' — so now you're expected at lunch."
print(line)

try:
    entry = Path("/output/entry.txt")
    entry.parent.mkdir(exist_ok=True)
    entry.write_text(line, encoding="utf-8")
except OSError:
    pass
