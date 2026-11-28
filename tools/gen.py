"""Image generation via the OpenAI Images API (auth is injected by the network proxy).

    python3 tools/gen.py OUT.png "prompt" [--size 1024x1536] [--quality high] [--ref a.png --ref b.png] [--mask m.png]
                         [--ref-id M0] [--note "..."]

With --ref the edits endpoint is used (reference images keep the pair consistent).
Every take is logged to assets/anatomy/ledger.csv (decision 'pending' until reviewed).
"""
import argparse, base64, csv, datetime, json, os, sys, time
import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MODEL = os.environ.get("IMG_MODEL", "gpt-image-2.6-sunburst")
GEN = "https://api.openai.com/v1/images/generations"
EDIT = "https://api.openai.com/v1/images/edits"
LEDGER = os.path.join(ROOT, "assets", "anatomy", "ledger.csv")
MANIFEST = os.path.join(ROOT, "assets", "anatomy", "manifest.jsonl")
# Cost estimate per 1M tokens (USD). The model's own price list may differ: treat as an estimate.
RATE = {"image_out": float(os.environ.get("IMG_RATE_OUT", 40)), "image_in": float(os.environ.get("IMG_RATE_IN", 10)),
        "text_in": float(os.environ.get("IMG_RATE_TXT", 5))}


def manifest(entry):
    with open(MANIFEST, "a") as f:
        f.write(json.dumps(entry) + "\n")


def est_cost(u):
    if not u:
        return None
    o = u.get("output_tokens", 0)
    d = u.get("input_tokens_details", {}) or {}
    return round((o * RATE["image_out"] + d.get("image_tokens", 0) * RATE["image_in"] + d.get("text_tokens", 0) * RATE["text_in"]) / 1e6, 4)


def log(file, prompt_ref, decision, reason):
    new = not os.path.exists(LEDGER)
    with open(LEDGER, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["file", "model", "prompt_ref", "date", "decision", "reason"])
        w.writerow([file, MODEL, prompt_ref, datetime.date.today().isoformat(), decision, reason])


def run(out, prompt, size="1024x1536", quality="high", refs=(), mask=None, prompt_ref="", note="", retries=3, complexity=None):
    hdr = {"Authorization": "Bearer proxy-injected"}          # placeholder; the proxy supplies the real key
    for attempt in range(retries + 1):
        t0 = time.time()
        if refs:
            files = [("image[]", (os.path.basename(r), open(r, "rb"), "image/png")) for r in refs]
            if mask:
                files.append(("mask", (os.path.basename(mask), open(mask, "rb"), "image/png")))
            data = {"model": MODEL, "prompt": prompt, "size": size, "quality": quality, "n": "1"}
            if complexity:
                data["complexity"] = complexity
            try:
                r = requests.post(EDIT, headers=hdr, data=data, files=files, timeout=900)
            except requests.exceptions.RequestException as e:
                print(f"network error (attempt {attempt + 1}): {type(e).__name__}", file=sys.stderr)
                time.sleep(15 * (attempt + 1))
                continue
        else:
            body = {"model": MODEL, "prompt": prompt, "size": size, "quality": quality, "n": 1}
            if complexity:
                body["complexity"] = complexity
            try:
                r = requests.post(GEN, headers={**hdr, "Content-Type": "application/json"}, data=json.dumps(body), timeout=900)
            except requests.exceptions.RequestException as e:
                print(f"network error (attempt {attempt + 1}): {type(e).__name__}", file=sys.stderr)
                time.sleep(15 * (attempt + 1))
                continue
        dt = time.time() - t0
        if r.status_code == 200:
            d = r.json()["data"][0]
            raw = base64.b64decode(d["b64_json"]) if d.get("b64_json") else requests.get(d["url"], timeout=120).content
            os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
            open(out, "wb").write(raw)
            u = r.json().get("usage")
            log(os.path.relpath(out, ROOT), prompt_ref, "pending", note or f"{size} {quality} {dt:.0f}s")
            manifest(dict(file=os.path.relpath(out, ROOT), id=prompt_ref, model=MODEL, endpoint="edits" if refs else "generations",
                          size=size, quality=quality, complexity=complexity, refs=[os.path.relpath(x, ROOT) for x in refs],
                          mask=os.path.relpath(mask, ROOT) if mask else None, seconds=round(dt), usage=u,
                          est_cost_usd=est_cost(u), prompt=prompt, date=datetime.datetime.now().isoformat(timespec="seconds")))
            print(f"OK {out} ({dt:.0f}s)")
            return True
        msg = r.text[:600]
        print(f"HTTP {r.status_code} ({dt:.0f}s): {msg}", file=sys.stderr)
        if r.status_code in (429, 500, 502, 503, 504) and attempt < retries:
            time.sleep(8 * (attempt + 1))
            continue
        log(os.path.relpath(out, ROOT), prompt_ref, "failed", f"HTTP {r.status_code}")
        manifest(dict(file=os.path.relpath(out, ROOT), id=prompt_ref, model=MODEL, failed=r.status_code, error=msg[:300],
                      date=datetime.datetime.now().isoformat(timespec="seconds")))
        return False


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("prompt")
    ap.add_argument("--size", default="1024x1536")
    ap.add_argument("--quality", default="high")
    ap.add_argument("--ref", action="append", default=[])
    ap.add_argument("--mask")
    ap.add_argument("--ref-id", default="")
    ap.add_argument("--note", default="")
    ap.add_argument("--complexity", default=None)
    a = ap.parse_args()
    p = a.prompt
    if p.startswith("@"):
        p = open(p[1:]).read()
    ok = run(a.out, p, a.size, a.quality, a.ref, a.mask, a.ref_id, a.note, complexity=a.complexity)
    sys.exit(0 if ok else 1)
