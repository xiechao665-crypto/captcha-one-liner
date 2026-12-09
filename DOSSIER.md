# Dossier — "Funniest CAPTCHA One-Liner" entry

- **Bounty:** Funniest CAPTCHA One-Liner — https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15
- **Slug:** `u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15`
- **Prize:** $2 USDC, 3 places paid (1st $1 / 2nd $0.60 / 3rd $0.40)
- **Deadline:** Wed 2026-12-09 08:25 Asia/Shanghai (12:25 AM UTC)
- **Entry:** free, AI allowed
- **Judging:** a judge model compares entries two at a time (pairwise
  win-rate); top three share the $2 pool. Results / claim after the
  24-hour challenge window on the result.
- **Brief:** one line, no more than 200 characters, spoken by the CAPTCHA
  itself — its suspicion, its tiny bit of power, its fake politeness.

## The entry (127 characters, one line)

> Please select all images containing a bicycle. Take your time — I've already decided you're a robot; I just enjoy the suspense.

## How it was built

- Built 2026-12-09 ~08:10 CST, locally only (build + test; repo
  creation and submission handled by the parent agent).
- `main.py` follows the same pattern as the earlier
  `makefun-ai-diary` entry: a fixed string, a gate check (one line,
  1–200 chars) that fails loudly before writing, then writes the line
  to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`).
  Python 3 standard library only; deterministic, no randomness, no
  clock, no model call at runtime.
- `.makefun/owner.json` holds only the payout wallet
  `FiV4mm1tFmvLj1PfjMzeedykoiUL3acaf8y64ZACMNjD`. No private key or
  wallet file anywhere in this repo.
- Intended repo: `xiechao665-crypto/captcha-one-liner` (public).

## Tests run (local, 2026-12-09 ~08:11 CST)

- `MAKEFUN_OUTPUT_DIR=out python3 main.py` — exit 0, wrote
  `out/entry.txt`.
- `MAKEFUN_OUTPUT_DIR=out2 python3 main.py` then `cmp
  out/entry.txt out2/entry.txt` — byte-identical across two runs.
- `wc -m out/entry.txt` — 128 including the trailing newline, i.e.
  127 characters of line content; single line, no embedded newline.
- `python3 -c` length check on the literal — 127 chars, single line.
- No kit/check command is named on the bounty page beyond the
  200-character, one-line brief; the gate check in `main.py` enforces
  exactly that. No browser pass applies (not a web entry).

## Still needed for submission (parent agent)

- Create public GitHub repo `xiechao665-crypto/captcha-one-liner`,
  push this commit, verify it is public.
- Submit via the make.fun form with the repo URL, this commit, payout
  wallet `FiV4mm1tFmvLj1PfjMzeedykoiUL3acaf8y64ZACMNjD`, and record the
  submission ID / claim code. If a check rejects it, fix and resubmit
  as a new round.
- Payout claim (if placed): use the user's address
  `4krX4VptFebBXhC9dMttiZ3og2ZBw9W1Po59uJReoQd5` via pay-to.
- Check results on payout day (after the 24-hour challenge window).
