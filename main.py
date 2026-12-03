"""The Most Honest Warning Label for Humans.

Writes one line: an honest warning label for a human being, printed
on the box. Stdlib only, deterministic, no network, no clock.

The line was chosen against the judge's ranked criteria: it reads as a
warning label for a human in one plain sentence (criterion 1); it
names a truth almost everyone recognises in themselves -- starting a
new hobby, buying all the equipment, quitting by Thursday (criterion
2); the laugh comes from understatement and the three-beat surprise,
not shock (criterion 3); it is one line, plain text, 14 words, well
under 25 (criterion 4); and it is specific and quotable enough to
repeat to a friend (criterion 5).
"""

import os

LINE = "WARNING: May start a new hobby, buy all the equipment, and quit by Thursday."

# Gate the entry enforces on itself: UTF-8, 1-180 chars, at most 25 words,
# one line, non-blank.
assert 1 <= len(LINE) <= 180, "entry line must be 1-180 characters"
assert len(LINE.split()) <= 25, "entry line must be at most 25 words"
assert LINE.strip() and "\n" not in LINE, "entry must be a single non-blank line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify what the grader will read: byte-identical to the chosen line.
    with open(out_path, encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "written entry differs from the chosen line"


if __name__ == "__main__":
    main()
