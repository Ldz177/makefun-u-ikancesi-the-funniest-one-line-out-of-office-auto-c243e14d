"""Write one out-of-office auto-reply line to entry.txt.

Deterministic, no trailing newline: the joke escalates urgent ->
non-urgent -> Dave, and lands on Dave learning of his promotion
from this very auto-reply.
"""
import os
from pathlib import Path

LINE = (
    "Away until Tuesday: urgent issues go to Dave, non-urgent issues "
    "also go to Dave, and Dave is learning this from my auto-reply."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
