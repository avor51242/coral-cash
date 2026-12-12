#!/usr/bin/env python3
"""Vector screen mockups for CORAL CASH — precise layout, real text, real symbols."""
import pathlib, random
import cairosvg
from symbols import SYMBOLS, ROYALS, ROYAL_PATHS, DEFS

HERE = pathlib.Path(__file__).parent
OUT = HERE / "assets" / "mockups"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1080, 1920
GOLD = "#F5C13B"
GOLD_D = "#8A5A05"
DARK = "#04121F"
INK = "#10243A"

FONT = "DejaVu Sans"


def layout_defs(uid):
    return f"""
<defs>
  <linearGradient id="bg{uid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1B6F7E"/><stop offset=".45" stop-color="#0B4757"/>
    <stop offset="1" stop-color="#04121F"/>
  </linearGradient>
  <radialGradient id="vig{uid}" cx=".5" cy=".5" r=".75">
    <stop offset=".55" stop-color="#000000" stop-opacity="0"/>
    <stop offset="1" stop-color="#000814" stop-opacity=".75"/>
  </radialGradient>
  <linearGradient id="bar{uid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0B3B4A"/><stop offset="1" stop-color="#061F2B"/>
  </linearGradient>
  <linearGradient id="logoT{uid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFF6D8"/><stop offset=".38" stop-color="#FFC94A"/>
    <stop offset=".62" stop-color="#F09A16"/><stop offset="1" stop-color="#B4640A"/>
  </linearGradient>
  <linearGradient id="cell{uid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#123C4E"/><stop offset=".5" stop-color="#0C2E3E"/>
    <stop offset="1" stop-color="#08202C"/>
  </linearGradient>
  <linearGradient id="spinG{uid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFF0B8"/><stop offset=".4" stop-color="#FFC63C"/>
    <stop offset=".72" stop-color="#E08B0E"/><stop offset="1" stop-color="#9C5A06"/>
  </linearGradient>
  <filter id="soft{uid}" x="-40%" y="-40%" width="180%" height="180%">
    <feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#000814" flood-opacity=".7"/>
  </filter>
  <filter id="small{uid}" x="-40%" y="-40%" width="180%" height="180%">
    <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#000814" flood-opacity=".6"/>
  </filter>
</defs>"""


def logo(cx, cy, uid, scale=1.0):
    return f"""
<g transform="translate({cx} {cy}) scale({scale})">
  <path d="M-300 46 q0 -96 300 -96 q300 0 300 96 v-14 q0 96 -300 96 q-300 0 -300 -96z" fill="#071B26" opacity=".55"/>
  <text x="0" y="-9" text-anchor="middle" font-family="{FONT}" font-size="118" font-weight="900"
        letter-spacing="2" fill="#5A2E00" stroke="#5A2E00" stroke-width="18"
        paint-order="stroke" stroke-linejoin="round">CORAL CASH</text>
  <text x="0" y="-18" text-anchor="middle" font-family="{FONT}" font-size="118" font-weight="900"
        letter-spacing="2" fill="url(#logoT{uid})" stroke="{INK}" stroke-width="7"
        paint-order="stroke" stroke-linejoin="round">CORAL CASH</text>
  <ellipse cx="-150" cy="-52" rx="120" ry="16" fill="#FFFFFF" opacity=".22" transform="rotate(-4 -150 -52)"/>
  <circle cx="286" cy="-40" r="15" fill="#F3E9FF" stroke="{INK}" stroke-width="4"/>
</g>"""


def symbol_svg(name, size, uid):
    if name in SYMBOLS:
        body = SYMBOLS[name][1]
    else:
        ch = name
        light, dark, grad = ROYALS[ch]
        body = f"""<g filter="url(#small)"><rect x="24" y="24" width="208" height="208" rx="34" fill="#0E2A3D" opacity=".5"/>
        <g fill="{grad}" stroke="{INK}" stroke-width="6" stroke-linejoin="round">{ROYAL_PATHS[ch]}</g></g>"""
    s = size / 256
    return f'<g transform="scale({s})">{body}</g>'


def bubble(bx, by, r, op):
    return (f'<circle cx="{bx}" cy="{by}" r="{r}" fill="#BFF3FF" opacity="{op}"/>'
            f'<circle cx="{bx - r*0.32}" cy="{by - r*0.34}" r="{r*0.26}" fill="#FFFFFF" opacity="{op*2.4}"/>')


