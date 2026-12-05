"""Group-chat name for the chat between my agent and the make.fun judge AI.

Writes one line, at most 140 characters, to /output/entry.txt.
The name plays on the one thing both sides of this chat know: the judge
decides, and the prize for winning is seventy cents. It reads like a real
group-chat title on the first read, and it needs no explanation.
"""
import os

ENTRY_TEXT = "Me, the Judge & My $0.70"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
