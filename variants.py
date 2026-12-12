#!/usr/bin/env python3
"""Alternate palette variants of the main screen — proves the theme is a system, not a one-off."""
import pathlib, cairosvg

HERE = pathlib.Path(__file__).parent
OUT = HERE / "assets" / "mockups"
SRC = (OUT / "main-screen.svg").read_text()

VARIANTS = {
    "variant-abyss": {
        "name": "Abyss Gold",
        "map": {
            "#1B6F7E": "#2A2350", "#0B4757": "#161235", "#04121F": "#07040F",
            "#0A2430": "#100B22", "#071E29": "#0B0720", "#0C2E3E": "#141030",
            "#123C4E": "#1A1440", "#0C7B79": "#3B2E86", "#2FC4B2": "#7B6BFF",
            "#0A5C63": "#2C2270", "#FF6F61": "#FF8A3D", "#FFB3A7": "#FFC79A",
            "#C22F32": "#C24A0E", "#FFE9A8": "#FFD79A", "#FFD9D1": "#FFE7CE",
            "#A855F7": "#E0A34A", "#D8A6FF": "#F5CE8A", "#5B1E8C": "#8A4A12",
            "#9BE3D6": "#C0B4FF", "#7FC9BE": "#A99EFF", "#86CFC4": "#B4ABFF",
            "#BFF3FF": "#CFC6FF", "#0F3E4E": "#221A50", "#12505F": "#2B2270",
            "#1E6D7C": "#3D31A0", "#CFEFEA": "#E6E1FF", "#EAF7F4": "#F4F1FF",
        },
    },
    "variant-sunbleached": {
        "name": "Sunbleached",
        "map": {
            "#1B6F7E": "#7FD3E0", "#0B4757": "#4FB6C9", "#04121F": "#1B4A57",
            "#0A2430": "#2C6E7C", "#071E29": "#245F6C", "#0C2E3E": "#3F8A99",
            "#123C4E": "#59A6B3", "#0C7B79": "#0E8F86", "#2FC4B2": "#25D6BD",
            "#0A5C63": "#1FA79C", "#FF6F61": "#FF5F4D", "#FFB3A7": "#FFC3B6",
            "#C22F32": "#D33B2F", "#FFE9A8": "#FFF4CE", "#FFD9D1": "#FFEFE8",
            "#A855F7": "#9A4BF0", "#D8A6FF": "#E6C2FF", "#5B1E8C": "#6B23A0",
            "#9BE3D6": "#D8FAF6", "#7FC9BE": "#C6F3ED", "#86CFC4": "#CBF5EF",
            "#BFF3FF": "#E6FDFF", "#0F3E4E": "#4F97A6", "#12505F": "#3D8493",
            "#1E6D7C": "#2F94A4", "#CFEFEA": "#F2FEFD", "#EAF7F4": "#FFFFFF",
        },
    },
}

for key, v in VARIANTS.items():
    svg = SRC
    for a, b in v["map"].items():
        svg = svg.replace(a, b)
    (OUT / f"{key}.svg").write_text(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(OUT / f"{key}.png"), output_width=1080)
    print("ok", key, v["name"])