def screen_main():
    uid = "m"
    random.seed(7)
    cells = [
        ["ro-tiki", "ro-crown" if "ro-crown" in SYMBOLS else "ro-chest", "A", "ro-starfish", "ro-puffer"],
        ["K", "ro-angler-wild", "ro-seahorse", "Q", "ro-clam"],
        ["ro-pearl-scatter", "10", "ro-chest", "J", "ro-bonus-buoy"],
    ]
    gx, gy, cw, gap = 104, 508, 168, 10
    parts = [f'<rect width="{W}" height="{H}" fill="url(#bg{uid})"/>']
    for _ in range(26):
        parts.append(bubble(random.uniform(40, 1040), random.uniform(340, 1500),
                            random.uniform(3, 13), round(random.uniform(.05, .18), 3)))
    # coral silhouettes
    parts.append('''<g opacity=".55" fill="#0A5C63">
      <path d="M-20 1920 q10 -420 90 -520 q40 90 30 200 q60 -140 90 -160 q10 200 -50 320 q70 -60 110 -40 q-60 160 -180 220z"/>
      <path d="M1100 1920 q-10 -420 -90 -520 q-40 90 -30 200 q-60 -140 -90 -160 q-10 200 50 320 q-70 -60 -110 -40 q60 160 180 220z"/></g>''')
    parts.append(f'<rect width="{W}" height="{H}" fill="url(#vig{uid})"/>')
    parts.append(logo(540, 196, uid, 0.92))

    # jackpot plaques
    for x, label, val in ((180, "MINI", "250"), (900, "MEGA", "25 000")):
        parts.append(f'''<g filter="url(#small{uid})">
          <rect x="{x-104}" y="316" width="208" height="78" rx="18" fill="#0A2734" stroke="{GOLD}" stroke-width="5"/>
          <text x="{x}" y="346" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="700"
                letter-spacing="3" fill="#9BE3D6">{label}</text>
          <text x="{x}" y="380" text-anchor="middle" font-family="{FONT}" font-size="34" font-weight="900" fill="{GOLD}">{val}</text></g>''')

    # cabinet frame
    fx, fy, fw, fh = 60, 440, 960, 706
    parts.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="44" fill="#0A2430" stroke="{GOLD_D}" stroke-width="26"/>')
    parts.append(f'<rect x="{fx+6}" y="{fy+6}" width="{fw-12}" height="{fh-12}" rx="38" fill="none" stroke="{GOLD}" stroke-width="7"/>')
    parts.append(f'<rect x="{fx+26}" y="{fy+26}" width="{fw-52}" height="{fh-52}" rx="26" fill="#071E29"/>')

    # reel grid
    parts.append(f'<g filter="url(#soft{uid})"><rect x="{gx-14}" y="{gy-14}" width="{5*cw+4*gap+28}" height="{3*cw+2*gap+28}" rx="26" fill="#05161F"/></g>')
    for r in range(3):
        for c in range(5):
            x = gx + c * (cw + gap)
            y = gy + r * (cw + gap)
            parts.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{cw}" rx="16" fill="url(#cell{uid})" stroke="#0F3E4E" stroke-width="2"/>')
            name = cells[r][c]
            parts.append(f'<g transform="translate({x + cw/2 - 76} {y + cw/2 - 76})">{symbol_svg(name, 152, uid)}</g>')

    # payline highlight
    parts.append(f'''<g opacity=".9"><rect x="{gx-10}" y="{gy + (cw+gap) - 8}" width="{5*cw+4*gap+20}" height="{cw+16}" rx="18"
      fill="none" stroke="#FFE9A8" stroke-width="6" opacity=".55"/></g>''')
    parts.append(f'''<g><rect x="392" y="1064" width="296" height="56" rx="26" fill="#0A2A36" stroke="{GOLD}" stroke-width="3"/>
      <text x="540" y="1101" text-anchor="middle" font-family="{FONT}" font-size="27" font-weight="900" fill="#FFE9A8">WIN 1 240.00</text></g>''')

    # bottom bar
    parts.append(f'<rect x="0" y="1500" width="{W}" height="420" fill="url(#bar{uid})"/>')
    parts.append(f'<rect x="0" y="1500" width="{W}" height="8" fill="{GOLD}" opacity=".75"/>')

    def field(x, y, w, h, label, value, size=34):
        return f'''<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#06202B" stroke="#12505F" stroke-width="3"/>
        <text x="{x+w/2}" y="{y+34}" text-anchor="middle" font-family="{FONT}" font-size="19" letter-spacing="2.5"
              fill="#7FC9BE">{label}</text>
        <text x="{x+w/2}" y="{y+82}" text-anchor="middle" font-family="{FONT}" font-size="{size}" font-weight="900"
              fill="#EAF7F4">{value}</text></g>'''
    parts.append(field(48, 1544, 250, 100, "BALANCE", "9 847.50"))
    parts.append(field(48, 1656, 250, 100, "TOTAL BET", "20.00", 32))

    def pill(x, y, w, h, label, on=False):
        fill = GOLD if on else "#06202B"
        col = INK if on else "#9BE3D6"
        return f'''<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="#12505F" stroke-width="3"/>
        <text x="{x+w/2}" y="{y+h/2+10}" text-anchor="middle" font-family="{FONT}" font-size="25" font-weight="800"
              letter-spacing="2" fill="{col}">{label}</text></g>'''
    parts.append(pill(782, 1544, 250, 100, "AUTOPLAY"))
    parts.append(pill(782, 1656, 250, 100, "TURBO", on=True))

    # bet stepper under right column
    parts.append(f'''<g><circle cx="812" cy="1794" r="34" fill="#06202B" stroke="#12505F" stroke-width="3"/>
      <text x="812" y="1807" text-anchor="middle" font-size="38" fill="#CFEFEA" font-family="{FONT}">&#8722;</text>
      <circle cx="1002" cy="1794" r="34" fill="#06202B" stroke="#12505F" stroke-width="3"/>
      <text x="1002" y="1807" text-anchor="middle" font-size="34" fill="#CFEFEA" font-family="{FONT}">+</text>
      <text x="907" y="1787" text-anchor="middle" font-size="17" letter-spacing="2" font-family="{FONT}" fill="#7FC9BE">BET STEP</text>
      <text x="907" y="1814" text-anchor="middle" font-size="24" font-weight="900" font-family="{FONT}" fill="#EAF7F4">1.00</text></g>''')

    # spin button
    cx, cy = 540, 1706
    parts.append(f'''<g filter="url(#soft{uid})">
      <circle cx="{cx}" cy="{cy}" r="138" fill="#0A2029" stroke="{GOLD_D}" stroke-width="14"/>
      <circle cx="{cx}" cy="{cy}" r="120" fill="url(#spinG{uid})" stroke="{INK}" stroke-width="7"/>
      <ellipse cx="{cx}" cy="{cy-52}" rx="84" ry="32" fill="#FFFFFF" opacity=".35"/>
      <circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="#FFFFFF" stroke-width="3" opacity=".35"/>
      <text x="{cx}" y="{cy+22}" text-anchor="middle" font-family="{FONT}" font-size="52" font-weight="900"
            letter-spacing="3" fill="{INK}">SPIN</text></g>''')

    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{layout_defs(uid)}{DEFS}{"".join(parts)}</svg>'


def screen_bonus():
    uid = "b"
    random.seed(3)
    parts = [f'<rect width="{W}" height="{H}" fill="url(#bg{uid})"/>']
    for _ in range(30):
        parts.append(bubble(random.uniform(30, 1050), random.uniform(200, 1750),
                            random.uniform(3, 15), round(random.uniform(.05, .2), 3)))
    parts.append(f'<rect width="{W}" height="{H}" fill="url(#vig{uid})"/>')

    parts.append(f'''<g><rect x="60" y="70" width="960" height="130" rx="26" fill="#0A2734" stroke="{GOLD}" stroke-width="5"/>
      <text x="540" y="130" text-anchor="middle" font-family="{FONT}" font-size="54" font-weight="900"
            letter-spacing="6" fill="url(#logoT{uid})">FREE SPINS</text>
      <text x="540" y="174" text-anchor="middle" font-family="{FONT}" font-size="28" font-weight="700"
            letter-spacing="4" fill="#9BE3D6">12 SPINS LEFT</text></g>''')

    gx, gy, cw, gap = 104, 330, 168, 10
    grid = [
        ["ro-angler-wild", "A", "ro-seahorse", "ro-starfish", "ro-puffer"],
        ["ro-pearl-scatter", "ro-clam", "K", "ro-chest", "Q"],
        ["J", "ro-starfish", "ro-tiki", "10", "ro-angler-wild"],
    ]
    parts.append(f'<g filter="url(#soft{uid})"><rect x="{gx-14}" y="{gy-14}" width="{5*cw+4*gap+28}" height="{3*cw+2*gap+28}" rx="26" fill="#05161F"/></g>')
    for r in range(3):
        for c in range(5):
            x = gx + c * (cw + gap)
            y = gy + r * (cw + gap)
            parts.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{cw}" rx="16" fill="url(#cell{uid})" stroke="#0F3E4E" stroke-width="2"/>')
            parts.append(f'<g transform="translate({x + cw/2 - 76} {y + cw/2 - 76})">{symbol_svg(grid[r][c], 152, uid)}</g>')

    # multiplier pearls
    for i, (label, col) in enumerate((("x2", "#F3E9FF"), ("x3", "#BFF3FF"), ("x5", "#FFD9F2"))):
        x = 210 + i * 330
        parts.append(f'''<g filter="url(#soft{uid})"><circle cx="{x}" cy="1230" r="86" fill="url(#cell{uid})" stroke="#2E7F92" stroke-width="5"/>
          <circle cx="{x}" cy="1230" r="62" fill="{col}" opacity=".22"/>
          <text x="{x}" y="1258" text-anchor="middle" font-family="{FONT}" font-size="66" font-weight="900" fill="{col}">{label}</text>
          <text x="{x}" y="1352" text-anchor="middle" font-family="{FONT}" font-size="22" letter-spacing="3" fill="#7FC9BE">PEARL MULT</text></g>''')

    # collect meter
    parts.append(f'''<g><rect x="140" y="1430" width="800" height="74" rx="37" fill="#06202B" stroke="#12505F" stroke-width="3"/>
      <rect x="148" y="1438" width="480" height="58" rx="29" fill="{GOLD}" opacity=".85"/>
      <text x="540" y="1478" text-anchor="middle" font-family="{FONT}" font-size="26" font-weight="800" letter-spacing="4" fill="{INK}">COLLECT 6 / 10</text></g>''')

    # retrigger note + spin
    parts.append(f'''<text x="540" y="1596" text-anchor="middle" font-family="{FONT}" font-size="26" font-weight="700"
      fill="#9BE3D6">+2 SPINS PER SCATTER</text>''')
    cx, cy = 540, 1720
    parts.append(f'''<g filter="url(#soft{uid})">
      <circle cx="{cx}" cy="{cy}" r="130" fill="#0A2029" stroke="{GOLD_D}" stroke-width="14"/>
      <circle cx="{cx}" cy="{cy}" r="112" fill="url(#spinG{uid})" stroke="{INK}" stroke-width="7"/>
      <ellipse cx="{cx}" cy="{cy-46}" rx="78" ry="30" fill="#FFFFFF" opacity=".32"/>
      <text x="{cx}" y="{cy+18}" text-anchor="middle" font-family="{FONT}" font-size="44" font-weight="900" fill="{INK}">SPIN</text></g>''')

    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{layout_defs(uid)}{DEFS}{"".join(parts)}</svg>'


def sheet():
    """Symbol sheet with labels for the whole set."""
    uid = "s"
    names = list(SYMBOLS.keys()) + ["A", "K", "Q", "J", "10"]
    cols, cw = 5, 200
    rows = (len(names) + cols - 1) // cols
    W2, H2 = 60 + cols * cw, 190 + rows * 250
    parts = [f'<rect width="{W2}" height="{H2}" fill="#08222D"/>']
    parts.append(f'<text x="30" y="70" font-family="{FONT}" font-size="46" font-weight="900" fill="{GOLD}">CORAL CASH — SYMBOL SET</text>')
    parts.append(f'<text x="30" y="112" font-family="{FONT}" font-size="24" fill="#7FC9BE">thick outline · one light source · lettered specials · 40px greyscale safe</text>')
    for i, n in enumerate(names):
        r, c = divmod(i, cols)
        x = 30 + c * cw
        y = 150 + r * 250
        parts.append(f'<rect x="{x}" y="{y}" width="176" height="176" rx="20" fill="url(#cell{uid})" stroke="#15414F" stroke-width="2"/>')
        parts.append(f'<g transform="translate({x+12} {y+12})">{symbol_svg(n, 152, uid)}</g>')
        label = n.replace("ro-", "").replace("-", " ").upper()
        parts.append(f'<text x="{x+88}" y="{y+206}" text-anchor="middle" font-family="{FONT}" font-size="18" letter-spacing="1.5" fill="#9BE3D6">{label}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W2}" height="{H2}" viewBox="0 0 {W2} {H2}">{layout_defs(uid)}{DEFS}{"".join(parts)}</svg>'


def emit(name, svgtext, width):
    (OUT / f"{name}.svg").write_text(svgtext)
    cairosvg.svg2png(bytestring=svgtext.encode(), write_to=str(OUT / f"{name}.png"),
                     output_width=width, output_height=None)
    print("ok", name)


if __name__ == "__main__":
    emit("main-screen", screen_main(), 1080)
    emit("bonus-screen", screen_bonus(), 1080)
    emit("symbol-sheet", sheet(), 1600)
