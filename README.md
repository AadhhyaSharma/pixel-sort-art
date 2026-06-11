<div align="center">

# 🎨 pixel-sort-art

**Turn any image into glitch art by sorting its pixels.**  
Pure Python. No ML. Just math and colour theory doing weird things.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=flat-square)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

</div>

---

## What is this?

I got obsessed with glitch art and realised you can get insane results just by sorting pixels.  
Sort by brightness and you get dreamy blurs. Sort by hue and you get rainbow streaks. Sort by saturation and things get surreal fast.

Built this in about two weeks to understand how pixel data actually works — RGB, HSL, channel masks — the whole thing.

> Don't expect Photoshop. Expect something weirder and more interesting.

---

## How it works

```
Input image
    │
    ▼
Convert to HSL pixel array
    │
    ▼
Detect sort boundaries (threshold mask)
    │
    ▼
Sort pixel runs by chosen channel (hue / brightness / saturation)
    │
    ▼
Output glitch image
```

---

## Usage

```bash
python sort.py --input photo.jpg --mode hue --threshold 0.4
python sort.py --input photo.jpg --mode brightness --angle 90
python sort.py --input photo.jpg --mode saturation --threshold 0.6
```

### Options
| Flag | Default | What it does |
|---|---|---|
| `--mode` | `brightness` | Sort channel: `hue`, `brightness`, `saturation` |
| `--threshold` | `0.5` | Pixels below this value start a new sorted run |
| `--angle` | `0` | Sort direction in degrees (0 = horizontal, 90 = vertical) |

---

## Files

```
pixel-sort-art/
├── sort.py        ← main script (run this)
├── sorter.py      ← core pixel sorting logic
├── effects.py     ← threshold masking + angle rotation
├── utils.py       ← HSL ↔ RGB conversions
└── requirements.txt
```

---

## Built by

[@AadhhyaSharma](https://github.com/AadhhyaSharma) — 15-year-old builder from Jaipur 🇮🇳  
Built to understand pixel data and colour math from scratch.
