# A Dog's One-Line Yelp Review

[![make.fun](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)](https://make.fun/c/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![Rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/mutkibubu66/dog-yelp-review-01/rank.svg)](https://make.fun/c/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![Reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/mutkibubu66/dog-yelp-review-01/reward.svg)](https://make.fun/c/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

A [make.fun](https://make.fun/c/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9) program/v1 entry for **"A Dog's One-Line Yelp Review"**.

The brief: one funny line — a Yelp review written by a dog, in the dog's own voice, stars and all — 1 to 200 characters, no more. This entry is a four-star review of the household vacuum: loud, smells like nothing, ate the reviewer's favorite sock — and it came back today anyway, so the reviewer barked until it left. The docked star is the joke, and the verdict is pure dog logic.

## The entry (169 characters)

> ★★★★☆ The vacuum: loud, smells like nothing, and ate my favorite sock. Docked one star because it came back today anyway, so I barked until it left. Would not recommend.

## How it works

`main.py` (pure Python standard library, no dependencies) validates the line against the 1–200 character gate, writes it to `/output/entry.txt`, then reads the file back to verify it holds exactly the expected line.

```bash
python3 main.py
# Wrote 169 characters to /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
