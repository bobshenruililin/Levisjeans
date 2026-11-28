#!/usr/bin/env python3
"""Portable OpenAI Images client (auth injected by the network proxy; never pass a real key).

  imagegen.py OUT "prompt|@file" [--size WxH] [--quality low|medium|high|max] [--complexity high]
              [--ref img ...] [--mask rgba.png] [--id ID] [--manifest path] [--model M]
With --ref the edits endpoint is used. Appends one JSON line per call to the manifest.
"""
import argparse, base64, datetime, json, os, sys, time
import requests

GEN = "https://api.openai.com/v1/images/generations"
EDIT = "https://api.openai.com/v1/images/edits"
RATE_OUT = float(os.environ.get("IMG_RATE_OUT", 40))   # USD per 1M image output tokens (estimate)
RATE_IN = float(os.environ.get("IMG_RATE_IN", 10))     # USD per 1M image input tokens (estimate)
RATE_TXT = float(os.environ.get("IMG_RATE_TXT", 5))    # USD per 1M text input tokens (estimate)


def est_cost(u):
    if not u:
        return None
    d = u.get("input_tokens_details") or {}
    return round((u.get("output_tokens", 0) * RATE_OUT + d.get("image_tokens", 0) * RATE_IN + d.get("text_tokens", 0) * RATE_TXT) / 1e6, 4)


def run(out, prompt, size="1024x1024", quality="high", complexity=None, refs=(), mask=None, ident="", manifest="manifest.jsonl",
        model="gpt-image-2.6-sunburst", retries=2):
    hdr = {"Authorization": "Bearer proxy-injected"}   # placeholder only; the proxy replaces it
    for attempt in range(retries + 1):
        t0 = time.time()
        if refs:
            files = [("image[]", (os.path.basename(r), open(r, "rb"), "image/png")) for r in refs]
            if mask:
                files.append(("mask", (os.path.basename(mask), open(mask, "rb"), "image/png")))
            data = {"model": model, "prompt": prompt, "size": size, "quality": quality, "n": "1"}
            if complexity:
                data["complexity"] = complexity
            try:
                r = requests.post(EDIT, headers=hdr, data=data, files=files, timeout=900)
            except requests.exceptions.RequestException as e:
                print(f"network error (attempt {attempt + 1}): {type(e).__name__}", file=sys.stderr)
                time.sleep(15 * (attempt + 1)); continue
        else:
            body = {"model": model, "prompt": prompt, "size": size, "quality": quality, "n": 1}
            if complexity:
                body["complexity"] = complexity
            try:
                r = requests.post(GEN, headers={**hdr, "Content-Type": "application/json"}, data=json.dumps(body), timeout=900)
            except requests.exceptions.RequestException as e:
                print(f"network error (attempt {attempt + 1}): {type(e).__name__}", file=sys.stderr)
                time.sleep(15 * (attempt + 1)); continue
        dt = round(time.time() - t0)
        entry = dict(file=out, id=ident, model=model, endpoint="edits" if refs else "generations", size=size, quality=quality,
                     complexity=complexity, refs=list(refs), mask=mask, seconds=dt, prompt=prompt,
                     date=datetime.datetime.now().isoformat(timespec="seconds"))
        if r.status_code == 200:
            j = r.json()
            d = j["data"][0]
            raw = base64.b64decode(d["b64_json"]) if d.get("b64_json") else requests.get(d["url"], timeout=120).content
            os.makedirs(os.path.dirname(os.path.abspath(out)) or ".", exist_ok=True)
            open(out, "wb").write(raw)
            entry.update(usage=j.get("usage"), est_cost_usd=est_cost(j.get("usage")))
            open(manifest, "a").write(json.dumps(entry) + "\n")
            print(f"OK {out} {dt}s ~${entry['est_cost_usd']}")
            return True
        print(f"HTTP {r.status_code} ({dt}s): {r.text[:500]}", file=sys.stderr)   # error bodies never contain the key
        if r.status_code in (429, 500, 502, 503, 504) and attempt < retries:
            time.sleep(10 * (attempt + 1))
            continue
        entry.update(failed=r.status_code, error=r.text[:300])
        open(manifest, "a").write(json.dumps(entry) + "\n")
        return False


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("prompt")
    ap.add_argument("--size", default="1024x1024"); ap.add_argument("--quality", default="high")
    ap.add_argument("--complexity"); ap.add_argument("--ref", action="append", default=[]); ap.add_argument("--mask")
    ap.add_argument("--id", default=""); ap.add_argument("--manifest", default="manifest.jsonl")
    ap.add_argument("--model", default="gpt-image-2.6-sunburst"); ap.add_argument("--style")
    a = ap.parse_args()
    p = open(a.prompt[1:]).read() if a.prompt.startswith("@") else a.prompt
    if a.style:
        p += "\n\n" + open(a.style).read()
    sys.exit(0 if run(a.out, p, a.size, a.quality, a.complexity, a.ref, a.mask, a.id, a.manifest, a.model) else 1)
