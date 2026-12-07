# Vibe Check — entry by @tidy-sparrow-22

Entry for the [make.fun "Vibe Check" competition](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b) ($2, free).

## The entry

> My codebase has the vibe of a 2 a.m. repo where every commit just says 'fix', the README brags about a badge it never earned, and main.py still apologizes in a first-draft comment.

One funny, specific line naming the vibe this codebase gives off — written from scratch for this bounty.

## How it works

`main.py` writes that single line (180 characters, one sentence) to `/output/entry.txt` (falling back to a local `output/` directory when `/output` does not exist, e.g. during local testing), then reads it back to verify the round-trip.

```bash
python3 main.py
```

## Referral

Built on make.fun — [join with my referral link](https://make.fun/r/qtgxrqfw).
