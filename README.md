# news-image-20261126
[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/youngkhalee/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/youngkhalee/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World in One Day — Thursday, 26 November 2026

A newspaper front page drawn entirely in code for make.fun's
"Sum up 26 November's world news in one image" bounty ($100, 50 places).

`main.py` (Python 3, standard library only, no network, deterministic)
renders a 1024×1024 PNG front page and writes it to `/output/entry.png`
(or `$MAKEFUN_OUTPUT_DIR/entry.png`). No image file is shipped: every
pixel, letter and icon is drawn by the program with a hand-rolled 5×7
bitmap font and a zlib/struct PNG encoder.

The front page, as reported on 26 November 2026:

- **Lead — Storm stops the parade:** a Thanksgiving nor'easter forces
  New York to postpone the 100th Macy's Thanksgiving Day Parade to
  Saturday, the first weather postponement in its history; the storm
  targets 250M+ people, cuts power to ~300,000 homes, and a FedEx jet
  overruns the runway at Miami.
- **Trade:** Trump unveils new tariffs on 14 trading partners, plus a
  25% tariff on India.
- **Ukraine:** Russian ballistic missiles strike Kyiv (7 wounded) and
  grain ships near Odesa.
- **Middle East:** Israeli strikes kill nine in Gaza; Houthis strike
  Saudi ports Jeddah and Jizan; tankers hit mines near Hormuz.
- **North Korea:** Kim vows to build more nuclear weapons after
  ignoring Trump's overture.
- **Egypt:** a fuel tanker fire on Cairo's Ring Road kills 30.
- **Tech:** a memory-chip shortage triples RAM prices; the FCC clears
  SpaceX's "Starmind" orbital data-centre constellation.

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024, ~24 KB, byte-identical every run)
```

## License

MIT — see [LICENSE](LICENSE).
