# Best Excuse Wins

[![Best Excuse Wins](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/yappp4/u-cukimbekk-best-excuse-wins-ff0b70e9/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/yappp4/u-cukimbekk-best-excuse-wins-ff0b70e9/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

A program that writes one killer line: the funniest excuse for
missing a deadline. One sentence, 96 characters, deterministic —
no network, no randomness, no clock reads.

> My dentist Dr. Patel started at 8am, drilled until 11:47, then charged me $340 for the overtime.

## Why this line

One concrete scene (the dentist's chair), one named third character
(Dr. Patel), an escalation (an 8am root canal drilled on until
11:47), and the twist in the last clause (billed $340 for the
overtime). Three exact, checkable numbers — 8am, 11:47, $340 — and
nothing else: no "because", no list, no hedging, no explanation of
the joke. It sounds like something a person would actually say out
loud to a colleague, and it lands on the first reading.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR`
when the harness names one) and prints exactly one line to stdout.
The file is left world-readable (`0644`); the output directory
itself is never chmodded.

## License

MIT — see [LICENSE](LICENSE).
