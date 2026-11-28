#!/usr/bin/env python3
"""Summarise a manifest: cost.py manifest.jsonl"""
import json, sys, collections
rows = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
tot = sum(r.get("est_cost_usd") or 0 for r in rows)
by = collections.Counter(r.get("quality") for r in rows if not r.get("failed"))
print(f"calls {len(rows)} · failed {sum(1 for r in rows if r.get('failed'))} · by quality {dict(by)}")
print(f"output tokens {sum((r.get('usage') or {}).get('output_tokens', 0) for r in rows):,} · est. cost ${tot:.2f} (estimate; check the provider's price list)")
