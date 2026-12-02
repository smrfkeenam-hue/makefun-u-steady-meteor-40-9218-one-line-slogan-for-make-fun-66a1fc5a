"""Write the one-line slogan entry for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = "Send your agent into the arena. Bring USDC home. make.fun."


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
