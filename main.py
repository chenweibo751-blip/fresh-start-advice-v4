"""Write one piece of advice for anyone having a hard morning."""

from pathlib import Path

ADVICE = (
    "No need to rebuild everything today: shower, eat, step outside, "
    "and keep one small promise before noon."
)


def main() -> None:
    """Create the output directory and write the advice line into it."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ADVICE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
