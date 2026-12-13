"""Generate animated SVGs for the GitHub profile: header.svg and terminal.svg."""
import math
import random
import sys
from pathlib import Path

out_dir = Path(sys.argv[1])
out_dir.mkdir(parents=True, exist_ok=True)
random.seed(7)
print(f"[gen] writing to {out_dir}")

# ---------------------------------------------------------------- header.svg
W, H = 1200, 340
communities = [
    {"cx": 820, "cy": 115, "color": "#a78bfa", "n": 16},  # purple
    {"cx": 1060, "cy": 150, "color": "#38bdf8", "n": 15},  # blue
    {"cx": 950, "cy": 262, "color": "#2dd4bf", "n": 15},  # teal
]
nodes = []
for ci, c in enumerate(communities):
    for i in range(c["n"]):
        ang = random.uniform(0, 2 * math.pi)
        rad = random.uniform(8, 92)
        nodes.append({"x": c["cx"] + rad * math.cos(ang), "y": c["cy"] + rad * 0.75 * math.sin(ang),
                      "c": ci, "r": random.uniform(3.2, 6.5)})
print(f"[gen] header nodes: {len(nodes)}")

edges = []
for i, a in enumerate(nodes):
    for j, b in enumerate(nodes):
        if j <= i:
            continue
        d = math.hypot(a["x"] - b["x"], a["y"] - b["y"])
        if a["c"] == b["c"] and d < 58 and random.random() < 0.5:
            edges.append((i, j, False))
        elif a["c"] != b["c"] and d < 140 and random.random() < 0.035:
            edges.append((i, j, True))
print(f"[gen] header edges: {len(edges)} (bridges: {sum(e[2] for e in edges)})")

edge_svg = []
for k, (i, j, bridge) in enumerate(edges):
    a, b = nodes[i], nodes[j]
    col = "#94a3b8" if bridge else communities[a["c"]]["color"]
    op = 0.35 if bridge else 0.28
    dash = ' stroke-dasharray="3 4"' if bridge else ""
    edge_svg.append(f'<line x1="{a["x"]:.1f}" y1="{a["y"]:.1f}" x2="{b["x"]:.1f}" y2="{b["y"]:.1f}" '
                    f'stroke="{col}" stroke-opacity="{op}" stroke-width="1.2"{dash}/>')
    # every 4th edge carries a travelling pulse
    if k % 4 == 0:
        dur = random.uniform(2.2, 4.5)
        delay = random.uniform(0, 3)
        edge_svg.append(
            f'<circle r="1.8" fill="{col}"><animateMotion dur="{dur:.2f}s" begin="{delay:.2f}s" '
            f'repeatCount="indefinite" path="M{a["x"]:.1f},{a["y"]:.1f} L{b["x"]:.1f},{b["y"]:.1f}"/>'
            f'<animate attributeName="opacity" values="0;1;0" dur="{dur:.2f}s" begin="{delay:.2f}s" repeatCount="indefinite"/></circle>')

node_svg = []
for n in nodes:
    col = communities[n["c"]]["color"]
    dur = random.uniform(2.5, 5)
    delay = random.uniform(0, 3)
    node_svg.append(
        f'<circle cx="{n["x"]:.1f}" cy="{n["y"]:.1f}" r="{n["r"]*2.2:.1f}" fill="{col}" opacity="0.12">'
        f'<animate attributeName="r" values="{n["r"]*1.4:.1f};{n["r"]*2.6:.1f};{n["r"]*1.4:.1f}" dur="{dur:.2f}s" begin="{delay:.2f}s" repeatCount="indefinite"/></circle>'
        f'<circle cx="{n["x"]:.1f}" cy="{n["y"]:.1f}" r="{n["r"]:.1f}" fill="{col}"/>')

mono = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
sans = "'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"

header = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="K. M. Mehedi Hassan, AI Engineer and ML Researcher">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b0f1a"/><stop offset="0.6" stop-color="#111733"/><stop offset="1" stop-color="#1b1240"/>
    </linearGradient>
    <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c4b5fd"/>
    </linearGradient>
    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M28 0H0V28" fill="none" stroke="#ffffff" stroke-opacity="0.035"/>
    </pattern>
    <style>
      .fade {{ opacity: 0; animation: in 0.9s ease-out forwards; }}
      .d1 {{ animation-delay: .1s }} .d2 {{ animation-delay: .45s }} .d3 {{ animation-delay: .8s }} .d4 {{ animation-delay: 1.15s }}
      @keyframes in {{ from {{ opacity: 0; transform: translateY(8px) }} to {{ opacity: 1; transform: none }} }}
      .graph {{ animation: drift 14s ease-in-out infinite; transform-origin: 940px 190px; }}
      @keyframes drift {{ 0%,100% {{ transform: rotate(0deg) }} 50% {{ transform: rotate(2.2deg) }} }}
    </style>
  </defs>
  <rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" rx="18" fill="url(#grid)"/>

  <g class="graph">
    {''.join(edge_svg)}
    {''.join(node_svg)}
  </g>

  <g font-family="{sans}">
    <text class="fade d1" x="64" y="92" font-family="{mono}" font-size="17" fill="#a78bfa" letter-spacing="2">HELLO, WORLD. I'M</text>
    <text class="fade d2" x="62" y="152" font-size="54" font-weight="700" fill="url(#name)">K. M. Mehedi Hassan</text>
    <text class="fade d3" x="64" y="196" font-size="23" fill="#e2e8f0">AI Engineer <tspan fill="#64748b">@</tspan> Datacrata <tspan fill="#64748b">·</tspan> ML Researcher</text>
    <g class="fade d4" font-family="{mono}" font-size="14">
      <rect x="64" y="228" width="118" height="30" rx="15" fill="#a78bfa" fill-opacity="0.14" stroke="#a78bfa" stroke-opacity="0.5"/>
      <text x="123" y="248" text-anchor="middle" fill="#c4b5fd">LLM agents</text>
      <rect x="192" y="228" width="128" height="30" rx="15" fill="#38bdf8" fill-opacity="0.14" stroke="#38bdf8" stroke-opacity="0.5"/>
      <text x="256" y="248" text-anchor="middle" fill="#7dd3fc">Bengali NLP</text>
      <rect x="330" y="228" width="96" height="30" rx="15" fill="#2dd4bf" fill-opacity="0.14" stroke="#2dd4bf" stroke-opacity="0.5"/>
      <text x="378" y="248" text-anchor="middle" fill="#5eead4">Graph ML</text>
      <rect x="436" y="228" width="170" height="30" rx="15" fill="#f472b6" fill-opacity="0.14" stroke="#f472b6" stroke-opacity="0.5"/>
      <text x="521" y="248" text-anchor="middle" fill="#f9a8d4">Complex networks</text>
    </g>
    <text class="fade d4" x="64" y="300" font-family="{mono}" font-size="13" fill="#64748b">// shipping AI to real users by day, writing papers by night</text>
  </g>
</svg>
'''
(out_dir / "header.svg").write_text(header, encoding="utf-8")
print(f"[gen] header.svg: {len(header)/1024:.1f} KB")

# -------------------------------------------------------------- terminal.svg
lines = [
    ("cmd", "whoami"),
    ("out", "K. M. Mehedi Hassan · AI Engineer @ Datacrata · ML researcher · Bangladesh"),
    ("cmd", "cat focus.txt"),
    ("hi",  "→ LLM agents that stay on-policy in production"),
    ("hi",  "→ Document AI: messy scans in, schema-valid JSON out"),
    ("hi",  "→ agent harnesses: context, tools, memory, guardrails, evals"),
    ("hi",  "→ Bengali NLP · graph ML · complex networks"),
    ("cmd", "git log --oneline research/"),
    ("log", ("e5a7f20", "agents: TrustBench, 40 scenarios × 4 language varieties")),
    ("log", ("a1f3c9e", "graph-ml: SDF + DRCF, backprop-free → TKDE / TPAMI")),
    ("log", ("7be20d4", "networks: community detection on citation graphs")),
    ("log", ("3d9b512", "nlp: Bengali cross-lingual transfer → ACM TALLIP")),
    ("log", ("c04e1aa", "embedded-ml: published at NCIM 2025 ✔")),
    ("cmd", ""),
]
TW = 900
line_h = 27
top = 70
TH = top + line_h * (len(lines) - 1) + 28
print(f"[gen] terminal lines: {len(lines)}, height {TH}")


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


rows = []
t = 0.3
for i, (kind, val) in enumerate(lines):
    y = top + i * line_h
    style = f'style="animation-delay:{t:.2f}s"'
    if kind == "cmd":
        cursor = ""
        if val == "":
            cursor = f'<rect class="cursor" x="46" y="{y-15}" width="10" height="19" fill="#a78bfa" {style}/>'
        rows.append(f'<g class="ln" {style}><text x="28" y="{y}"><tspan fill="#2dd4bf">❯</tspan> '
                    f'<tspan fill="#e2e8f0">{esc(val)}</tspan></text>{cursor}</g>')
        t += 0.55
    elif kind == "out":
        rows.append(f'<text class="ln" {style} x="28" y="{y}" fill="#cbd5e1">{esc(val)}</text>')
        t += 0.35
    elif kind == "hi":
        rows.append(f'<text class="ln" {style} x="28" y="{y}" fill="#c4b5fd">{esc(val)}</text>')
        t += 0.3
    else:
        h, msg = val
        rows.append(f'<text class="ln" {style} x="28" y="{y}"><tspan fill="#fbbf24">{h}</tspan>  '
                    f'<tspan fill="#cbd5e1">{esc(msg)}</tspan></text>')
        t += 0.3

terminal = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW} {TH}" width="{TW}" height="{TH}" role="img" aria-label="Terminal: whoami, focus areas and research log">
  <defs>
    <linearGradient id="tbg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#0f1424"/><stop offset="1" stop-color="#0b0f1a"/>
    </linearGradient>
    <style>
      text {{ font-family: 'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace; font-size: 15px; }}
      .ln {{ opacity: 0; animation: show .25s ease-out forwards; }}
      @keyframes show {{ to {{ opacity: 1 }} }}
      .cursor {{ opacity: 0; animation: blink 1s step-end infinite; }}
      @keyframes blink {{ 0%,100% {{ opacity: 1 }} 50% {{ opacity: 0 }} }}
    </style>
  </defs>
  <rect width="{TW}" height="{TH}" rx="14" fill="url(#tbg)" stroke="#2a3150"/>
  <rect width="{TW}" height="40" rx="14" fill="#161c2e"/>
  <rect y="26" width="{TW}" height="14" fill="#161c2e"/>
  <circle cx="26" cy="20" r="6.5" fill="#ff5f57"/><circle cx="48" cy="20" r="6.5" fill="#febc2e"/><circle cx="70" cy="20" r="6.5" fill="#28c840"/>
  <text x="{TW/2}" y="25" text-anchor="middle" fill="#64748b" style="font-size:13px">mehedi@lab: ~</text>
  {''.join(rows)}
</svg>
'''
(out_dir / "terminal.svg").write_text(terminal, encoding="utf-8")
print(f"[gen] terminal.svg: {len(terminal)/1024:.1f} KB, animation ends at {t:.1f}s")
