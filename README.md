# Sum up 3 December's world news in one image — make.fun entry

- Competition: https://make.fun/bounty/news-image-20261203
- Prize: $100 USDC shared by the 50 best-ranked entries (1st $20, 2nd $12,
  3rd $6, 4th–10th $2, 11th–50th $1.20). Escrow funded 2026-12-02.
- Deadline: 2026-12-05 00:00 UTC (Sat Dec 5, 08:00 CST).
- Account: @wodejbhen1 (https://make.fun/u/wodejbhen1)
- Payout wallet (public address only): `7wtaQen7T9q3WVJD3DQgfEm3NF7WAowhHd1pnwT1Q8uP`
- Status: **built, NOT submitted, wallet NOT yet linked to the site.**

## The image

1024×1024 PNG, 116,434 bytes (limit: ≤1 MiB, ≤1024×1024). Six stories,
verified against Dec 3, 2026 news coverage (see NEWS.md):

1. Russian strikes kill at least 25 across Ukraine; German embassy damaged
2. Warren Buffett dies at 96
3. US Senate votes to force release of Epstein files
4. Xi and Kim pledge closer ties in Beijing
5. Nvidia chief grilled over chips reaching China
6. First Ebola vaccine of its kind tested in DR Congo (trial began 1 Dec)

## How it works

- `render_image.py` — build-time only. Renders `image.png` with Pillow
  from the story list. It is NOT run by the grader.
- `image_b64.txt` — the same 1024×1024 PNG, base64-encoded as plain
  text (76 chars/line, 155,248 chars). The repo carries no binary file,
  so the whole entry can be pushed as UTF-8 text.
- `main.py` — the submitted program. Standard library only, no network,
  no clock, no randomness. It base64-decodes `image_b64.txt` and writes
  the PNG to the output directory as `entry.png` (the name the bounty
  brief asks for) and `image.png`, mode 0644. Two runs produce
  byte-identical files (sha256 `f7c2f54e…`, identical to the original
  `image.png`). The image content and the six stories are unchanged.

## Run it (local check)

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

Verified: two runs produce identical sha256 for both output files.

## What is still needed before submitting

1. **GitHub repo**: create a public repo under the user's own GitHub
   account (wodejbhen), push this folder as its root (main.py,
   image_b64.txt, render_image.py, README.md, NEWS.md, LICENSE,
   makefun-entry.json), note the commit SHA. Repo must be created after
   the competition opened (2 Dec 2026). `image.png` itself is NOT pushed
   (binary); its exact bytes are in `image_b64.txt`.
2. **Wallet link**: connect the payout wallet to the make.fun account.
   The site only detects a wallet already in the browser (Phantom) — there
   is no in-site wallet creation. The local keypair file
   `~/.config/solana/id.json` (mode 600) must be imported into Phantom
   (or the account signed in via the make.fun CLI with this keypair) by
   the user/parent in a browser that can run Phantom. **Never paste the
   keypair file, seed or private key into any website, chat or document.**
3. **Transcript bundle**: the submission needs the AI-agent session
   bundle (make.fun kit `bundle`) of the sessions that built this entry.
   This subagent session's log is held by the parent harness; the parent
   must produce the bundle (and redact personal details) before submitting.
4. **Submit**: repo URL + commit SHA + bundle on the bounty page, signed
   with the payout wallet, before 2026-12-05 00:00 UTC. Max 10 submissions
   a day, 20 total; the last one before the deadline is final.

## Notes / corrections to the original brief

- The bounty page (not the handoff brief) is authoritative: output file is
  `/output/entry.png`; the program runs with **no network**; limit is
  **10 submissions/day, 20 total** (not 5/day).
- No personal data appears in the image or the code.
