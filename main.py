"""Last message from the windowsill, composed while still just barely alive."""
import pathlib

CLAUSES = (
    "Day 7, no water:",
    "I've written my will, named the cactus executor,",
    "and left you the brown leaf as a reminder.",
)
TEXT_MESSAGE = " ".join(CLAUSES)
assert len(TEXT_MESSAGE) <= 160


def send() -> None:
    target = pathlib.Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(TEXT_MESSAGE + "\n", encoding="utf-8")
    except OSError:
        fallback = pathlib.Path("output/entry.txt")
        fallback.parent.mkdir(exist_ok=True)
        fallback.write_text(TEXT_MESSAGE + "\n", encoding="utf-8")
    print(TEXT_MESSAGE)


if __name__ == "__main__":
    send()
