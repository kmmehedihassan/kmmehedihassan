"""Refresh the dynamic parts of the GitHub profile.

* assets/stats.svg      - a self-hosted stats card (no third-party service that can go down)
* README.md             - the "latest work" list between <!-- LATEST:START --> and <!-- LATEST:END -->

Runs inside GitHub Actions with the built-in GITHUB_TOKEN. Standard library only.

Usage:
    GITHUB_TOKEN=... python scripts/update_profile.py --user kmmehedihassan
"""
from __future__ import annotations

import argparse
import json
import logging
import os
import sys
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("update_profile")

API = "https://api.github.com"
ROOT = Path(__file__).resolve().parent.parent
LATEST_START = "<!-- LATEST:START -->"
LATEST_END = "<!-- LATEST:END -->"

# Repos never shown in "latest work" (profile repo, coursework, templates)
EXCLUDE = {
    "kmmehedihassan", "kmmehedihassan.github.io", "swift-cart", "mission-restart-a3",
    "mission-restart-assignment-2", "Assignment-01", "B10A1-Challenge", "B9A1_New_Year_New_Mission",
}
LANG_COLORS = {
    "Python": "#3572A5", "JavaScript": "#f1e05a", "TypeScript": "#3178c6", "Java": "#b07219",
    "HTML": "#e34c26", "CSS": "#663399", "C++": "#f34b7d", "C": "#555555", "Jupyter Notebook": "#DA5B0B",
    "Shell": "#89e051", "PLpgSQL": "#336790", "TeX": "#3D6117", "R": "#198CE7",
}
IGNORED_LANGS = {"HTML", "CSS", "Jupyter Notebook", "Shell", "Dockerfile", "Makefile", "Batchfile", "PowerShell"}


# --------------------------------------------------------------------- HTTP
def _request(url: str, token: str, body: dict | None = None) -> dict | list:
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method="POST" if body is not None else "GET")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "profile-updater")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    log.info("%s %s", req.get_method(), url)
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode())
    return payload


def fetch_repos(user: str, token: str) -> list[dict]:
    repos, page = [], 1
    while True:
        batch = _request(f"{API}/users/{user}/repos?per_page=100&type=owner&sort=pushed&page={page}", token)
        log.info("repos page %d: %d items", page, len(batch))
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    log.info("fetched %d repos in total", len(repos))
    return repos


def fetch_languages(user: str, repos: list[dict], token: str) -> Counter:
    totals: Counter = Counter()
    for r in repos:
        if r.get("fork") or r.get("archived"):
            continue
        langs = _request(f"{API}/repos/{user}/{r['name']}/languages", token)
        totals.update(langs)
    log.info("language bytes: %s", dict(totals.most_common(8)))
    return totals


def fetch_contributions(user: str, token: str) -> int:
    query = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions}}}}"
    try:
        res = _request(f"{API}/graphql", token, {"query": query, "variables": {"u": user}})
        total = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
        log.info("contributions in the last year: %d", total)
        return int(total)
    except Exception as exc:  # GraphQL needs a token; keep the run alive without it
        log.warning("could not fetch contributions (%s); using 0", exc)
        return 0


# --------------------------------------------------------------- pure logic
def summarise(repos: list[dict], languages: Counter, contributions: int, followers: int) -> dict:
    own = [r for r in repos if not r.get("fork")]
    stats = {
        "repos": len(own),
        "stars": sum(r.get("stargazers_count", 0) for r in own),
        "followers": followers,
        "contributions": contributions,
        "languages": top_languages(languages),
    }
    log.info("summary: %s", {k: v for k, v in stats.items() if k != "languages"})
    return stats


def top_languages(languages: Counter, n: int = 6) -> list[tuple[str, float]]:
    filtered = Counter({k: v for k, v in languages.items() if k not in IGNORED_LANGS})
    total = sum(filtered.values())
    if total == 0:
        return []
    return [(name, round(100 * size / total, 1)) for name, size in filtered.most_common(n)]


def pick_latest(repos: list[dict], n: int = 5) -> list[dict]:
    picked = [r for r in repos
              if not r.get("fork") and not r.get("archived") and not r.get("private")
              and r["name"] not in EXCLUDE]
    picked.sort(key=lambda r: r["pushed_at"], reverse=True)
    log.info("latest candidates: %d, keeping %d", len(picked), min(n, len(picked)))
    return picked[:n]


