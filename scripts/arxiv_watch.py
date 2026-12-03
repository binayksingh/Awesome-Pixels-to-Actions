"""Weekly arXiv watch for the Awesome Pixels-to-Actions list.

Searches arXiv for new papers matching the P2A search phrases (the same phrases as the
review's literature search), removes papers already in references.bib, and writes a
Markdown report. The GitHub Action opens an issue with the report; a maintainer then
adds the relevant papers by hand.

Configuration is edited directly in the WatchConfig dataclass below (no command-line arguments).
"""
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone


@dataclass
class WatchConfig:
    days_back: int = 8
    max_results_per_query: int = 100
    categories: tuple = ("cs.CV", "cs.RO", "cs.AI", "cs.CL", "cs.LG")
    bib_path: str = "references.bib"
    report_path: str = "arxiv_watch_report.md"
    queries: dict = field(default_factory=lambda: {
        "L1 Visual perception": ["open-vocabulary detection", "segment anything", "promptable segmentation", "detection transformer", "multi-camera 3D object detection"],
        "L2 Temporal perception": ["multi-object tracking", "video object segmentation", "point tracking", "tracking any point"],
        "L3 Spatial and 4D": ["4D reconstruction", "feed-forward 3D reconstruction", "dynamic gaussian splatting", "monocular depth estimation", "3D occupancy prediction"],
        "L4 Spatiotemporal reasoning": ["video large language model", "video LLM", "spatial reasoning", "spatial intelligence", "video temporal grounding"],
        "L5 World models": ["world model", "video prediction", "occupancy forecasting", "motion forecasting"],
        "L6 Embodied action": ["vision-language-action", "VLA model", "generalist robot policy", "diffusion policy", "end-to-end autonomous driving", "vision-and-language navigation"],
        "Streaming": ["streaming video understanding", "streaming 3D reconstruction"],
    })


ATOM = "{http://www.w3.org/2005/Atom}"


def known_arxiv_ids(bib_path):
    text = open(bib_path, encoding="utf-8").read()
    return set(re.findall(r"(\d{4}\.\d{4,5})", text))


def search(phrase, cfg):
    cats = " OR ".join(f"cat:{c}" for c in cfg.categories)
    q = f'(ti:"{phrase}" OR abs:"{phrase}") AND ({cats})'
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode({
        "search_query": q, "sortBy": "submittedDate", "sortOrder": "descending",
        "max_results": cfg.max_results_per_query})
    with urllib.request.urlopen(url, timeout=60) as r:
        root = ET.fromstring(r.read())
    out = []
    for e in root.findall(ATOM + "entry"):
        aid = e.find(ATOM + "id").text.rsplit("/", 1)[-1]
        out.append({
            "id": re.sub(r"v\d+$", "", aid),
            "title": " ".join(e.find(ATOM + "title").text.split()),
            "published": datetime.fromisoformat(e.find(ATOM + "published").text.replace("Z", "+00:00")),
            "authors": [a.find(ATOM + "name").text for a in e.findall(ATOM + "author")],
        })
    return out


def main(cfg=WatchConfig()):
    since = datetime.now(timezone.utc) - timedelta(days=cfg.days_back)
    known = known_arxiv_ids(cfg.bib_path)
    seen, groups = set(), {}
    for level, phrases in cfg.queries.items():
        for p in phrases:
            for paper in search(p, cfg):
                if paper["published"] < since or paper["id"] in known or paper["id"] in seen:
                    continue
                seen.add(paper["id"])
                groups.setdefault(level, []).append(paper)
            time.sleep(3)  # arXiv API etiquette: one request every 3 seconds
    lines = [f"# New candidate papers since {since.date()}", "",
             f"{len(seen)} new arXiv papers matched the P2A search phrases and are not yet in `references.bib`.",
             "Check each one and add the relevant papers to the README under the matching level.", ""]
    for level in cfg.queries:
        if level not in groups:
            continue
        lines += [f"## {level}", ""]
        for p in sorted(groups[level], key=lambda x: x["published"], reverse=True):
            auth = ", ".join(p["authors"][:3]) + (" et al." if len(p["authors"]) > 3 else "")
            lines.append(f"- [ ] **{p['title']}** — {auth} ({p['published'].date()}) [arXiv:{p['id']}](https://arxiv.org/abs/{p['id']})")
        lines.append("")
    open(cfg.report_path, "w", encoding="utf-8").write("\n".join(lines))
    print(f"{len(seen)} candidates written to {cfg.report_path}")


if __name__ == "__main__":
    main()
