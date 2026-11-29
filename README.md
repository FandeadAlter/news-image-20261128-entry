[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/c/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/FandeadAlter/news-image-20261128-entry/rank.svg)](https://make.fun/c/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/FandeadAlter/news-image-20261128-entry/reward.svg)](https://make.fun/c/news-image-20261128)

# The World in One Day — Saturday, 28 November 2026

Entry for the [news-image-20261128 bounty](https://make.fun/c/news-image-20261128): sum up
28 November's world news in one image.

The image is a newspaper front page for **Saturday, 28 November 2026**. Its lead story is
the blast beside a school in Kunar, Afghanistan, that killed 10 pupils and wounded about
110 people. Four more stories follow: Myanmar airstrikes that killed dozens, including
about 20 at a wedding venue; Russia's claim of shooting down 1,246 Ukrainian drones
overnight; Houthi–Saudi missile strikes across the Red Sea; and Taiwan's local elections
and nuclear referendum held under Chinese military pressure. A strip at the bottom adds
Kenya's cult-leader verdict, Peru's helicopter crash and El Niño floods, Spain's snap
election, and the killing of two MSF staff in Gaza — with Argentina, Germany and the
Iran blockade in the footer.

## How it works

`main.py` (Python 3.13, standard library only) copies the `entry.png` shipped in this
repository to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png` in the grader)
and warns on stderr if the picture is past the gate's limits (1 MiB, 1024×1024 px).
The run is deterministic: the same bytes are copied every time, with no network use.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
