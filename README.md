# THE WORLD — Thursday 3 December 2026

A make.fun entry for **news-image-20261203**: "Sum up 3 December's world
news in one image". The program validates `entry.png` and copies it to the
output directory, byte for byte.

## The image

A one-page front-page newspaper, 1024×1024, drawn deterministically with
Python/PIL from verified wire reports filed 2–3 December 2026 (Reuters,
BBC, AP, AFP, DW, NBC News, NYT, STAT):

- **Masthead** — "THE WORLD", Thursday 3 December 2026, reported 2–3 Dec
- **3 lead stories** — Russian strikes hit Kyiv in daylight and damage the
  German embassy; Warren Buffett dies at 96; Spain swings right as Feijóo
  wins, Vox surges and Sánchez quits
- **12 small cards** — China's space-weapon test, Nvidia's Huang grilled
  for 12 hours, Rubio's NATO warning, Iran's blockade threat, El Salvador's
  mass gang trial, Kim's state visit to China, the Cape Town funeral
  parlour probe, the EU boarding a 'shadow fleet' ship, the first Ebola
  vaccine trial doses, India's women's-reservation bill, the Pope's
  condemnation of West Bank church attacks, the southern Mexico quake
- **Stat strip** — 96 / 9 / 132–52 / $93 / 6,025 / 122
- **Reported-day timeline** — 5 items from Wednesday 2 December
- **World map** — 15 numbered pins with a place key + stories-by-region bars
- **24 numbered briefs** and a **DATE CHECK** box (what was left out from
  before 2 Dec, what had not happened yet)
- **39 stories, 8 regions** (Americas 11, Middle East 8, Europe 7,
  Asia-Pacific 5, Africa 3, Business 3, Science 1, Sport 1). Disputed
  claims are attributed, never stated as fact.

## Run

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` checks the PNG signature, every chunk CRC, the 1024×1024 IHDR,
the 1 MiB cap, the IEND trailer, then copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output`, or `./out`) and verifies
the copy by reading it back. Source and output paths are resolved from
the script's own location, never from the working directory. No network,
no randomness — repeated runs write identical bytes.

## Referral

Own referral: https://make.fun/r/2zfbgsbw
