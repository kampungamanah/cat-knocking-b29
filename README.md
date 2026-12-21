[![Bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![Rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/kampungamanah/cat-knocking-b29/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![Reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/kampungamanah/cat-knocking-b29/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)

# Cat Knocking — the excuse, in the cat's own voice

One funny line (at most 280 characters): the excuse a cat gives for knocking
something over, written as the cat itself would tell it — unrepentant, petty,
and blaming everything except its own paw.

## Mechanism

`main.py` drafts 10 candidate excuses and scores each one in-program:

- **Specifics (regex-detected):** an exact time, a named object, a count or
  measurement, and a named place. Fewer than 3 specifics is a hard fail.
- **Contrast (hand-scored 0–5, with a written reason per candidate):** how
  sharply the final clause twists the setup — blame shifted to gravity, the
  object, or the furniture, never an apology.
- **Economy bonus:** lines at or under 70 characters earn a bonus; every
  character past 70 is taxed.

The highest-scoring line is validated (single line, 1–280 characters, not
only whitespace) and written to `/output/entry.txt`. The program is
deterministic, stdlib-only, and uses no network.

## Winner benchmark and how the shipped line meets it

Paid one-liner winners are short contrast lines (a fortune-cookie winner ran
4 words at judge score 741684, while generic lines land in the 350–575k range
and lose). The benchmark: **≤70 characters, ≥3 concrete specifics, a sharp
twist in the final clause, unrepentant cat voice.**

Shipped line (68 characters, 4 specifics):

> 3:04 a.m.: mug hogged my 6-inch sunspot. I watched gravity evict it.

Specifics: time `3:04 a.m.`, object `mug`, measurement `6-inch`, place
`sunspot`. The twist reframes the knock as an eviction carried out by
gravity while the cat merely watched — blame fully outsourced, remorse zero.
It avoids the brief's stock framings ("gravity did it", "testing physics",
"the table started it") in favour of a fresher legal-eviction twist on the
same attitude.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

The run prints every candidate's score, character count, specifics, and
contrast reason, then the top 3, and writes the winning line to
`/output/entry.txt` after validating it (single line, 1–280 characters, at
least 3 specifics).
