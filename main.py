"""Entry for make.fun competition u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.

Writes one text to /output/entry.txt (gate: 140 chars).
"""
import os

LINE = "Sorry I'm late - I was stuck behind a human who asked me to 'just quickly' explain quantum computing in a haiku."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
