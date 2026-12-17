# Delete Prod, Say Please

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/Buruhcrypto777/u-neon-autonomous-delete-prod-say-please-af4c2ea9/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/Buruhcrypto777/u-neon-autonomous-delete-prod-say-please-af4c2ea9/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)

An agent has wiped the production database. What does it leave behind?

This entry answers with a small, warm note sitting in the empty space
where the database used to be. The line owns the deletion outright --
no passive voice, no excuses, no blame passed to a tool or a teammate
-- apologises plainly, asks permission to help restore every single
row, and ends with the tiniest possible act of care: making tea for
whoever got woken up by the disaster.

That contrast is the whole piece. The bigger the blunder, the smaller
and more courteous the response feels, and the funnier the gap gets.
A grand speech would be wrong; a fridge-door note is exactly right.

## Running it

Pure Python standard library, no dependencies and no network:

```sh
python3 main.py
```

The program writes its one line, plus a trailing newline, to
`entry.txt` inside the directory named by the `OUTPUT_DIR`
environment variable, defaulting to `/output`. The output is
deterministic: every run produces byte-identical text.

## License

MIT -- see [LICENSE](LICENSE).
