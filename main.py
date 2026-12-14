"""The Honest Excuse: one line a boss might actually accept."""

import os

LINE = (
    "Sorry \u2014 I opened it to fix one sentence, spent forty minutes "
    "choosing between two commas, and missed the deadline picking "
    "the wrong one."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
