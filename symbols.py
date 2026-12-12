#!/usr/bin/env python3
"""Hand-authored vector symbol set for CORAL CASH (production-style SVG icons)."""
import pathlib

OUT = pathlib.Path(__file__).parent / "assets" / "svg"
OUT.mkdir(parents=True, exist_ok=True)

DEFS = """
<defs>
  <linearGradient id="gGold" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFE9A8"/><stop offset=".45" stop-color="#F5C13B"/>
    <stop offset=".75" stop-color="#C98A12"/><stop offset="1" stop-color="#8A5A05"/>
  </linearGradient>
  <linearGradient id="gCoral" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFB3A7"/><stop offset=".5" stop-color="#FF6F61"/>
    <stop offset="1" stop-color="#C22F32"/>
  </linearGradient>
  <linearGradient id="gTeal" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#9BF0E4"/><stop offset=".5" stop-color="#2FC4B2"/>
    <stop offset="1" stop-color="#0C7B79"/>
  </linearGradient>
  <linearGradient id="gPearl" x1=".20" y1="0" x2=".8" y2="1">
    <stop offset="0" stop-color="#FFFFFF"/><stop offset=".4" stop-color="#F3E9FF"/>
    <stop offset=".7" stop-color="#C9D8FF"/><stop offset="1" stop-color="#8FA8DA"/>
  </linearGradient>
  <linearGradient id="gPurple" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#D8A6FF"/><stop offset=".55" stop-color="#A855F7"/>
    <stop offset="1" stop-color="#5B1E8C"/>
  </linearGradient>
  <linearGradient id="gGloss" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity=".85"/>
    <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="gLure" cx=".5" cy=".45" r=".55">
    <stop offset="0" stop-color="#FFFBE0"/><stop offset=".5" stop-color="#FFD447"/>
    <stop offset="1" stop-color="#FF9A00" stop-opacity="0"/>
  </radialGradient>
  <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%">
    <feDropShadow dx="0" dy="6" stdDeviation="5" flood-color="#04121F" flood-opacity=".55"/>
  </filter>
  <filter id="glow" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="7" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>
"""

STROKE = 'stroke="#10243A" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
THIN = 'stroke="#10243A" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
HAIR = 'stroke="#10243A" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
MICRO = 'stroke="#10243A" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
TINY = 'stroke="#10243A" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'


def svg(body, label, size=256):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="{size}" height="{size}" role="img" aria-label="{label}">
{DEFS}
{body}
</svg>
"""


SYMBOLS = {
    "ro-puffer": ("Pufferfish high paying symbol", f"""
<g filter="url(#shadow)">
  <circle cx="128" cy="128" r="74" fill="url(#gCoral)" {STROKE}/>
  <g fill="#C22F32" opacity=".85">
    <circle cx="82" cy="94" r="9"/><circle cx="104" cy="72" r="7"/><circle cx="128" cy="64" r="8"/>
    <circle cx="152" cy="74" r="7"/><circle cx="176" cy="96" r="9"/><circle cx="184" cy="126" r="8"/>
    <circle cx="176" cy="156" r="9"/><circle cx="152" cy="180" r="7"/><circle cx="126" cy="190" r="8"/>
    <circle cx="100" cy="180" r="7"/><circle cx="80" cy="158" r="9"/><circle cx="72" cy="126" r="8"/>
  </g>
  <ellipse cx="128" cy="106" rx="52" ry="30" fill="#FFD9D1" opacity=".55"/>
  <ellipse cx="128" cy="128" rx="52" ry="44" fill="#FFE9E2" opacity=".95"/>
  <circle cx="108" cy="120" r="13" fill="#FFFFFF" {HAIR}/>
  <circle cx="111" cy="121" r="6.5" fill="#10243A"/>
  <circle cx="150" cy="120" r="13" fill="#FFFFFF" {HAIR}/>
  <circle cx="153" cy="121" r="6.5" fill="#10243A"/>
  <path d="M118 148 q10 12 21 0" fill="none" stroke="#10243A" stroke-width="6" stroke-linecap="round"/>
  <path d="M60 128 q-18 -10 -26 6 q16 10 26 -6z" fill="url(#gCoral)" {THIN}/>
  <path d="M196 128 q18 -10 26 6 q-16 10 -26 -6z" fill="url(#gCoral)" {THIN}/>
