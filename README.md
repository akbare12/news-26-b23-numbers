# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b23-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b23-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026** for the
make.fun bounty `news-image-20261126` ($100, top 50).

## What is inside

Layout V21: masthead + a two-line DATE CHECK, three heroes stacked down the
left column (Macy's 100th Thanksgiving parade postponed by the storm, the
IRGC claim of two tankers hit by mines in the Strait of Hormuz, and the
global market rebound after the Trump tariff salvo), a world map with pins
under the heroes, and on the right a 5×2 grid of ten story cards plus an
ALSO column of 37 more stories, a timeline strip and a footer.

- **50 stories** across 16 countries and territories.
- **Hero trio:** Macy's parade [C] · Hormuz tanker claim [CL] · tariff rebound [C].
- **Cards:** Gaza, Kyiv, Bogor (13 dead, 13 missing), Jerusalem, Pyongyang,
  SpaceX/FCC, London, Moscow, Bangkok, Cologne. Each card carries its own
  city label, art scene, headline, deck and stat line.
- **Tags:** `[C]` = confirmed, `[R]` = reported, `[CL]` = claim, on every
  hero, card and ALSO item.
- **DATE CHECK:** stories from other days (COP31 failure 22 Nov,
  Shenzhou-24 25 Nov, Cairo tanker 25 Nov, Cartagena hostages 25 Nov,
  Australia–Solomon pact 25 Nov, UK energy +26% 25 Nov, Huawei verdict
  24 Nov) are deliberately left out and named only in the DATE CHECK.

## How it is built

- `gen.py` renders `entry.png` (1024×1024) with Pillow at build time.
  Every string is measured with PIL font metrics and asserted to fit its
  real column width; there is no silent truncation anywhere.
- `main.py` is standard-library only (`os`, `shutil`, `hashlib`, `sys`) and
  copies `entry.png` to `os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'), 'entry.png')`.
  The grader runs with the standard library only, so `main.py` imports no
  third-party package. It verifies size and sha256 after the copy.

## Verification

- `entry.png`: 1024×1024 px, 204792 bytes,
  sha256 `d4a9e9e9a82f6ccb638081d7db0fafcdf11b770206f921debcb97561760b1fbd`
- stdlib-venv simulation (fresh venv without Pillow, different cwd, empty
  output dir, read-only repo copy): exit 0, output sha256 matches `entry.png`.
