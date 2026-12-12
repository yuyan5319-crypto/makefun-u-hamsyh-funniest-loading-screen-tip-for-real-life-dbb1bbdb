"""Write one loading-screen tip for surviving everyday adult life."""

import os
import re

# The joke: every adult bedroom has that one chair, and it is never
# for sitting. Framing it as a game save point keeps the loading-screen
# voice, and "too clean / too worn" is the exact limbo those clothes live in.
TIP = (
    "Tip: Your bedroom chair is a save point for clothes "
    "too clean to wash and too worn to put away."
)


def main() -> None:
    sentences = re.findall(r"[.!?](?:\s|$)", TIP)
    assert TIP.strip(), "tip must not be empty"
    assert 1 <= len(TIP) <= 160, f"tip is {len(TIP)} characters, gate is 1-160"
    assert len(TIP.split()) <= 25, f"tip is {len(TIP.split())} words, cap is 25"
    assert len(sentences) == 1, f"tip has {len(sentences)} sentences, want 1"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(TIP)

    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == TIP, "read-back does not match the tip"


if __name__ == "__main__":
    main()
