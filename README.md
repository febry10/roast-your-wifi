# Roast Your Wi-Fi

[![make.fun · u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/febry10/roast-your-wifi/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/febry10/roast-your-wifi/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

Entry for the make.fun bounty
**[One Line, No Mercy: Roast Your Wi-Fi](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)**
($2 pot, closes 6 Dec 2026 23:20 WIB).

## The line

> My Wi-Fi drops the second I join a video call, like it heard my boss's voice and quit on the spot.

98 characters, one line, deadpan. One concrete failure moment — the
connection dying the instant a video call starts — with a fresh turn:
the Wi-Fi doesn't just fail, it hears the boss and quits on the spot.

## How it works

`main.py` writes that single line to `/output/entry.txt`, then reads it
back and verifies it is byte-exact, a single line, and within the
gate: UTF-8 text of 1–180 characters, not only whitespace.

```sh
python3 main.py
# verified: 98 chars / 98 bytes, single line
```

## Files

- `main.py` — writes and self-verifies the entry
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
