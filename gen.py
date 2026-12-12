#!/usr/bin/env python3
"""Image generation helper for the Coral Cash slot design pack."""
import base64, json, sys, urllib.request, pathlib, concurrent.futures

KEY = "sk-nano-0c536204-3211-4b03-bb52-f6964ed36a47"
URL = "https://nano-gpt.com/api/v1/images/generations"
OUT = pathlib.Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)


def gen(name, prompt, model="bytedance/seedream-v5.5", size="2k", ar="1:1", n=1):
    body = {"model": model, "prompt": prompt, "n": n, "size": size, "aspect_ratio": ar}
    req = urllib.request.Request(
        URL, data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=600))
        saved = []
        for i, item in enumerate(d.get("data", [])):
            b = item.get("b64_json")
            suffix = f"-{i}" if i else ""
            p = OUT / f"{name}{suffix}.png"
            if b:
                p.write_bytes(base64.b64decode(b))
            elif item.get("url"):
                p.write_bytes(urllib.request.urlopen(item["url"], timeout=300).read())
            saved.append(str(p))
        return name, saved
    except Exception as e:
        detail = ""
        try:
            detail = e.read().decode()[:200]
        except Exception:
            pass
        return name, f"ERR {e} {detail}"


if __name__ == "__main__":
    jobs = json.load(open(sys.argv[1]))
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(gen, **j) for j in jobs]
        for f in concurrent.futures.as_completed(futs):
            print(*f.result(), flush=True)
