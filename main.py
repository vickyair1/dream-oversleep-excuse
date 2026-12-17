from pathlib import Path

EXCUSE = (
    "Sorry I'm late — I dreamed I overslept, woke up relieved, "
    "and celebrated by oversleeping for real."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140
    assert "\n" not in EXCUSE and EXCUSE.strip() == EXCUSE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
