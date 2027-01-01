#!/usr/bin/env python3
"""Builds source.json, the combined "shotnine" AltStore / SideStore source, from each app's own
source (listed in SOURCES; plain file names are read from this repo). Apps, news and featured apps are merged; news is newest first."""
import json, os, urllib.request

SOURCES = [
    "shotnine/energiCAN:altstore/source.json",
    "shotnine/vertvid:altstore/source.json",
    "shotnine/pocketfin:altstore/source.json",
    "shotnine/ScrollStitch:altstore/source.json",
    "shotnine/unmix:altstore/source.json",
    "shotnine/quietkeys:altstore/source.json",
    "shotnine/encore:altstore/source.json",
    "shotnine/3ddatum:altstore/source.json",
    "shotnine/tandem:altstore/source.json",
    "shotnine/ipadrop:altstore/source.json",
    "shotnine/teltail:altstore/source.json",
    "apps/kpsched.json",
]

def fetch(spec):
    if ":" not in spec:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), spec)) as f:
            return json.load(f)
    repo, path = spec.split(":", 1)
    # The contents API is never stale, unlike raw.githubusercontent.com (cached for minutes).
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}/contents/{path}?ref=main",
                                 headers={"Accept": "application/vnd.github.raw+json",
                                          "User-Agent": "shotnine-altstore-merge"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

out = {
    "name": "shotnine",
    "identifier": "io.github.shotnine.source",
    "subtitle": "Free iPhone apps",
    "description": "All of shotnine's sideloadable apps in one source. Most are open source on GitHub.",
    "iconURL": "https://github.com/shotnine.png",
    "website": "https://github.com/shotnine",
    "tintColor": "#30D158",
    "featuredApps": [],
    "apps": [],
    "news": [],
}
for spec in SOURCES:
    s = fetch(spec)
    for app in s.get("apps", []):
        out["apps"].append(app)
        out["featuredApps"].append(app["bundleIdentifier"])
    out["news"] += s.get("news", [])
out["news"].sort(key=lambda n: n.get("date", ""), reverse=True)

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "source.json"), "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
    f.write("\n")
print("source.json:", ", ".join(f"{a['name']} {a['versions'][0]['version']}" for a in out["apps"]))
