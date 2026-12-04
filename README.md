# world-in-one-day-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/zesty-sparrow-80-3384/world-in-one-day-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/zesty-sparrow-80-3384/world-in-one-day-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

The World in One Day — Thursday 3 December 2026: a one-page broadsheet summing up the world's news in a single 1024×1024 image — 47 dated stories, 10 regions, 13 drawn scenes, a schematic world map, a UTC timeline and a date check. Lead stories: Russian strikes kill 25 in Ukraine; 224 feared dead as a migrant boat runs out of food and water off Mauritania; Nvidia chief admits chips smuggled to China.

## Run it

```sh
python3 render_page.py   # regenerates entry.png (47 stories, deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` only copies the finished image to the output directory (standard library only, no network). `render_page.py` draws the broadsheet from the story list embedded in it; every story happened, or was first reported, on 3 December 2026, with its source named on the page.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
