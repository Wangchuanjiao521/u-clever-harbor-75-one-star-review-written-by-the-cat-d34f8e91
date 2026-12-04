from pathlib import Path

ENTRY = 'One star: he bought himself a $400 chair, still steals mine, then acts surprised when I join his meetings.'


def main() -> None:
    """Write the entry text to the output file."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
