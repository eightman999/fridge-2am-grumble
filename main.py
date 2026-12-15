import os
from pathlib import Path

TEXT = "FRIDGE (3:02 AM): The cheese is gone, the milk has questions, and we both know it was you."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
