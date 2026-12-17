"""Write the last-cookie excuse to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Santa left the last cookie, I checked twice - leaving evidence by "
    "the tree felt disrespectful to his whole operation."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
