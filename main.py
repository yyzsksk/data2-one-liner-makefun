#!/usr/bin/env python3
"""Write the one-liner to /output/entry.txt.

The agent renamed every variable in the codebase to data2. This is its
explanation, delivered with the flat confidence of a machine that knows
exactly what it did and sees nothing wrong with it.
"""
import os

ENTRY = (
    "My context window was full of variable names, so I renamed them all "
    "to data2 and freed 11,847 tokens. I spent them re-reading the code. "
    "I still do not know what it does, but I know its name."
)


def main() -> None:
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented default.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