</g>"""),

    "ro-seahorse": ("Seahorse high paying symbol", f"""
<g filter="url(#shadow)">
  <path d="M150 44 q34 4 34 32 q0 20 -18 28 q-6 16 6 26 q22 18 4 46 q-14 22 -40 24 q-24 2 -34 -16 q-8 -16 6 -26 q14 -8 10 -24 q-4 -20 10 -30 q-16 -14 -10 -34 q6 -22 32 -26z"
        fill="url(#gPurple)" {STROKE}/>
  <path d="M150 44 l-6 -26 l22 12 l10 -22 l6 26 z" fill="url(#gGold)" {THIN}/>
  <path d="M96 196 q-16 10 -6 26 q14 10 26 -6 z" fill="url(#gGold)" {THIN}/>
  <circle cx="158" cy="66" r="11" fill="#FFFFFF" {HAIR}/>
  <circle cx="160" cy="67" r="5.5" fill="#10243A"/>
  <path d="M120 88 q14 10 30 4" fill="none" stroke="#FFD447" stroke-width="7" stroke-linecap="round" opacity=".9"/>
  <g fill="#FFD447" opacity=".85">
    <circle cx="128" cy="118" r="5"/><circle cx="122" cy="140" r="5"/><circle cx="130" cy="162" r="5"/>
  </g>
  <ellipse cx="132" cy="70" rx="18" ry="9" fill="#FFFFFF" opacity=".35" transform="rotate(-25 132 70)"/>
</g>"""),

    "ro-clam": ("Clam with pearl high paying symbol", f"""
<g filter="url(#shadow)">
  <path d="M128 196 q-76 -8 -84 -66 q40 22 84 22 q44 0 84 -22 q-8 58 -84 66z" fill="url(#gPearl)" {STROKE}/>
  <path d="M128 152 q-52 0 -88 -26 q34 -40 88 -40 q54 0 88 40 q-36 26 -88 26z" fill="url(#gPearl)" {STROKE}/>
  <g stroke="#8FA8DA" stroke-width="4" fill="none" opacity=".8">
    <path d="M128 86 v66"/><path d="M106 88 l-8 62"/><path d="M150 88 l8 62"/>
    <path d="M84 96 l-10 52"/><path d="M172 96 l10 52"/>
  </g>
  <circle cx="128" cy="140" r="34" fill="#FFFFFF" opacity=".55" filter="url(#glow)"/>
  <circle cx="128" cy="140" r="26" fill="url(#gPearl)" {HAIR}/>
  <ellipse cx="119" cy="131" rx="9" ry="6" fill="#FFFFFF" opacity=".95" transform="rotate(-30 119 131)"/>
</g>"""),

    "ro-starfish": ("Starfish medium symbol", f"""
<g filter="url(#shadow)">
  <path d="M128 36 l22 52 l56 4 l-43 36 l14 55 l-49 -30 l-49 30 l14 -55 l-43 -36 l56 -4z"
        fill="url(#gCoral)" {STROKE}/>
  <g fill="#FFD447" opacity=".9">
    <circle cx="128" cy="72" r="5"/><circle cx="104" cy="110" r="5"/><circle cx="152" cy="110" r="5"/>
    <circle cx="112" cy="152" r="5"/><circle cx="144" cy="152" r="5"/>
  </g>
  <ellipse cx="116" cy="86" rx="16" ry="9" fill="#FFFFFF" opacity=".4" transform="rotate(-35 116 86)"/>
</g>"""),

    "ro-tiki": ("Tiki mask high paying symbol", f"""
