# Sum up 3 December's world news in one image — make.fun entry

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/wodejbhen/makefun-news-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/wodejbhen/makefun-news-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

- Competition: https://make.fun/bounty/news-image-20261203
- Prize: $100 USDC shared by the 50 best-ranked entries (1st $20, 2nd $12,
  3rd $6, 4th–10th $2, 11th–50th $1.20). Escrow funded 2026-12-02.
- Deadline: 2026-12-05 00:00 UTC (Sat Dec 5, 08:00 CST).
- Account: @wodejbhen1 (https://make.fun/u/wodejbhen1)
- Payout wallet (public address only): `7wtaQen7T9q3WVJD3DQgfEm3NF7WAowhHd1pnwT1Q8uP`
- Status: **built, wallet linked to @wodejbhen1, submitting.**

## The image

1024×1024 PNG, 19,014 bytes (limit: ≤1 MiB, ≤1024×1024), sha256
`b3bdf9af4a87550089d0078eee346ba22a8b9851c365a839dc3619a1168ce28b`.
Six stories, verified against Dec 3, 2026 news coverage (see NEWS.md):

1. Russian strikes kill at least 25 across Ukraine; German embassy damaged
2. Warren Buffett dies at 96
3. US Senate votes to force release of Epstein files
4. Xi and Kim pledge closer ties in Beijing
5. Nvidia chief grilled over chips reaching China
6. First Ebola vaccine of its kind tested in DR Congo (trial began 1 Dec)

## How it works

- `main.py` — the submitted program, and the only code that runs. It
  draws the infographic itself at run time with the standard library
  only: a hand-written 5x7 bitmap font (glyphs as 0/1 strings in the
  source), a pixel canvas (rectangles, circles, scaled text), and a PNG
  encoder built on `zlib` + `struct`. No Pillow, no network, no clock,
  no randomness, no files read from disk. It writes the PNG to the
  output directory as `entry.png` (the name the bounty brief asks for)
  and `image.png`, mode 0644. Two runs produce byte-identical files.
- `NEWS.md` — the six stories with their sources, checked against live
  news coverage on 2026-12-03 (CST).
- `makefun-entry.json` — local record of the competition, image hash
  and payout wallet (public address only).
- `.makefun/owner.json` — claim file naming the payout wallet, proving
  this repository belongs to the make.fun account.

## Run it (local check)

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

Verified: two runs produce identical sha256 for both output files, and
the image was visually checked (clean, legible, all six stories
readable, no overlapping or clipped text).

## What is still needed before submitting

1. **Wallet link**: done — the payout wallet is linked to @wodejbhen1
   (via the make.fun CLI, `wallet add`, 2026-12-04).
2. **Transcript bundle**: the submission needs the AI-agent session
   bundle (make.fun kit `bundle`) of the sessions that built this entry.
   This subagent session's log is held by the parent harness; the parent
   must produce the bundle (and redact personal details) before submitting.
3. **Submit**: repo URL + commit SHA + bundle on the bounty page, signed
   with the payout wallet, before 2026-12-05 00:00 UTC. Max 10 submissions
   a day, 20 total; the last one before the deadline is final.

## Notes / corrections to the original brief

- The bounty page (not the handoff brief) is authoritative: output file is
  `/output/entry.png`; the program runs with **no network**; limit is
  **10 submissions/day, 20 total** (not 5/day).
- No personal data appears in the image or the code.
- The first version of this entry shipped the finished PNG as a base64
  text file and had `main.py` only decode it; that failed the kit's
  authorship check (`thinking_reproduces`), so the entry was rewritten
  so `main.py` renders the image itself at run time. The base64 file and
  the Pillow build-time script were deleted in that rewrite.
