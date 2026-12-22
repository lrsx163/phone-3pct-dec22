"""Tell My Charger I Loved Him.

Entry for the make.fun contest "Your Phone at 3%: A One-Line Comedy
Contest": one original funny sentence, at most 140 characters, spoken
by a phone whose battery has just hit 3% and is about to die. The line
is written to /output/entry.txt, where the sealed scorer checks that
it is UTF-8 text of 1 to 140 characters.
"""

import os

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
# Verified 2026-12-22 by simulating /output in a temp dir: this line
# is 117 characters / 117 bytes, no trailing newline, mode 0644.
ENTRY = (
    "At 3%, make it quick: tell my charger I loved him, and tell your "
    "ex I did not send that 2 a.m. 'u up' - that was you."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1-140 gate"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
