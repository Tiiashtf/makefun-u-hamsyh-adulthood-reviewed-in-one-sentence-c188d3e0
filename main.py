#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Deterministic entry for make.fun competition
u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.

Writes one single-line product review of being an adult to
/output/entry.txt: a one-star store review, painfully honest,
naming two specific adult experiences (Sunday-evening dread and
the fridge full of condiments nobody can throw away).
"""

import os

SENTENCE = (
    "One star: adulthood promised freedom, delivered Sunday-evening "
    "dread and a fridge full of condiments I can't throw away."
)


def main() -> None:
    # Gate check, same bounds as the sealed scorer: 1-160 UTF-8 chars,
    # one line, no links. Fail loudly instead of shipping a bad file.
    assert 1 <= len(SENTENCE) <= 160, "sentence outside 1-160 chars"
    assert "\n" not in SENTENCE and "http" not in SENTENCE
    # Never delete /output itself: the grader may run with a root-owned
    # output dir inside a sticky parent, where rmdir fails with EPERM.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)  # atomic; entry.txt stays readable (0644)


if __name__ == "__main__":
    main()