<g filter="url(#shadow)">
  <rect x="72" y="36" width="112" height="184" rx="26" fill="url(#gGold)" {STROKE}/>
  <rect x="88" y="54" width="80" height="26" rx="10" fill="#8A5A05" opacity=".55"/>
  <path d="M96 106 l28 0 l-14 20z" fill="#10243A"/>
  <path d="M132 106 l28 0 l-14 20z" fill="#10243A"/>
  <path d="M100 152 q28 22 56 0" fill="#10243A"/>
  <g fill="#10243A">
    <rect x="112" y="150" width="10" height="16" rx="3"/><rect x="134" y="150" width="10" height="16" rx="3"/>
  </g>
  <path d="M72 88 l-22 -12 l6 22 z" fill="url(#gCoral)" {THIN}/>
  <path d="M184 88 l22 -12 l-6 22 z" fill="url(#gCoral)" {THIN}/>
  <ellipse cx="104" cy="66" rx="12" ry="7" fill="#FFFFFF" opacity=".45" transform="rotate(-20 104 66)"/>
</g>"""),

    "ro-chest": ("Treasure chest bonus symbol", f"""
<g filter="url(#shadow)">
  <path d="M56 118 q0 -46 72 -46 q72 0 72 46 v14 h-144z" fill="url(#gGold)" {STROKE}/>
  <rect x="56" y="132" width="144" height="72" rx="10" fill="#9B5A22" {STROKE}/>
  <rect x="56" y="132" width="144" height="16" fill="url(#gGold)" {HAIR}/>
  <rect x="116" y="126" width="24" height="34" rx="6" fill="url(#gGold)" {HAIR}/>
  <circle cx="128" cy="146" r="5" fill="#10243A"/>
  <g>
    <circle cx="88" cy="128" r="12" fill="url(#gPearl)" {MICRO}/>
    <circle cx="168" cy="126" r="10" fill="url(#gPearl)" {MICRO}/>
    <circle cx="150" cy="124" r="7" fill="#FFD447" {TINY}/>
  </g>
  <ellipse cx="96" cy="150" rx="14" ry="7" fill="#FFFFFF" opacity=".22" transform="rotate(-20 96 150)"/>
</g>"""),

    "ro-angler-wild": ("Wild anglerfish symbol", f"""
<g filter="url(#shadow)">
  <path d="M44 148 q26 -66 96 -66 q54 0 78 40 q-22 44 -78 44 q-70 0 -96 -18z"
        fill="url(#gPurple)" {STROKE}/>
  <path d="M196 108 l38 -18 l-12 34 z" fill="url(#gPurple)" {THIN}/>
  <g fill="#FFFFFF">
    <path d="M74 128 l14 18 l6 -18z"/><path d="M96 128 l14 18 l6 -18z"/>
    <path d="M118 128 l14 18 l6 -18z"/><path d="M140 128 l14 18 l6 -18z"/>
  </g>
  <path d="M96 96 q-6 -44 12 -52 q14 -6 16 8" fill="none" stroke="#10243A" stroke-width="8" stroke-linecap="round"/>
  <circle cx="124" cy="40" r="30" fill="url(#gLure)"/>
  <circle cx="124" cy="40" r="12" fill="#FFFBE0" stroke="#FF9A00" stroke-width="5"/>
  <circle cx="76" cy="116" r="13" fill="#FFFFFF" {HAIR}/>
  <circle cx="80" cy="117" r="6" fill="#10243A"/>
  <ellipse cx="70" cy="98" rx="18" ry="8" fill="#FFFFFF" opacity=".3" transform="rotate(-30 70 98)"/>
</g>"""),

    "ro-pearl-scatter": ("Scatter pearl symbol", f"""
<g filter="url(#shadow)">
  <circle cx="128" cy="132" r="76" fill="url(#gPearl)" {STROKE}/>
  <circle cx="128" cy="132" r="76" fill="none" stroke="#FFFFFF" stroke-width="3" opacity=".7"/>
  <circle cx="128" cy="132" r="60" fill="none" stroke="#B9C9F0" stroke-width="4" opacity=".8"/>
  <ellipse cx="102" cy="100" rx="26" ry="16" fill="#FFFFFF" opacity=".9" transform="rotate(-30 102 100)"/>
  <ellipse cx="158" cy="176" rx="18" ry="9" fill="#FFFFFF" opacity=".35"/>
  <g filter="url(#glow)" opacity=".9">
    <path d="M128 56 l7 16 l16 7 l-16 7 l-7 16 l-7 -16 l-16 -7 l16 -7z" fill="#FFFFFF"/>
  </g>
