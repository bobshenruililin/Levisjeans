"""Run a batch of image jobs in parallel: python3 tools/genbatch.py spec.json [--only id,id] [--workers 4]
spec: [{"id","out","prompt","size","refs":[...],"mask":null,"quality":"high"}]"""
import json, sys, os, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(__file__))
import gen
STYLE = open(os.path.join(os.path.dirname(__file__), "..", "assets", "anatomy", "prompts", "STYLE.txt")).read()

def job(j):
    p = j["prompt"] + ("\n\n" + STYLE if j.get("style", True) else "")
    ok = gen.run(j["out"], p, j.get("size", "1024x1536"), j.get("quality", "high"), j.get("refs", []), j.get("mask"),
                 j["id"], j.get("note", ""), complexity=j.get("complexity"))
    return j["id"], ok

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    w = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 4
    jobs = [j for j in spec if not only or j["id"] in only]
    with cf.ThreadPoolExecutor(w) as ex:
        for i, ok in ex.map(job, jobs):
            print(("DONE " if ok else "FAIL ") + i, flush=True)
