"""Refresh the merged pull request counts in the README and its cards."""
import collections
import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

USER = "AnishCoder2006"
CNCF = {"kubescape": "kubescape", "open-telemetry": "opentelemetry", "opencost": "opencost", "jaegertracing": "jaeger"}
OTHER = {"SdSarthak": "aegisai", "unikraft": "unikraft", "keploy": "keploy", "edulinq": "autograder-server", "GitMetricsLab": "github-tracker"}
ROOT = Path(__file__).resolve().parents[2]


def merged_by_owner():
    """Count public merged PRs in other people's repositories, by owner."""
    query = f"is:pr is:merged is:public author:{USER} -user:{USER}"
    seen, page = [], 1
    while True:
        url = "https://api.github.com/search/issues?" + urllib.parse.urlencode({"q": query, "per_page": 100, "page": page})
        request = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        if os.environ.get("GITHUB_TOKEN"):
            request.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.load(response)
        if data["incomplete_results"]:
            raise SystemExit("GitHub returned partial results; keeping the current counts")
        seen += data["items"]
        if not data["items"] or len(seen) >= data["total_count"]:
            break
        page += 1
    return collections.Counter(item["repository_url"].split("/")[-2] for item in seen)


def edit(path, *changes):
    text = path.read_text(encoding="utf8")
    for pattern, value in changes:
        text, hits = re.subn(pattern, lambda m: m[1] + str(value) + m[2], text)
        if not hits:
            raise SystemExit(f"{path.name}: nothing matches {pattern}")
    path.write_text(text, encoding="utf8", newline="\n")


counts = merged_by_owner()
missing = [owner for owner in {**CNCF, **OTHER} if not counts[owner]]
if missing:
    raise SystemExit(f"No merged PRs found for {missing}; keeping the current counts")

readme = [
    (r"(\*\*)\d+( merged pull requests in )", sum(counts.values())),
    (r"(merged pull requests in )\d+( projects)", len(counts)),
    (r"(projects, )\d+( of them in CNCF)", sum(counts[owner] for owner in CNCF)),
]
for owner, name in CNCF.items():
    for theme in ("dark", "light"):
        edit(ROOT / f"assets/oss/{name}-{theme}.svg",
             (r'(aria-label="[^":]+: )\d+( merged)', counts[owner]),
             (r'(text-anchor="end" fill="#\w+">)\d+(</text>)', counts[owner]))
    readme.append((rf'(assets/oss/{name}-light\.svg"[^>]*alt="[^":]+: )\d+( merged)', counts[owner]))
for owner, name in OTHER.items():
    edit(ROOT / f"assets/oss/{name}.svg",
         (r'(aria-label="[^"]+ )\d+(")', counts[owner]),
         (r'(fill="#8B949E">)\d+(</text>)', counts[owner]))
    readme.append((rf'(assets/oss/{name}\.svg"[^>]*alt="[^":]+: )\d+( merged)', counts[owner]))
edit(ROOT / "README.md", *readme)

print(dict(counts))
for owner in counts.keys() - CNCF.keys() - OTHER.keys():
    print(f"::notice::{owner} has merged PRs but no card yet")
