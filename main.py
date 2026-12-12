"""Your wallet, the day after payday: one honest line.

Payday did not go on a spree. It renewed a storage unit full of
decisions the owner no longer wants to look at, and the wallet is
left curating them on $9.27. Deterministic by design: one line,
printed exactly, every run.
"""

import os

LINE = (
    "Payday renewed the $164.50 storage unit: one hated couch, "
    "skis used once, and four boxes labeled 'misc' — I'm $9.27, "
    "curator of a museum of former decisions."
)


def main() -> None:
    # The brief caps the line at 200 characters; fail loudly in
    # development rather than ever printing an over-long entry.
    assert len(LINE) <= 199, len(LINE)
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
