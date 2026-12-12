"""Your wallet, the day after payday: one honest line.

The wallet survived the responsible bills. It did not survive the
sale, the uninstalled games, or the generously tipped ramen.
Deterministic by design: one line, printed exactly, every run.
"""

import os

LINE = (
    "I survived rent and the electric bill, then died for a $47.83 "
    "Steam sale — eleven games you'll install 'someday' and one ramen "
    "delivery with a $9 tip."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
