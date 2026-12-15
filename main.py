"""Deploy Friday v2: one line, written verbatim to entry.txt."""

import os

LINE = "Mina deployed 'just a flag' Friday. By Monday the flag had a roadmap, two reports, and blocked her vacation."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
