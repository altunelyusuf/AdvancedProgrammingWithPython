#!/bin/bash
# evidence_check 1.4.0 (Lineage14, 2026-12-01): adds case pageabox (page A-boxes of the newest pages of chapters 21 to 24). 1.0.0 to 1.3.0 stay as committed.
cd "$(dirname "$0")" || exit 1
case "$1" in
 pageabox)
  python3 -I - <<'P'
import glob, re, sys
sv = lambda f: tuple(map(int, re.findall(r"_v(\d+)_(\d+)_(\d+)\.", f)[-1]))
for n in range(21, 25):
    page = sorted(glob.glob(f"../../03-materials/ch{n}/page/sen0414_ch{n}_page_v*.html"), key=sv)[-1]; ver = "_".join(map(str, sv(page)))
    import os
    if not os.path.exists(f"../../03-materials/ch{n}/page/sen0414_ch{n}_page_abox_v{ver}.ttl"): sys.exit(1)
    if "Conforms: True" not in open(f"pageabox_2124/shacl_ch{n}.log").read(): sys.exit(1)
P
  ;;
 *) exit 2 ;;
esac
