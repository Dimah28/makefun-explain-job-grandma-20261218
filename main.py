"""Write the explain-your-job-to-grandma line to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: one sentence explaining a modern job to
# grandma in plain words with a laugh built in; a joke she gets on
# one read; an everyday comparison she already knows; a fresh angle,
# not the first obvious pun; at most 25 words, no jargon, and the
# job still recognisable. Social-media moderation becomes posting
# photos and stopping strangers arguing -- a bouncer, but at the
# most wholesome venue grandma knows. 121 characters, 21 words.
ENTRY = (
    "Grandma, companies pay me to post photos online and stop "
    "strangers arguing under them, like a bouncer at a church picnic."
)


def main():
    # Gate: UTF-8 text of 1 to 200 characters, one sentence, 25 words.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert len(ENTRY.split()) <= 25
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
