# make.fun one-liner entry: writes the entry text to /output/entry.txt.
# No network; deterministic.
# Gate: at most 280 chars; BTC call $54,200 with its own reasoning.
import os
TEXT = "Bitcoin closes 6 December at $54,200. The 12% drop to $52,504 flushed leveraged longs, but buyers stay cautious: the quantum headline keeps fresh money on the sidelines, so the bounce stalls below $55,000 and price settles mid-range, recovering about half the fall."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
p = os.path.join(out, "entry.txt")
with open(p, "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
os.chmod(p, 0o644)
