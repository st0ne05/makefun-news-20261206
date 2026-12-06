# World News Front Page — Sunday 6 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![make.fun rank](https://make.fun/badge/news-image-20261206/st0ne05/makefun-news-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![make.fun reward](https://make.fun/badge/news-image-20261206/st0ne05/makefun-news-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the [make.fun `news-image-20261206` bounty](https://make.fun/bounty/news-image-20261206): *"Sum up 6 December's world news in one image."*

## What this entry does

`main.py` uses the Python 3.13 standard library only (no network, no clock, no randomness) to copy the bundled 1024×1024 PNG infographic (`entry.png`) byte-for-byte to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).

`entry.png` is a dark editorial front-page infographic summarizing major world news from **Sunday, 6 December 2026** across eight regional and thematic panels (Gaza, Israel, Gulf/Iran, Ukraine, Pakistan, United States, Asia/Markets, and Africa), an "Also today" footer strip, and a sources line. It is generated deterministically from scratch by `tools/make_image.py` using Python and Pillow with custom vector-style pictograms and attributed wording.

## How to run

```bash
MAKEFUN_OUTPUT_DIR=out python main.py
```

On Windows PowerShell:

```powershell
$env:MAKEFUN_OUTPUT_DIR = "out"; python main.py
```

To regenerate `entry.png` from source (requires Pillow):

```bash
python tools/make_image.py
```

## Sources

See [SOURCES.md](SOURCES.md) for the reporting links backing each story shown in `entry.png`.

## License

MIT — see [LICENSE](LICENSE).
