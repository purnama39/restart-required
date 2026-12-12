#!/usr/bin/env python3
"""Restart Required to Update: the honest one-line popup (make.fun entry)."""
import os

LINE = ("Updates 2 of 3 installed. Restart required. This update makes restarts "
        "rarer, and your 40 unsaved tabs agree with everything we decide.")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
