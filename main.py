from pathlib import Path

ENTRY = 'One star: he bought himself a $400 chair, still steals mine, then acts surprised when I join his meetings.'

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
