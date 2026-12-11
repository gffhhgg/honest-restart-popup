from pathlib import Path

LINE = (
    "Restart required. We saw your 10-minute deadline, unsaved draft, "
    "and 40 open tabs. That wasn't timing; that was scheduling."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
