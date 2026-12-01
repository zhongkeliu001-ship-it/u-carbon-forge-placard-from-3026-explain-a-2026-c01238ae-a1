"""Deterministic one-line entry writer.

Writes a single fixed museum wall card to ``entry.txt`` inside the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(default ``/output``). Standard library only; no network, no randomness,
no clock.
"""

import os

ENTRY = (
    "Wireless computer mouse, 2026: its owner gripped this plastic rodent "
    "and pushed it across a desk to steer a pointer on a screen, a task now "
    "performed by thinking, and its two buttons were pressed about four "
    "billion times a day by a species that had not invented a better idea."
)

MAX_CHARS = 280  # Gate limit from RULES.txt: 1 to 280 characters.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = "%s.tmp.%d" % (path, os.getpid())
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)
    # Read back and verify: valid UTF-8, byte-identical, within the limit.
    # The gate reads this file; nothing else in the repository is executed.
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    assert text == ENTRY, "entry.txt read-back mismatch"
    assert 1 <= len(text) <= MAX_CHARS, "entry.txt fails the gate length check"


if __name__ == "__main__":
    main()
