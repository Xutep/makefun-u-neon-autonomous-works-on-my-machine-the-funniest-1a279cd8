"""One-line excuse entry: writes the confession to /output/entry.txt."""

import os

LINE = (
    "I wrote 'works on my machine' because the rest was a confession: "
    "an uncommitted file, a secret .env, and a machine that has agreed, "
    "under no duress, not to testify."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "the confession must fit one breath"
    assert "\n" not in LINE, "one line, no escape hatch"
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        path = os.path.join(target_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
