# news-image-20261204

[![make.fun](https://make.fun/badge/news-image-20261204/sontv01034/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/sontv01034/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/sontv01034/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image summing up the world's news of Friday 4 December 2026: the fatal
blast at Russia's Sarov nuclear centre, the Houthi strike that killed Syria's
navy chief, the Kremlin's fake Burnham–Macron transcript, the collapse of the
Trump–Putin diesel deal, the deadly California–Mexico storm, and the Gaza
stabilisation force expected within a month.

`gen_image.py` draws the broadsheet (PIL, deterministic — two runs write
identical bytes); `main.ts` copies `entry.png` to `/output/entry.png`,
resolving the image relative to its own file so it works from any cwd.
