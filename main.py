"""One-line excuse entry.

The joke is built like a tiny incident report: a returned wallet, a
photograph with a very specific job, and a neighbour who treats the
discovery as a print order rather than an insult. This program simply
writes that single line to the output file the grader expects.
"""

import os
import stat
from pathlib import Path

# The excuse itself. Kept on one physical line in the output, under the
# competition's 200-character ceiling.
LINE = (
    "Mrs. Petrov returned my wallet at 8:02, opened it to prove it was mine, "
    "found the photo of her husband I use to scare raccoons, and spent "
    "23 minutes ordering copies for her tomatoes."
)


def main() -> None:
    """Write the line, make it world-readable, and verify the round trip."""
    assert len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)

    # Read it back rather than trusting the write: the file on disk is
    # what gets judged, so that is what gets checked. Mrs. Petrov would
    # insist on seeing the evidence before ordering copies of it.
    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE + "\n", "entry.txt does not match the intended line"
    assert stat.S_IMODE(entry_path.stat().st_mode) == 0o644

    print(LINE)


if __name__ == "__main__":
    main()