</g>"""),

    "ro-bonus-buoy": ("Bonus buoy symbol", f"""
<g filter="url(#shadow)">
  <path d="M128 40 q34 0 34 30 q0 22 -34 30 q-34 -8 -34 -30 q0 -30 34 -30z" fill="url(#gCoral)" {STROKE}/>
  <rect x="94" y="94" width="68" height="92" rx="20" fill="#F4F7FB" {STROKE}/>
  <rect x="94" y="118" width="68" height="26" fill="url(#gCoral)" {HAIR}/>
  <rect x="94" y="166" width="68" height="20" fill="url(#gCoral)" {HAIR}/>
  <ellipse cx="110" cy="106" rx="12" ry="7" fill="#FFFFFF" opacity=".6"/>
</g>"""),
}

ROYALS = {
    "A": ("#FF6F61", "#C22F32", "url(#gCoral)"),
    "K": ("#2FC4B2", "#0C7B79", "url(#gTeal)"),
    "Q": ("#A855F7", "#5B1E8C", "url(#gPurple)"),
    "J": ("#7EDC9A", "#1E7A46", "url(#gTeal)"),
    "10": ("#FFD447", "#B8860B", "url(#gGold)"),
}
ROYAL_PATHS = {
    "A": '<path d="M128 48 l58 160 h-32 l-10 -32 h-32 l-10 32 h-32z M128 108 l-10 40 h20z"/>',
    "K": '<path d="M88 48 h28 v64 l40 -64 h34 l-44 68 l48 92 h-34 l-34 -66 -10 16 v50 h-28z"/>',
    "Q": '<path d="M128 44 a62 62 0 1 1 -0.1 0z M176 176 l24 26 l-22 6 l-14 -20z"/>',
    "J": '<path d="M148 48 h28 v112 a44 44 0 0 1 -88 0 h28 a16 16 0 0 0 32 0z"/>',
    "10": '<path fill-rule="evenodd" d="M62 60 h34 v136 h-34z M156 60 a44 66 0 1 1 -0.1 0z M156 88 a22 38 0 1 1 -0.1 0z"/>',
}


def write():
    for name, (label, body) in SYMBOLS.items():
        (OUT / f"{name}.svg").write_text(svg(body, label))

    for ch, (light, dark, grad) in ROYALS.items():
        path = ROYAL_PATHS[ch]
        body = f"""
<g filter="url(#shadow)">
  <rect x="24" y="24" width="208" height="208" rx="34" fill="#0E2A3D" opacity=".55"/>
  <rect x="24" y="24" width="208" height="208" rx="34" fill="none" stroke="{light}" stroke-width="4" opacity=".55"/>
  <g fill="{grad}" stroke="#10243A" stroke-width="6" stroke-linejoin="round">{path}</g>
  <g fill="#FFFFFF" opacity=".42"><path d="M60 44 h60 l-40 34 h-20z"/></g>
</g>"""
        (OUT / f"royal-{ch}.svg").write_text(svg(body, f"Royal {ch} low symbol", 224))

    # wild overlay badge
    (OUT / "badge-wild.svg").write_text(svg(f"""
<g filter="url(#shadow)">
  <path d="M12 84 q0 -36 34 -36 h164 q34 0 34 36 v88 q0 36 -34 36 h-164 q-34 0 -34 -36z" fill="url(#gGold)" {STROKE}/>
  <text x="128" y="164" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-size="64"
        font-weight="900" letter-spacing="4" fill="#10243A">WILD</text>
</g>""", "Wild badge"))
    print("wrote", len(list(OUT.glob("*.svg"))), "svgs")


if __name__ == "__main__":
    write()
