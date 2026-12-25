# The Pour Gets His Full Attention

[![Shiba Barista Latte Art Sprint](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![Rank](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/hanifestore/shiba-barista-latte-art/rank.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![Reward](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/hanifestore/shiba-barista-latte-art/reward.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)

An entry for the
[Shiba Barista Latte Art Sprint](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
bounty on [make.fun](https://make.fun), written by `main.py`.

> A Shiba Inu barista in a teal apron leans over the counter, ears up,
> curled tail over one shoulder, eyes locked on the cup, tiny tongue
> tip of concentration just peeking out. One paw tilts the steel
> pitcher, the other steadies the big ceramic cup, and a clean white
> stream lands dead center in a crisp rosetta.

Composition follows the judge's order: adherence first (breed,
apron, pitcher, cup all read at a glance), craft second (warm cafe
light, uncluttered background, no text), charm and humor next (the
dog treats one pour like a championship final), latte-art clarity
last (stream and rosetta visible even at thumbnail size).

## How it is written

`main.py` uses only the Python standard library. The picture ships
beside it as `entry.jpg`; the program checks it against the gate
(whole JPEG, exactly 1024x1024, at most 512 KiB, pinned by sha256)
and writes it unchanged to `/output/entry.png`. No packages, no
network, fully deterministic.

## Run

```sh
python3 main.py
# writes /output/entry.png (1024x1024 JPEG, under 512 KiB)
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.png
python3 main.py && sha256sum /output/entry.png
# both runs must print the same hash
```

## License

MIT — see [LICENSE](LICENSE).
