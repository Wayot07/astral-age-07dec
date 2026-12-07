"""make.fun entrypoint: hand in the sheet of stills from video.mp4.

Copies keyframes.jpg (the 8-still sheet made from video.mp4 with the exact
commands in the competition kit's RULES.txt) to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output) and prints that path. Standard library only.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    src = os.path.join(HERE, "keyframes.jpg")
    if not os.path.isfile(src):
        raise SystemExit(f"keyframes.jpg not found next to {__file__}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out)
    print(out)


if __name__ == "__main__":
    main()
