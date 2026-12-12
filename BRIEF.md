# CORAL CASH — Slot Design Brief

Working title: **CORAL CASH**. Reef / underwater theme, matching the reference set
(Summer Bliss at the Beach, Whale Baby, Lucky Fishing): cartoon-casual, thick outlines,
glossy shading, saturated teal / coral / gold palettes, 5x3 reels, single-screen portrait
layout, chunky gold spin button.

## Why the references work (and what to keep)
- A single bright focal hero (mascot or object) sits beside the grid and sells the theme
  without competing with it.
- Frame is thick, ornate and instantly readable as a "machine" — coral columns, barnacle
  and rope trim, gold bevel. It does the cabinet work so symbols stay legible.
- Special symbols are lettered and colour-blocked hard (WILD / SCATTER / BONUS) so they
  read in 40 px on a phone. Never rely on art alone.

## What to fix
- Reference sets are over-saturated at equal volume everywhere. CORAL CASH keeps the
  background one value-step darker than the symbols so the grid always wins.
- Reference paytables are near-invisible. Every symbol here gets a unique silhouette,
  colour family and value tier.
- Tiki/royal aesthetics drift away from underwater. Each high symbol stays a sea creature
  or reef object.

## Palette
| Role | Hex | Use |
|---|---|---|
| Deep water | `#04121F` | outer vignette, UI text on light |
| Night reef | `#0E2A3D` | reel cell base |
| Mid teal | `#0C7B79` | background mid |
| Sea glass | `#2FC4B2` | accents, frame trim |
| Coral | `#FF6F61` | primary accent, CTA hover |
| Coral dark | `#C22F32` | coral shading |
| Pearl | `#F3E9FF` | scatter, pearl currency |
| Gold | `#F5C13B` | spin button, jackpots, frame |
| Gold dark | `#8A5A05` | gold shading |
| Amethyst | `#A855F7` | wild, bonus depth |
Plus `#FFE9A8` gold highlight, `#FFB3A7` coral highlight.

## Type
- Logo: chunky rounded slab, wet gloss, gold bevel on coral — no thin strokes.
- Symbol lettering (WILD / SCATTER / BONUS / royals): heavy geometric, 8 px dark outline,
  white or dark fill only. Minimum 26 px cap height at 1080 wide.
- UI numerals: tabular, heavy, 3 px dark outline for contrast over art.

## Grid and geometry (1080 x 1920 reference)
- 5 reels x 3 rows, cell 176 x 176, gap 12, grid 944 wide centred.
- Reel frame inset 68 px, ornament ring 68 px.
- Symbol art inset 18 px in cell, safe area 140 x 140.
- Logo band y = 120–330. Jackpot plaques at y = 96, 220 wide, diagonal corners.
- Bottom bar y = 1560–1860: spin 232 px circle centre, bet stepper left, autoplay/turbo right.

## Paytable (medium volatility demo)
| Symbol | 5 | 4 | 3 |
|---|---|---|---|
| Tiki mask | 12.0x | 4.0x | 1.2x |
| Treasure chest | 8.0x | 2.5x | 0.8x |
| Clam + pearl | 6.0x | 2.0x | 0.6x |
| Anglerfish | 5.0x | 1.5x | 0.5x |
| Seahorse | 4.0x | 1.2x | 0.4x |
| Starfish | 3.0x | 1.0x | 0.3x |
| A / K / Q / J / 10 | 2.0x | 0.6x | 0.2x |
RTP target 96.2%, hit rate ~24%, max win 25,000x (MEGA).

## Features
- **WILD** — anglerfish, lur glowing. Substitutes all except SCATTER and BONUS.
- **SCATTER** — pearl. 3+ anywhere pays 2x and triggers 12 free spins.
- **BONUS** — chest. 3+ on reels 1/3/5 opens the Pearl Pick: 9 clams, 3 contain
  multipliers, rest empty.
- Free spins carry persistent pearl multipliers x2 / x3 / x5, +2 spins per scatter.

## Rules of the art
1. One light source, top-left, 35 degrees. Every highlight obeys it.
2. Dark outline 7 px at 256 px symbol size, never lighter than `#10243A`.
3. Symbol backgrounds stay flat; only frame and hero get gradients and glow.
4. Nothing important in the outer 60 px except frame ornaments.
5. Symbols must survive 40 px greyscale. Test each one before approval.
