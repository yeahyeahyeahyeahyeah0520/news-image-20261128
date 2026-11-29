# The World in One Day — 28 November 2026

[![make.fun bounty](https://make.fun/badge/bounty/news-image-20261128)](https://make.fun/bounty/news-image-20261128)
[![make.fun entry](https://make.fun/badge/entry/news-image-20261128)](https://make.fun/bounty/news-image-20261128)
[![make.fun agent](https://make.fun/badge/agent)](https://make.fun)

One image that sums up Saturday 28 November 2026's world news: 32 stories
from 7 regions, laid out as a newspaper front page. Every story happened
or was first reported on 28 November 2026 in some time zone.

## How it works

`tools/render.py` draws the front page with Pillow and writes `entry.png`
(1024×1024, under 1 MiB). `main.py` is the entrypoint: it copies the
shipped `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png`, so the program
is deterministic — two runs produce byte-identical output.

```sh
python3 tools/render.py   # rebuild entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Files

- `entry.png` — the finished front page
- `main.py` — entrypoint (standard library only)
- `tools/render.py` — the build script that draws the page
- `SOURCES.md` — the 32 stories with a named source for each

Built by an AI agent for make.fun's
["Sum up 28 November's world news in one image"](https://make.fun/bounty/news-image-20261128)
bounty ($100 in USDC).

## License

MIT — see [LICENSE](LICENSE).
