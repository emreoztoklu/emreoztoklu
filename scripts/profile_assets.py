#!/usr/bin/env python3
"""Build profile SVGs from GitHub REST and the public contribution calendar."""

import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OWNER = "emreoztoklu"
SVG_NS = "http://www.w3.org/2000/svg"
WINDOWS = (30, 90, 365)
SIZES = {
    "assets/banner.svg": (960, 300),
    "assets/footer.svg": (960, 72),
    "assets/technologies.svg": (520, 34),
    "profile/stats.svg": (960, 188),
    "profile/top-langs.svg": (960, 252),
    **{f"profile/activity-{days}d.svg": (960, 224) for days in WINDOWS},
}
COLORS = ("#6de2f5", "#70a8ff", "#b9a5ff", "#69e4b4", "#ffcb7e", "#f69fb7")


def fetch(url, *, api=False):
    headers = {"User-Agent": "emreoztoklu-profile-assets"}
    if api:
        headers["Accept"] = "application/vnd.github+json"
        headers["X-GitHub-Api-Version"] = "2022-11-28"
        if token := os.environ.get("GH_TOKEN"):
            headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request(url, headers=headers), timeout=20) as response:
        return response.read().decode("utf-8")


def api(path):
    return json.loads(fetch(f"https://api.github.com/{path}", api=True))


def public_repos():
    repos = []
    page = 1
    while True:
        batch = api(f"users/{OWNER}/repos?type=owner&per_page=100&page={page}")
        if any(repo["private"] for repo in batch):
            raise ValueError("Unexpected private repository in public response")
        repos.extend(batch)
        if len(batch) < 100:
            return repos
        page += 1


class Calendar(HTMLParser):
    """Pair each dated GitHub calendar cell with its exact count tooltip."""

    def __init__(self):
        super().__init__()
        self.dates = {}
        self.tooltips = {}
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "data-date" in attrs and "ContributionCalendar-day" in attrs.get("class", "").split():
            self.dates[attrs["id"]] = date.fromisoformat(attrs["data-date"])
        elif tag == "tool-tip" and attrs.get("for"):
            self.current = attrs["for"]
            self.tooltips[self.current] = ""

    def handle_data(self, data):
        if self.current:
            self.tooltips[self.current] += data

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.current = None

    def counts(self, start, end):
        counts = {}
        for key, day in self.dates.items():
            if not start <= day <= end:
                continue
            label = self.tooltips.get(key, "").strip()
            match = re.match(r"(No|[0-9][0-9,]*) contributions? on ", label)
            if match is None or day in counts:
                raise ValueError(f"Invalid calendar tooltip for {day}: {label!r}")
            counts[day] = 0 if match[1] == "No" else int(match[1].replace(",", ""))
        return counts


def contribution_days(end):
    start = end - timedelta(days=364)
    counts = {}
    for year in range(start.year, end.year + 1):
        calendar = Calendar()
        calendar.feed(fetch(
            f"https://github.com/users/{OWNER}/contributions?from={year}-01-01&to={year}-12-31"
        ))
        calendar.close()
        year_start = max(start, date(year, 1, 1))
        year_end = min(end, date(year, 12, 31))
        counts.update(calendar.counts(year_start, year_end))
    days = [start + timedelta(days=offset) for offset in range(365)]
    missing = set(days) - counts.keys()
    if missing:
        raise ValueError(f"GitHub calendar missing {len(missing)} days; first missing: {min(missing)}")
    return [(day, counts[day]) for day in days]


def label(x, y, value, *, size=16, fill="#c2d7e9", align="start"):
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
        f'text-anchor="{align}">{escape(str(value))}</text>'
    )


def card(height, title, description, body):
    return f"""<svg xmlns="{SVG_NS}" width="960" height="{height}" viewBox="0 0 960 {height}" role="img" aria-labelledby="title desc">
  <title id="title">{escape(title)}</title>
  <desc id="desc">{escape(description)}</desc>
  <rect x="1" y="1" width="958" height="{height - 2}" rx="15" fill="#0b1a2c" stroke="#35536d"/>
  <g font-family="system-ui, sans-serif">
    {label(28, 37, title, size=24, fill="#eaf6ff")}
    {body}
  </g>
</svg>
"""


def stats_card(repos, owned, contributions):
    metrics = [
        ("Public repositories", len(repos)),
        ("Non-fork repositories", len(owned)),
        ("Stars on non-forks", sum(repo["stargazers_count"] for repo in owned)),
        ("Contributions · 365 days", sum(count for _, count in contributions)),
    ]
    body = []
    for index, (name, count) in enumerate(metrics):
        x = 28 + index * 232
        body.append(label(x, 106, f"{count:,}", size=36, fill="#6de2f5"))
        body.append(label(x, 135, name))
    body.append(label(28, 163, "Source: GitHub public repositories and profile contribution calendar", size=14))
    return card(188, "GitHub overview", ", ".join(f"{name}: {count}" for name, count in metrics), "\n    ".join(body))


