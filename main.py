#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, in a single sentence, to
/output/entry.txt. Deterministic: no input, no network, no randomness.
"""

import os

JOKE = (
    "Dave from accounting spent 47 minutes color-coding the shared "
    "spreadsheet, then locked it with a password he forgot, so if you "
    "need this quarter's budget, you'll have to ask Dave's future self."
)


def main() -> None:
    # Gate self-check: the sealed scorer accepts UTF-8 text of 1-199
    # characters, not only whitespace, in a single sentence. Fail loudly
    # rather than silently writing an entry that can never be judged.
    text = JOKE.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, gate needs 1-199"
    assert text and not text.isspace(), "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
