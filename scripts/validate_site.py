#!/usr/bin/env python3
"""Validate the static site before it is deployed.

Checks that every local asset referenced by index.html exists and that the
expected 60 illustrations are present and non-empty.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
EXPECTED_ILLUSTRATIONS = 60

errors = []
html = INDEX.read_text(encoding="utf-8")

refs = re.findall(r'(?:src|href)\s*=\s*"([^"]+)"', html)
local_refs = [r for r in refs if not re.match(r"^(https?:|mailto:|#|data:|//)", r)]

for ref in local_refs:
    target = (ROOT / ref.split("?")[0].split("#")[0].lstrip("./")).resolve()
    if not target.exists():
        errors.append(f"missing referenced file: {ref}")

illustrations = sorted((ROOT / "illustration").glob("image*.png"))
if len(illustrations) != EXPECTED_ILLUSTRATIONS:
    errors.append(
        f"expected {EXPECTED_ILLUSTRATIONS} illustrations, found {len(illustrations)}"
    )
for image in illustrations:
    if image.stat().st_size == 0:
        errors.append(f"empty image: {image.name}")

if errors:
    print("Site validation failed:")
    for error in errors:
        print(f"  - {error}")
    sys.exit(1)

print(
    f"Site validation passed: {len(local_refs)} local references, "
    f"{len(illustrations)} illustrations."
)
