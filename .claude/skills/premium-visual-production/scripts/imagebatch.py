#!/usr/bin/env python3
"""Parallel batch: imagebatch.py spec.json [--workers 4] [--only id,id] [--style STYLE.txt] [--manifest m.jsonl]
spec = [{"id","out","prompt","size","quality","complexity","refs":[],"mask":null,"style":true}]"""
import json, os, sys, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(__file__))
import imagegen

def arg(k, d=None):
    return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d

spec = json.load(open(sys.argv[1]))
only = set(arg("--only").split(",")) if arg("--only") else None
style = open(arg("--style")).read() if arg("--style") else ""
man = arg("--manifest", "manifest.jsonl")

def job(j):
    p = j["prompt"] + ("\n\n" + style if style and j.get("style", True) else "")
    return j["id"], imagegen.run(j["out"], p, j.get("size", "1024x1024"), j.get("quality", "high"), j.get("complexity"),
                                 j.get("refs", []), j.get("mask"), j["id"], man)

with cf.ThreadPoolExecutor(int(arg("--workers", 4))) as ex:
    for i, ok in ex.map(job, [j for j in spec if not only or j["id"] in only]):
        print(("DONE " if ok else "FAIL ") + i, flush=True)