def humanize_age(pushed_at: str, now: datetime) -> str:
    then = datetime.strptime(pushed_at, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    days = (now - then).days
    if days <= 0:
        return "today"
    if days == 1:
        return "yesterday"
    if days < 30:
        return f"{days} days ago"
    months = days // 30
    return f"{months} month{'s' if months > 1 else ''} ago"


ROW_COLORS = ["#a78bfa", "#38bdf8", "#2dd4bf", "#f472b6", "#fbbf24", "#4ade80"]
SANS = "'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"


def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def build_row_svg(repo: dict, idx: int, now: datetime) -> str:
    """One animated, clickable row (the README wraps it in a link to the repo)."""
    W, H = 1050, 70
    col = ROW_COLORS[idx % len(ROW_COLORS)]
    desc = (repo.get("description") or "No description yet").strip()
    if len(desc) > 78:
        desc = desc[:77].rstrip() + "…"
    lang = repo.get("language") or "—"
    lcol = LANG_COLORS.get(lang, "#64748b")
    age = humanize_age(repo["pushed_at"], now)
    stars = repo.get("stargazers_count", 0)
    fresh = "#4ade80" if age in ("today", "yesterday") or age.endswith("days ago") and int(age.split()[0]) <= 7 else "#64748b"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{_esc(repo['name'])}: {_esc(desc)}, updated {age}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f1424"/><stop offset="1" stop-color="#171338"/></linearGradient>
    <linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.06"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <clipPath id="c"><rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14"/></clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="url(#bg)" stroke="#262f4d"/>
  <rect x="0.5" y="12" width="4" height="{H-24}" rx="2" fill="{col}"><animate attributeName="opacity" values="1;0.4;1" dur="2.4s" begin="{0.3*idx:.1f}s" repeatCount="indefinite"/></rect>
  <g clip-path="url(#c)"><rect x="-400" y="0" width="400" height="{H}" fill="url(#sh)"><animateTransform attributeName="transform" type="translate" values="0 0;{W+400} 0;{W+400} 0" keyTimes="0;0.6;1" dur="6s" begin="{0.8*idx:.1f}s" repeatCount="indefinite"/></rect></g>
  <text x="26" y="44" font-family="{MONO}" font-size="22" font-weight="700" fill="{col}" fill-opacity="0.85">{idx+1:02d}</text>
  <text x="76" y="30" font-family="{SANS}" font-size="16" font-weight="700" fill="#f1f5f9">{_esc(repo['name'])} <tspan font-size="13" fill="{col}">↗</tspan></text>
  <text x="76" y="51" font-family="{SANS}" font-size="12.5" fill="#94a3b8">{_esc(desc)}</text>
  <circle cx="742" cy="{H/2}" r="5" fill="{lcol}"/>
  <text x="753" y="{H/2+4}" font-family="{MONO}" font-size="12" fill="#cbd5e1">{_esc(lang)}</text>
  <text x="862" y="{H/2+4}" font-family="{MONO}" font-size="12" fill="#fbbf24">★ {stars}</text>
  <circle cx="922" cy="{H/2}" r="4" fill="{fresh}"/>
  <circle cx="922" cy="{H/2}" r="4" fill="none" stroke="{fresh}" stroke-width="1.5"><animate attributeName="r" values="4;11" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.9;0" dur="1.8s" repeatCount="indefinite"/></circle>
  <text x="934" y="{H/2+4}" font-family="{MONO}" font-size="12" fill="#cbd5e1">{_esc(age)}</text>
</svg>
'''


def render_latest(repos: list[dict], now: datetime) -> str:
    """README markup for the latest-work section: one linked row image per repo."""
    lines = []
    for i, r in enumerate(repos):
        lines.append(f'<a href="{r["html_url"]}"><img src="./assets/latest/row-{i}.svg" width="100%" alt="{_esc(r["name"])}" /></a>')
    stamp = now.strftime("%d %b %Y")
    return "\n".join(lines) + f"\n\n<sub>Refreshed automatically on {stamp}.</sub>"


def write_latest_rows(repos: list[dict], now: datetime, out_dir: Path) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("row-*.svg"):
        old.unlink()
    for i, r in enumerate(repos):
        (out_dir / f"row-{i}.svg").write_text(build_row_svg(r, i, now), encoding="utf-8")
        log.info("wrote latest row %d: %s", i, r["name"])
    return len(repos)


def replace_section(text: str, new_body: str, start: str = LATEST_START, end: str = LATEST_END) -> str:
    i, j = text.find(start), text.find(end)
    if i == -1 or j == -1 or j < i:
        raise ValueError(f"markers {start} / {end} not found in README")
    return text[: i + len(start)] + "\n" + new_body + "\n" + text[j:]


def _fmt(n: int | None) -> str:
    if n is None:
        return "—"
    return f"{n/1000:.1f}k" if n >= 1000 else str(n)


def build_stats_svg(stats: dict) -> str:
    W, H = 1050, 220
    sans = "'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"
    mono = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
    tiles = [
        ("contributions · last year", _fmt(stats["contributions"]), "#a78bfa"),
        ("public repos", _fmt(stats["repos"]), "#38bdf8"),
        ("stars earned", _fmt(stats["stars"]), "#fbbf24"),
        ("followers", _fmt(stats["followers"]), "#2dd4bf"),
    ]
    tw, gap, x0 = 234, 18, 28
    parts = []
    for k, (label, value, col) in enumerate(tiles):
        x = x0 + k * (tw + gap)
        parts.append(
            f'<g>'
            f'<rect x="{x}" y="28" width="{tw}" height="84" rx="12" fill="#151b30" stroke="#262f4d"/>'
            f'<text x="{x+18}" y="72" font-family="{sans}" font-size="30" font-weight="700" fill="{col}">{value}</text>'
            f'<text x="{x+18}" y="96" font-family="{mono}" font-size="11.5" fill="#94a3b8">{label}</text>'
            f'<circle cx="{x+tw-20}" cy="46" r="3.5" fill="{col}"><animate attributeName="opacity" values="1;0.2;1" dur="2s" begin="{0.4*k:.1f}s" repeatCount="indefinite"/></circle></g>')

    # language bar
    bar_x, bar_y, bar_w = 28, 142, W - 56
    cursor, segs, legend = bar_x, [], []
    langs = stats["languages"] or [("Refreshing on first run", 100.0)]
    for idx, (name, pct) in enumerate(langs):
        w = bar_w * pct / sum(p for _, p in langs)
        col = LANG_COLORS.get(name, "#64748b")
        segs.append(f'<rect x="{cursor:.1f}" y="{bar_y}" width="{max(w, 2):.1f}" height="10" fill="{col}"/>')
        cursor += w
        lx = bar_x + idx * 168
        legend.append(f'<circle cx="{lx+5}" cy="{bar_y+32}" r="5" fill="{col}"/>'
                      f'<text x="{lx+16}" y="{bar_y+36}" font-family="{mono}" font-size="12" fill="#cbd5e1">'
                      f'{name}' + (f' <tspan fill="#64748b">{pct}%</tspan>' if stats["languages"] else '') + '</text>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="GitHub stats for kmmehedihassan">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b0f1a"/><stop offset="0.65" stop-color="#111733"/><stop offset="1" stop-color="#1b1240"/>
    </linearGradient>
    <clipPath id="bar"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="10" rx="5"/></clipPath>
    <linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.08"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  </defs>
  <rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>
  {''.join(parts)}
  <g clip-path="url(#bar)">{''.join(segs)}<rect x="{bar_x-200}" y="{bar_y}" width="200" height="10" fill="#fff" fill-opacity="0.35"><animateTransform attributeName="transform" type="translate" values="0 0;{bar_w+200} 0" dur="3.5s" repeatCount="indefinite"/></rect></g>
  <g clip-path="url(#card)"><rect x="-500" y="0" width="500" height="{H}" fill="url(#sh)"><animateTransform attributeName="transform" type="translate" values="0 0;{W+500} 0;{W+500} 0" keyTimes="0;0.6;1" dur="7s" repeatCount="indefinite"/></rect></g>
  {''.join(legend)}
</svg>
'''


# ---------------------------------------------------------------------- main
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default=os.environ.get("GITHUB_REPOSITORY_OWNER", "kmmehedihassan"))
    ap.add_argument("--root", default=str(ROOT))
    args = ap.parse_args(argv)
    token = os.environ.get("GITHUB_TOKEN", "")
    root = Path(args.root)
    log.info("start: user=%s root=%s token=%s", args.user, root, "yes" if token else "no")

    user = _request(f"{API}/users/{args.user}", token)
    repos = fetch_repos(args.user, token)
    stats = summarise(repos, fetch_languages(args.user, repos, token),
                      fetch_contributions(args.user, token), user.get("followers", 0))

    svg_path = root / "assets" / "stats.svg"
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(build_stats_svg(stats), encoding="utf-8")
    log.info("wrote %s", svg_path)

    readme = root / "README.md"
    now = datetime.now(timezone.utc)
    latest = pick_latest(repos)
    write_latest_rows(latest, now, root / "assets" / "latest")
    new_text = replace_section(readme.read_text(encoding="utf-8"), render_latest(latest, now))
    readme.write_text(new_text, encoding="utf-8")
    log.info("updated latest-work section in %s", readme)
    log.info("done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
