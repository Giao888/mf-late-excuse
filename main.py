"""The funniest late excuse, in one sentence — a make.fun entry.

Writes the excuse line to entry.txt.
"""
import os

TEXT = "Sorry I'm late — my alarm clock saw my calendar for today and filed for emotional damages."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
