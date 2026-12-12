# Coral Cash

A reef-themed 5×3 video slot. Playable browser build, hand-drawn symbol set, and the design pack it
came from.

**Live:** https://winwingamez.com

```
game/            playable build (no dependencies, no build step)
  index.html
  css/game.css
  js/engine.js   seeded RNG, strips, line evaluation, paytable
  js/game.js     UI, wallet, free spins, pearl pick
  assets/        symbols, logo, backdrop, cabinet frame
tools/simulate.mjs   RTP / volatility simulator
tools/smoke.mjs      headless browser smoke test
assets/              concept art tiles (AI), source PNGs
assets/svg/          the earlier document-style symbol set
BRIEF.md             full design brief
design-pack.html     design pack page
```

## Running it

```
cd game && python3 -m http.server 8099
```

Then open `http://127.0.0.1:8099/`. ES modules need a server, not `file://`.

## Math

Every spin is derived from a seed, so a result can be replayed from `seed` + `bet`. The wallet lives in
`localStorage`; the reset button is in the rules panel.

```
node tools/simulate.mjs 1000000        # spins, optional total bet
```

Current measured figures (1,000,000 spins, seed `0xc0ffee`):

| Metric | Value |
|---|---|
| RTP | 99.2% |
| Hit rate | 33.6% |
| Scatter frequency | 1 in 185 |
| Bonus frequency | 1 in 1,558 |
| p99 win (× total bet) | 13.6 |
| Max observed | 829× |

RTP sits high on purpose for a demo; the target for a real build is 96.2% and the lever is the high
symbol pay column in `game/js/engine.js` — trim `tiki` 5-of-a-kind from 130× to about 95× and the
figure lands there. Everything else stays put.

Volatility: medium. p50 is 0 because over half of all spins miss — normal for a 20-line game with a
33% hit rate; the tail is carried by free spins and the pearl pick, not by line hits.

## Rules

- 20 fixed lines, wins pay left to right, wilds substitute.
- Scatter anywhere: 3 pays 3× total bet and triggers 12 free spins, 4 pays 9×, 5 pays 45×.
- Free spins carry a rising pearl multiplier (×1 → ×2 → ×3) and retrigger +2 on 3 scatters.
- 3 bonus buoys on reels 1/3/5 open Pearl Pick: nine clams, one pick, 5× / 15× / 60× total bet.
- Buy bonus costs 100× total bet.

## Verification

```
node tools/smoke.mjs http://127.0.0.1:8099/
```

Drives 26 real spins through the DOM with CDP and reports balance movement, history growth, console
errors and a screenshot. Needs a Chrome with `--remote-debugging-port`.

## Design source

`BRIEF.md` holds the palette, type rules, geometry and paytable. The art rules it states are enforced
in the symbol set: one light source, 7 px outline at 256 px, flat backgrounds, nothing important in the
outer 60 px, and every symbol readable at 40 px in greyscale.

Concept tiles in `assets/` are AI-generated for mood; the shipped symbols in `game/assets/` are the
generated-and-cut production set. Both come from the same palette.

## Notes

- Demo only. No accounts, no server-side state, no real money.
- `assets/svg/` and `design-pack.html` are the earlier document-style pass, kept because the brief
  references them; the game does not use the SVGs.
