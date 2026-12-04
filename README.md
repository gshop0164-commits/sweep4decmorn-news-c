# Tech & Science — World News, Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/gshop0164-commits/sweep4decmorn-news-c/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/gshop0164-commits/sweep4decmorn-news-c/reward.svg)](https://make.fun/bounty/news-image-20261204)

One 1024×1024 infographic summing up the world's technology and science news
of Friday, 4 December 2026 — built for the
[make.fun bounty](https://make.fun/bounty/news-image-20261204).

## The six stories

1. **Orbital AI** — SpaceX × Nvidia unveil Kyber Galaxy (72 Rubin chips,
   36 Vera processors) for the Starmind satellite network; first launch late 2027.
2. **Post-quantum crypto** — Amazon, Anthropic, Apple, Cloudflare, Google,
   Microsoft, OpenAI and Oracle jointly pledge a rapid move to NIST
   post-quantum standards; Cloudflare fully post-quantum by 2027.
3. **AI vs encryption** — Anthropic says unreleased Claude models found a
   theoretical attack on lattice codes ML-KEM and ML-DSA — but it needs a
   quantum computer that does not exist (2^1000 operations), so no threat today.
4. **Quantum memory** — Zhejiang University demonstrates the first physical
   QRAM on superconducting chip Tianmu-2 (80.9% accuracy on 4-bit access).
5. **Open models** — OpenEuroLLM releases Prelude 9B (10T tokens, Apache 2.0);
   MiniMax posts the 2.74T-parameter M4.
6. **Cosmos** — ESA's Gaia Data Release 4 maps 2.8 billion stars (400 TB);
   GWTC-5.0 now holds 390 gravitational-wave events; NASA's Europa Clipper
   flew past Earth on 3 December.

Sources: Reuters, The Context, Smithsonian, Phys.org, ESA.

## How it works

`draw.py` draws the infographic deterministically with Pillow (fixed layout,
text and palette — no network, no clock) and writes `entry.png`.
`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`. Re-running `draw.py` produces byte-identical output
(SHA-256 verified across runs).

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`entry.png` is 1024×1024 PNG, ~150 KB (gate limit: 1 MiB).

## License

MIT — see [LICENSE](LICENSE).
