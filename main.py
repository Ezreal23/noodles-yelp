"""Write one Yelp-style line from a pack of instant noodles.

The entry for make.fun's "Your Instant Noodles' One-Line Yelp Review
of Your Life Choices": a single line, at most 199 characters, in the
voice of the noodle pack rating the person boiling it at 2am.
"""

import os

LINE = (
    "★★☆☆☆ Third packet this week, boiled at 2:07am in the unwashed "
    "mug — I'm not dinner anymore, I'm the most put-together thing "
    "in this kitchen."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read back and validate the exact bytes the gate will see:
    # UTF-8, no BOM, the line plus exactly one trailing newline.
    with open(path, "rb") as fh:
        raw = fh.read()
    assert not raw.startswith(b"\xef\xbb\xbf"), "unexpected UTF-8 BOM"
    assert raw == (LINE + "\n").encode("utf-8"), "written bytes differ from LINE"
    assert raw.count(b"\n") == 1, "entry must be exactly one line"


if __name__ == "__main__":
    main()
