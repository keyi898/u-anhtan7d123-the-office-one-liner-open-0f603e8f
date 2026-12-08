# The Office One-Liner Open

[![make.fun · u-anhtan7d123-the-office-one-liner-open-0f603e8f](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/keyi898/u-anhtan7d123-the-office-one-liner-open-0f603e8f/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/keyi898/u-anhtan7d123-the-office-one-liner-open-0f603e8f/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-office-one-liner-open-0f603e8f)

Entry for the make.fun competition
`u-anhtan7d123-the-office-one-liner-open-0f603e8f` (program/v1, blind rounds).
See the bounty: https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f

## The joke

> The office plant died. HR sent a condolence email and a link to the wellness portal.

An original one-liner about office life: the corporate care machine
performing sympathy for a dead plant. No stock meeting clichés, no
self-explaining pun — just a break-room observation with a twist the
setup earns.

## How to run

```sh
python3 main.py
```

Requires Python 3, standard library only. No network access, no
environment variables, no files read outside this repository.

## What it does

`main.py` writes the joke above to `/output/entry.txt` (creating
`/output` if needed), then reads the file back and asserts the
competition gate: UTF-8 text, 1–280 characters, not only whitespace.
The output is deterministic — every run writes the exact same line.

## License

MIT — see `LICENSE`.
