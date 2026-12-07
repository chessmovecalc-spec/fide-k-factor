# fide-k-factor

Which K-factor applies to you, and how many rating points is one game worth? A tiny Python library and command line tool, standard library only.

The FIDE rules it implements (standard time control):

| Situation | K |
| --- | --- |
| Fewer than 30 rated games | 40 |
| Under 18 and rated below 2300 | 40 |
| Rating has ever reached 2400 | 10 |
| Everyone else | 20 |

Rating change for one game is `K * (S - E)`, where `S` is the score (1, 0.5 or 0) and `E = 1 / (1 + 10^((Rb - Ra) / 400))`. As in the FIDE handbook, a rating difference above 400 points counts as 400.

I built ChessMoveCalc, a free chess tool site, and if you want the background on why the formula looks like this, I wrote up [how the Elo formula works](https://chessmovecalc.com/blog/chess-elo-explained/) with worked examples there. This package is independent of the site and works offline.

## Command line

```bash
python3 -m fide_k_factor 1600 1500 1 --games 80
```

```text
K = 20
expected score = 0.640
rating change = +7.2
new rating = 1607.2
```

A new player (12 rated games) drawing against someone rated 250 points higher:

```bash
python3 -m fide_k_factor 1450 1700 0.5 --games 12
```

```text
K = 40
expected score = 0.192
rating change = +12.3
new rating = 1462.3
```

A 14-year-old rated 2100 beating a 1900 player:

```bash
python3 -m fide_k_factor 2100 1900 1 --age 14
```

```text
K = 40
expected score = 0.760
rating change = +9.6
new rating = 2109.6
```

Options: `--games N` (rated games so far, default 30), `--age N`, `--reached-2400`.

## Library

```python
from fide_k_factor import k_factor, expected_score, rating_change

k = k_factor(1600, games_played=80)                # 20
e = expected_score(1600, 1500)                     # 0.6401
print(rating_change(1600, 1500, score=1, k=k))     # +7.2
print(rating_change(1600, 1500, score=0, k=k))     # -12.8
```

## Notes

- This models FIDE standard-rated play. Rapid and blitz lists, national federations, Lichess and chess.com all differ (Glicko-style systems, other K values), so treat results elsewhere as an estimate.
- Real FIDE lists round each tournament's total change, not each game; this tool returns the unrounded per-game figure.

## Tests

```bash
python3 -m unittest discover -s tests -t .
```

Nine tests cover each K-factor rule, the 400-point cap and the worked examples above.

## License

MIT, see [LICENSE](LICENSE).
