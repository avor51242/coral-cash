#!/usr/bin/env python3
"""Generate individual symbol art in the concept style, then cut the background."""
import base64, json, urllib.request, pathlib, concurrent.futures, io
from PIL import Image

KEY = "sk-nano-0c536204-3211-4b03-bb52-f6964ed36a47"
BASE = "https://nano-gpt.com/api/v1"
OUT = pathlib.Path(__file__).parent / "assets" / "reels"
OUT.mkdir(parents=True, exist_ok=True)

STYLE = ("casual mobile slot game symbol, cartoon, thick dark outline, glossy gradient shading, "
         "saturated reef palette, single centred object, flat pure magenta #FF00FF background, "
         "no text, no frame, no shadow on background, full object visible with margin")

SYMBOLS = {
    "tiki": "golden carved tiki mask with coral teeth and shell eyes",
    "chest": "barnacle-crusted treasure chest bursting with gold coins and pearls",
    "clam": "open giant clam shell holding a glowing pearl",
    "angler": "menacing cute anglerfish with glowing yellow lure and bared teeth",
    "seahorse": "bright purple seahorse with curled tail",
    "starfish": "coral pink starfish with raised bumps",
    "ro-angler": "anglerfish head badge for a WILD symbol, glowing lure",
    "pearl": "huge iridescent pearl orb with a soft glow",
    "buoy": "red and white striped nautical buoy with a rope",
}

ROYALS = {
    "A": "thick beveled letter A carved from coral pink sea glass",
    "K": "thick beveled letter K carved from turquoise sea glass",
    "Q": "thick beveled letter Q carved from amethyst purple sea glass",
    "J": "thick beveled letter J carved from mint green sea glass",
    "10": "thick beveled number 10 carved from gold sea glass",
}


def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(),
                                 headers={"Authorization": "Bearer " + KEY,
                                          "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=600))


def fetch(url):
    return urllib.request.urlopen(url, timeout=240).read()


def make(name, desc):
    try:
        d = post("/images/generations", {
            "model": "bytedance/seedream-v5.5",
            "prompt": f"{desc}, {STYLE}",
            "n": 1, "size": "1k", "aspect_ratio": "1:1"})
        item = d["data"][0]
        raw = base64.b64decode(item["b64_json"]) if item.get("b64_json") else fetch(item["url"])
        src = OUT / f"{name}-raw.png"
        src.write_bytes(raw)

        d2 = post("/images/generations", {
            "model": "birefnet/v2", "image": "data:image/png;base64," + base64.b64encode(raw).decode()})
        it2 = d2["data"][0]
        cut = base64.b64decode(it2["b64_json"]) if it2.get("b64_json") else fetch(it2["url"])
        im = Image.open(io.BytesIO(cut)).convert("RGBA")
        im.thumbnail((512, 512), Image.LANCZOS)
        im.save(OUT / f"{name}.png")
        src.unlink()
        return name, "ok"
    except Exception as e:
        detail = ""
        try:
            detail = e.read().decode()[:180]
        except Exception:
            pass
        return name, f"ERR {e} {detail}"


if __name__ == "__main__":
    jobs = {**SYMBOLS, **ROYALS}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        for r in concurrent.futures.as_completed([ex.submit(make, k, v) for k, v in jobs.items()]):
            print(*r.result(), flush=True)