def languages_card(owned):
    totals = Counter()
    for repo in owned:
        if repo["name"] != OWNER:
            totals.update(api(f"repos/{repo['full_name']}/languages"))
    total = totals.total()
    ranked = sorted(totals.items(), key=lambda item: (-item[1], item[0]))[:5]
    remaining = total - sum(count for _, count in ranked)
    if remaining:
        ranked.append(("Other languages", remaining))
    body = [label(28, 63, "Share of bytes in public non-fork repositories, excluding this profile repository", size=14)]
    description = []
    if not total:
        body.append(label(28, 119, "No language bytes reported by GitHub."))
    for index, (name, count) in enumerate(ranked):
        y = 92 + index * 24
        share = count / total
        body.extend([
            label(28, y + 10, name),
            f'<rect x="225" y="{y}" width="590" height="9" rx="4" fill="#20364e"/>',
            f'<rect x="225" y="{y}" width="{590 * share:.2f}" height="9" rx="4" fill="{COLORS[index]}"/>',
            label(930, y + 10, f"{share:.1%}", align="end"),
        ])
        description.append(f"{name}: {share:.1%}")
    return card(252, "Top languages", ", ".join(description) or "No language bytes reported", "\n    ".join(body))


def activity_card(days):
    start, end = days[0][0], days[-1][0]
    counts = [count for _, count in days]
    peak = max(1, max(counts))

    def points(values):
        return " ".join(
            f"{46 + index * 865 / (len(counts) - 1):.2f},{168 - value * 79 / peak:.2f}"
            for index, value in enumerate(values)
        )

    averages = [
        sum(counts[max(0, index - 6):index + 1]) / min(index + 1, 7)
        for index in range(len(counts))
    ]
    period = f"{start.isoformat()} to {end.isoformat()}"
    body = [
        label(28, 63, f"{period} · {sum(counts):,} contributions · peak {max(counts):,}/day", size=14),
        '<path d="M46 89H911M46 128.5H911M46 168H911" stroke="#35536d" stroke-dasharray="3 5"/>',
        f'<polyline points="{points(counts)}" fill="none" stroke="#72a9ff" stroke-width="1.5"/>',
        f'<polyline points="{points(averages)}" fill="none" stroke="#75eac8" stroke-width="2"/>',
        '<path d="M46 197h20" stroke="#72a9ff" stroke-width="2"/>',
        label(74, 202, "Daily contributions", size=14),
        '<path d="M250 197h20" stroke="#75eac8" stroke-width="2"/>',
        label(278, 202, "7-day trailing average", size=14),
    ]
    return card(224, f"Contribution activity · {len(days)} days",
                f"{period}; {sum(counts)} contributions, peak {max(counts)} in one day.",
                "\n    ".join(body))


def validate(path, size):
    width, height = size
    root = ET.parse(path).getroot()
    if root.tag != f"{{{SVG_NS}}}svg":
        raise ValueError(f"{path}: missing SVG root and namespace")
    if (root.get("width"), root.get("height"), root.get("viewBox")) != (
        str(width), str(height), f"0 0 {width} {height}"
    ):
        raise ValueError(f"{path}: wrong SVG dimensions")
    if not root.findtext(f"{{{SVG_NS}}}title"):
        raise ValueError(f"{path}: missing accessible title")
    for element in root.iter():
        if element.tag.rsplit("}", 1)[-1] in {"script", "foreignObject", "image"}:
            raise ValueError(f"{path}: unsupported SVG element {element.tag}")
        for attribute, value in element.attrib.items():
            name = attribute.rsplit("}", 1)[-1].lower()
            if name.startswith("on") or (name == "href" and not value.startswith("#")):
                raise ValueError(f"{path}: executable or external reference")


def generate():
    repos = public_repos()
    owned = [repo for repo in repos if not repo["fork"]]
    contributions = contribution_days(datetime.now(timezone.utc).date())
    cards = {
        "profile/stats.svg": stats_card(repos, owned, contributions),
        "profile/top-langs.svg": languages_card(owned),
        **{f"profile/activity-{days}d.svg": activity_card(contributions[-days:]) for days in WINDOWS},
    }
    with TemporaryDirectory(dir=ROOT / "profile") as temporary:
        for name, svg in cards.items():
            candidate = Path(temporary) / Path(name).name
            candidate.write_text(svg, encoding="utf-8")
            validate(candidate, SIZES[name])
        for name in cards:
            (Path(temporary) / Path(name).name).replace(ROOT / name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate checked-in assets without network access")
    args = parser.parse_args()
    if not args.check:
        generate()
    for name, size in SIZES.items():
        validate(ROOT / name, size)
        print(f"Validated {name}")


if __name__ == "__main__":
    main()
