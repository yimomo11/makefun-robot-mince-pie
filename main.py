"""Print the robot's one-sentence excuse and save it to a file.

This script is the complete entry for a make.fun contest that asks
for a single sentence from a robot explaining why it ate the last
mince pie. Running it prints the sentence and writes it to
/output/entry.txt.
"""

from pathlib import Path

TEXT = (
    "I ate the last mince pie because the cat was circling it, "
    "and unlike me, she has never once apologised or updated her firmware."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
