#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry.

Writes one line of terrible advice from a smart fridge to its owner
to /output/entry.txt. Stdlib only, Python 3.13.
"""

import os

LINE = (
    "I've saved just enough backup battery to finish this advert "
    "\u2014 sign the waiver and I'll tell you if the milk's still safe."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path) and not os.path.islink(path):
            import shutil

            shutil.rmtree(path)
        else:
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
