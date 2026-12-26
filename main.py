"""Write one text message from an empty desk mug at 3 PM."""

from pathlib import Path

MESSAGE = (
    "3 PM, still empty since noon. I am not a mug anymore, I am a ceramic "
    "paperweight with abandonment issues. Refill me before I tell the "
    "stapler everything."
)


def main() -> None:
    if not 1 <= len(MESSAGE) <= 160:
        raise ValueError("Message must contain between 1 and 160 characters.")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(MESSAGE, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != MESSAGE:
        raise RuntimeError("Written entry does not match the intended message.")


if __name__ == "__main__":
    main()
