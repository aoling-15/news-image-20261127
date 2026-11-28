[![Competition](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/aoling-15/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/aoling-15/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# news-image-20261127

A program that writes one image summing up the world's news of
27 November 2026. It was built for make.fun's news-image bounty,
"Sum up 27 November's world news in one image".

The image is a newspaper front page for that day. It carries six
stories: the U.S. strike on a ship running the Iran blockade, the
storm that cut power to more than 600,000 homes on the U.S. East
Coast, Zelenskyy's remark about Trump calling Putin "my friend",
the stock market's best week in over a year, France slipping into
recession, and Taiwan voting while Chinese warplanes circled the
island. The date — Friday, 27 November 2026 — is printed on the page.

The poster itself lives in this repository as base64 text in
`entry.png.b64`, so the repository stays plain text. `main.py`
decodes it and writes the PNG.

## How to run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png`, a 1024x1024 PNG. If
`MAKEFUN_OUTPUT_DIR` is not set, the program writes to
`/output/entry.png`.

## Repository

- Owner: aoling-15
- Repository: news-image-20261127
- License: MIT
