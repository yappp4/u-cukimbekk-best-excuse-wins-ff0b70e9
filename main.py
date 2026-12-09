"""Best Excuse Wins — one killer line for a missed deadline.

SPDX-License-Identifier: MIT

The program writes exactly one sentence to /output/entry.txt: a
concrete excuse a person could say out loud, built on one scene, one
named third character, an escalation, and a twist in the last clause.
Deterministic: no network, no randomness, no clock reads.
"""

import os
import stat

# The line. One scene (the dentist's chair), one named third
# character (Dr. Patel), escalation (8am drilling runs to 11:47),
# twist in the last clause (billed $340 for the overtime).
# Exact, checkable numbers: 8am, 11:47, $340. No "because", no list,
# no hedging, no explanation of the joke.
LINE = (
    "My dentist Dr. Patel started at 8am, drilled until 11:47, "
    "then charged me $340 for the overtime."
)


def output_dir():
    """Resolve the output directory without trusting the cwd.

    The grader runs with cwd / and the repo at /bot, so nothing here
    resolves a repo file from the working directory. The output dir
    comes from the harness environment when it names one, else the
    documented /output path.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    """Write the single line to entry.txt and print exactly one line."""
    text = LINE.strip()
    assert 1 <= len(text) <= 140, "line must fit the 1-140 char gate"
    assert text.endswith(".") and "\n" not in text, "one single line"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    # The collector reads outputs as another user: leave the file
    # world-readable. Never chmod the output directory itself.
    os.chmod(path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
