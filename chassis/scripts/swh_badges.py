#!/usr/bin/env python3
import argparse, re

ap = argparse.ArgumentParser()
ap.add_argument("--origin", required=True)
ap.add_argument("--dir", required=True)   # swh:1:dir:...
ap.add_argument("--rev", required=True)   # commit sha of SourceCode tip
ap.add_argument("--readme", default="README.md")
a = ap.parse_args()

origin = a.origin.rstrip("/")
origin_badge = (
    f"[![SWH](https://archive.softwareheritage.org/badge/origin/{origin}/)]"
    f"(https://archive.softwareheritage.org/browse/origin/?origin_url={origin})"
)
swhid_badge = (
    f"[![SWH](https://archive.softwareheritage.org/badge/{a.dir}/)]"
    f"(https://archive.softwareheritage.org/{a.dir};origin={origin};anchor=swh:1:rev:{a.rev})"
)
block = f"<!-- swh-badges:start -->\n{origin_badge}\n\n{swhid_badge}\n<!-- swh-badges:end -->"

text = open(a.readme, encoding="utf-8").read()
pat = re.compile(r"<!-- swh-badges:start -->.*?<!-- swh-badges:end -->", re.S)
text = pat.sub(lambda m: block, text) if pat.search(text) else text.rstrip("\n") + "\n\n" + block + "\n"
open(a.readme, "w", encoding="utf-8").write(text)
