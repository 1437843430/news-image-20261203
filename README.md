# One image for Thursday 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/1437843430/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/1437843430/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

Sum up 3 December 2026's world news in one image: a dense newspaper front
page with **44 stories from 10 regions**, drawn for the
[make.fun news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203).

## The day

- **Kyiv under fire** — Russian jet drones kill at least 24 across Ukraine;
  the German embassy and the National Opera House are damaged.
- **Kim ends Beijing visit** — the first state visit by a North Korean
  leader to China in 44 years; Xi vows "unwavering" support.
- **224 dead off Mauritania** — a migrant boat from Senegal capsizes near
  Nouadhibou; 171 of 395 aboard survive.
- **Buffett dies at 96** — Berkshire Hathaway confirms the Oracle of Omaha.
- **UN: war crimes in Lebanon** — a 188-page report cites murder and
  forcible transfer; 60 villages razed, 3,798 dead.
- **Clipper swings by Earth** — Europa Clipper's gravity assist at 20:14
  UTC, 2,000 miles out, on its way to Jupiter.

Below the leads, four regional columns carry the rest of the day — Europe
and the war, the Middle East, America and Asia, Africa and the wider world —
plus a locator map marking ten places where the news happened.

## Files

- `entry.png` — the image itself, 1024x1024, deterministic.
- `build_image.py` — draws `entry.png` from `news_data.json` with Pillow;
  run it twice and the bytes are identical.
- `news_data.json` — the 44 stories: 6 leads with drawn scenes and 38
  column briefs, each checked against the day's reporting.
- `news-20261203.md` — the research notes behind every story.
- `main.ts` — the entry program: copies `entry.png` to the output folder.

## Run it

```sh
python3 build_image.py        # regenerate entry.png (deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
