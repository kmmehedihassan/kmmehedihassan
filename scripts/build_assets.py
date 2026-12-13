"""Build every static, animated SVG used by the profile README.

Writes into assets/:
  btn/*.svg            animated link buttons (shimmer + pulsing dot)
  harness.svg          anatomy of the production agent harness (animated)
  harness-cards.svg    the three harnesses I build
  work.svg             other work at Datacrata
  research.svg         research cards
  certs/*.svg          one clickable card per certification
  shots/exam-portal.svg  cover art for the exam portal (no screenshot in that repo)

All content is visible without animation; motion is decoration only
(shimmer, pulses, travelling tokens), so nothing stays hidden if a viewer
pauses animations for off-screen images.

Usage: python scripts/build_assets.py [assets_dir]
"""
from __future__ import annotations

import logging
import re
import sys
import textwrap
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(levelname)s %(message)s")
log = logging.getLogger("build_assets")

MONO = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
SANS = "'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"
PURPLE, BLUE, TEAL, PINK, AMBER, GREEN, SLATE = "#a78bfa", "#38bdf8", "#2dd4bf", "#f472b6", "#fbbf24", "#4ade80", "#94a3b8"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def bg_defs(uid: str) -> str:
    return f'''<linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b0f1a"/><stop offset="0.65" stop-color="#111733"/><stop offset="1" stop-color="#1b1240"/>
    </linearGradient>
    <linearGradient id="shine{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0"/><stop offset="0.5" stop-color="#ffffff" stop-opacity="0.07"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>'''


def shimmer(uid: str, x: float, y: float, w: float, h: float, rx: float, dur: float, begin: float) -> str:
    """A soft light band that sweeps across a rounded rect."""
    cid = f"clip{uid}_{int(x)}_{int(y)}"
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="{x - w*0.6:.0f}" y="{y}" width="{w*0.6:.0f}" height="{h}" fill="url(#shine{uid})">'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;{w*1.6:.0f} 0;{w*1.6:.0f} 0" keyTimes="0;0.55;1" '
            f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></rect></g>')


def pulse_dot(cx: float, cy: float, color: str, r: float = 4, begin: float = 0) -> str:
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="1.5">'
            f'<animate attributeName="r" values="{r};{r*3}" dur="1.8s" begin="{begin}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.9;0" dur="1.8s" begin="{begin}s" repeatCount="indefinite"/></circle>')


def wrap_tspans(text: str, x: float, width_chars: int, line_h: float, max_lines: int = 4) -> str:
    lines = textwrap.wrap(text, width_chars)
    if len(lines) > max_lines:
        log.warning("text clipped to %d lines: %r", max_lines, text[:50])
        lines = lines[:max_lines]
    return "".join(f'<tspan x="{x}" dy="{0 if i == 0 else line_h}">{esc(l)}</tspan>' for i, l in enumerate(lines))


def svg_doc(w: float, h: float, label: str, body: str, uid: str, extra_defs: str = "") -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{esc(label)}">\n'
            f'  <defs>{bg_defs(uid)}{extra_defs}</defs>\n{body}\n</svg>\n')


def text_w(s: str, px: float) -> float:
    """Rough monospace width estimate."""
    return len(s) * px * 0.61


# ----------------------------------------------------------------- buttons
BUTTONS = {
    "linkedin": ("in", "LinkedIn", "#0A66C2"),
    "email": ("@", "Email me", "#ea4335"),
    "datacrata": ("◆", "Datacrata", PURPLE),
    "collab": ("✦", "Open to research collabs", TEAL),
    "live": ("▶", "Live demo", GREEN),
    "code": ("&lt;/&gt;", "Code", BLUE),
}


def build_button(name: str, icon: str, label: str, color: str) -> str:
    h = 36
    w = 46 + text_w(label, 14) + (text_w(icon.replace("&lt;", "<").replace("&gt;", ">"), 13) if len(icon) > 2 else 10)
    icon_x = 30
    icon_plain = icon.replace("&lt;", "<").replace("&gt;", ">")
    label_x = icon_x + text_w(icon_plain, 13) + 8
    w = label_x + text_w(label, 14) + 18
    body = f'''  <rect x="0.5" y="0.5" width="{w-1:.0f}" height="{h-1}" rx="18" fill="#11172b" stroke="{color}" stroke-opacity="0.75"/>
  {shimmer(name, 0.5, 0.5, w-1, h-1, 18, 3.2, 0)}
  {pulse_dot(16, h/2, color, 3.5)}
  <text x="{icon_x}" y="{h/2+5}" font-family="{MONO}" font-size="13" font-weight="700" fill="{color}">{icon}</text>
  <text x="{label_x:.0f}" y="{h/2+5}" font-family="{SANS}" font-size="14" font-weight="600" fill="#e2e8f0">{esc(label)}</text>'''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h}" width="{w:.0f}" height="{h}" role="img" aria-label="{esc(label)}">'
            f'<defs><linearGradient id="shine{name}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset="0.5" stop-color="#fff" stop-opacity="0.16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>\n{body}\n</svg>\n')


# ----------------------------------------------------------- harness.svg
def build_harness() -> str:
    W, H = 1060, 560
    u = "h"
    parts: list[str] = []

    def box(x, y, w, h, kicker, title, lines, col, title_size=15):
        sub = "".join(f'<text x="{x+16}" y="{y+62+i*17}" font-family="{SANS}" font-size="11.5" fill="#94a3b8">{esc(l)}</text>'
                      for i, l in enumerate(lines))
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#151b30" stroke="{col}" stroke-opacity="0.7"/>'
                f'<rect x="{x}" y="{y}" width="4" height="{h}" rx="2" fill="{col}"/>'
                f'<text x="{x+16}" y="{y+22}" font-family="{MONO}" font-size="10.5" fill="{col}" letter-spacing="1.5">{kicker}</text>'
                f'<text x="{x+16}" y="{y+43}" font-family="{SANS}" font-size="{title_size}" font-weight="600" fill="#f1f5f9">{esc(title)}</text>{sub}')

    def arrow(x1, y1, x2, y2, col="#475569", dash=False, marker="a"):
        d = ' stroke-dasharray="5 5"' if dash else ""
        return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{col}" stroke-width="1.6" fill="none"{d} marker-end="url(#{marker})"/>'

    y1, bh = 120, 128
    # 1 inbound
    parts.append(box(28, y1, 150, bh, "INPUT", "User or event", ["chat, API or webhook", "any language,", "incl. code-mixed"], SLATE))
    # 2 context
    parts.append(box(202, y1, 190, bh, "CONTEXT", "Context engineering", ["routing + retrieval", "few-shot examples", "memory · policies"], BLUE))
    # 3 agent loop
    ax, aw = 416, 238
    parts.append(f'<rect x="{ax}" y="{y1-16}" width="{aw}" height="{bh+32}" rx="14" fill="#171e38" stroke="{PURPLE}" stroke-opacity="0.85"/>'
                 f'<text x="{ax+16}" y="{y1+6}" font-family="{MONO}" font-size="10.5" fill="{PURPLE}" letter-spacing="1.5">AGENT LOOP</text>')
    mx, my, tx, ty = ax + 16, y1 + 30, ax + 130, y1 + 30
    parts.append(f'<rect x="{mx}" y="{my}" width="92" height="54" rx="10" fill="#0f1426" stroke="{PURPLE}" stroke-opacity="0.6"/>'
                 f'<text x="{mx+46}" y="{my+24}" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="600" fill="#f1f5f9">LLM</text>'
                 f'<text x="{mx+46}" y="{my+41}" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="#94a3b8">any model</text>'
                 f'<rect x="{tx}" y="{ty}" width="92" height="54" rx="10" fill="#0f1426" stroke="{PURPLE}" stroke-opacity="0.6"/>'
                 f'<text x="{tx+46}" y="{ty+24}" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="600" fill="#f1f5f9">Tools</text>'
                 f'<text x="{tx+46}" y="{ty+41}" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="#94a3b8">MCP · APIs</text>')
    loop = f"M{mx+92},{my+16} C{mx+107},{my+4} {tx-19},{ty+4} {tx},{ty+16} M{tx},{ty+38} C{tx-19},{ty+50} {mx+107},{my+50} {mx+92},{my+38}"
    parts.append(f'<path d="{loop}" stroke="{PURPLE}" stroke-width="1.5" fill="none" marker-end="url(#ap)"/>')
    loop_token = f"M{mx+92},{my+16} C{mx+107},{my+4} {tx-19},{ty+4} {tx},{ty+16} L{tx},{ty+38} C{tx-19},{ty+50} {mx+107},{my+50} {mx+92},{my+38} Z"
    parts.append(f'<circle r="3.5" fill="{PURPLE}"><animateMotion dur="1.8s" repeatCount="indefinite" path="{loop_token}"/></circle>')
    parts.append(f'<text x="{ax+aw/2}" y="{y1+112}" text-anchor="middle" font-family="{SANS}" font-size="11.5" fill="#94a3b8">think → call tool → observe → repeat</text>')
    # 4 guardrails
    gx, gw = 678, 190
    parts.append(box(gx, y1, gw, bh, "GUARDRAILS", "Judge & repair", ["LLM judge vs policy", "bounded rewrite loop", "deterministic checks"], PINK))
    # 5 send
    parts.append(box(892, y1, 140, bh, "OUTPUT", "Act or reply", ["grounded, on-policy,", "in the user's", "own language"], GREEN))
    ay = y1 + bh / 2
    parts += [arrow(180, ay, 199, ay), arrow(394, ay, 413, ay), arrow(656, ay, 675, ay), arrow(870, ay, 889, ay)]
    parts.append(pulse_dot(gx + gw - 18, y1 + 18, PINK, 3.5))

    # bottom row: observability -> evals -> improvements
    y2, bh2 = 368, 96
    parts.append(box(202, y2, 190, bh2, "OBSERVE", "Traces", ["every turn, tool call", "and verdict recorded"], AMBER))
    parts.append(box(416, y2, 238, bh2, "EVALUATE", "Eval harness", ["scenario suites + simulated users,", "pass^k · violations · over-refusal"], TEAL))
    parts.append(box(678, y2, 190, bh2, "IMPROVE", "Rules & examples", ["new rules, examples", "and prompt fixes"], BLUE))
    parts.append(arrow(962, y1 + bh + 4, 962, y2 + 40, AMBER, True, "aa"))
    parts.append(f'<path d="M962,{y2+40} L962,{y2+bh2+26} L297,{y2+bh2+26} L297,{y2+bh2+4}" stroke="{AMBER}" stroke-width="1.6" fill="none" stroke-dasharray="5 5" marker-end="url(#aa)"/>')
    parts.append(arrow(394, y2 + bh2 / 2, 413, y2 + bh2 / 2))
    parts.append(arrow(656, y2 + bh2 / 2, 675, y2 + bh2 / 2))
    parts.append(f'<path d="M773,{y2-3} L773,{y1+bh+6}" stroke="{BLUE}" stroke-width="1.6" fill="none" stroke-dasharray="5 5" marker-end="url(#ab)"/>')
    parts.append(f'<path d="M773,{y2-24} L297,{y2-24} L297,{y1+bh+6}" stroke="{BLUE}" stroke-width="1.6" fill="none" stroke-dasharray="5 5" marker-end="url(#ab)"/>')
    parts.append(f'<text x="535" y="{y2-30}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{BLUE}">feedback loop: what fails in evals becomes a rule or an example</text>')
    parts.append(f'<text x="972" y="{y2+5}" font-family="{MONO}" font-size="11" fill="{AMBER}">trace</text>')

    # travelling tokens on the main path
    main = f"M100,{ay} L1000,{ay}"
    tokens = "".join(f'<circle r="5" fill="#e2e8f0" opacity="{op}"><animateMotion dur="6s" begin="{b}s" repeatCount="indefinite" path="{main}"/></circle>'
                     for b, op in [(0, 1), (3, 0.55)])
    fb = f"M962,{y1+bh} L962,{y2+bh2+26} L297,{y2+bh2+26} L297,{y2+bh2}"
    tokens += f'<circle r="4" fill="{AMBER}"><animateMotion dur="5s" repeatCount="indefinite" path="{fb}"/></circle>'

    header = (f'<rect width="{W}" height="{H}" rx="18" fill="url(#bg{u})"/>'
              f'<text x="28" y="46" font-family="{SANS}" font-size="21" font-weight="700" fill="#f1f5f9">How I build agents that hold up in production</text>'
              f'<text x="28" y="72" font-family="{MONO}" font-size="12.5" fill="#64748b">the model is one box. everything around it is what keeps the agent on-policy</text>'
              f'<text x="{W-28}" y="{H-20}" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="#475569">LangGraph · MCP · FastAPI · vector search · PostgreSQL</text>')
    markers = "".join(
        f'<marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
        for mid, c in [("a", "#475569"), ("ap", PURPLE), ("aa", AMBER), ("ab", BLUE)])
    body = header + tokens + "".join(parts)
    log.info("harness.svg: %d elements", len(parts))
    return svg_doc(W, H, "Agent harness: input, context engineering, agent loop of model and tools, guardrails, output; traces feed an eval harness whose failures become new rules and examples", body, u, markers)


# ------------------------------------------------------------- card grids
def card_grid(cards: list[dict], cols: int, cw: int, ch: int, uid: str, label: str, subtitle: str | None = None,
              wrap_chars: int = 44) -> str:
    gap, x0 = 18, 28
    y0 = 56 if subtitle else 28
    rows = (len(cards) + cols - 1) // cols
    W = x0 * 2 + cols * cw + (cols - 1) * gap
    H = y0 + rows * ch + (rows - 1) * gap + 28
    out = [f'<rect width="{W}" height="{H}" rx="18" fill="url(#bg{uid})"/>']
    if subtitle:
        out.append(f'<text x="28" y="38" font-family="{MONO}" font-size="12.5" fill="#64748b">{esc(subtitle)}</text>')
    for i, c in enumerate(cards):
        r, k = divmod(i, cols)
        last_row_n = len(cards) - r * cols
        offset = (cols - min(cols, last_row_n)) * (cw + gap) / 2 if r == rows - 1 else 0
        x, y = x0 + offset + k * (cw + gap), y0 + r * (ch + gap)
        col = c["color"]
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="#151b30" stroke="#262f4d"/>')
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="4" rx="2" fill="{col}">'
                   f'<animate attributeName="opacity" values="1;0.45;1" dur="3s" begin="{0.4*i:.1f}s" repeatCount="indefinite"/></rect>')
        out.append(shimmer(uid, x, y, cw, ch, 14, 5.5, round(0.7 * i, 1)))
        out.append(f'<text x="{x+20}" y="{y+30}" font-family="{MONO}" font-size="10.5" fill="{col}" letter-spacing="1.6">{esc(c["kicker"])}</text>')
        out.append(f'<text x="{x+20}" y="{y+56}" font-family="{SANS}" font-size="17" font-weight="700" fill="#f1f5f9">{esc(c["title"])}</text>')
        out.append(f'<text y="{y+81}" font-family="{SANS}" font-size="12.5" fill="#94a3b8">{wrap_tspans(c["desc"], x+20, wrap_chars, 18, 4)}</text>')
        if c.get("chips"):
            cx = x + 20
            for chip in c["chips"]:
                w = text_w(chip, 11) + 16
                out.append(f'<rect x="{cx:.0f}" y="{y+ch-36}" width="{w:.0f}" height="22" rx="11" fill="#0f1426" stroke="#334155"/>'
                           f'<text x="{cx+w/2:.0f}" y="{y+ch-21}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="#cbd5e1">{esc(chip)}</text>')
                cx += w + 6
        if c.get("status"):
            s = c["status"]
            pw = text_w(s, 11.5) + 34
            px, py = x + 20, y + ch - 38
            out.append(f'<rect x="{px}" y="{py}" width="{pw:.0f}" height="24" rx="12" fill="{col}" fill-opacity="0.13" stroke="{col}" stroke-opacity="0.55"/>')
            out.append(pulse_dot(px + 13, py + 12, col, 3, begin=0.3 * i))
            out.append(f'<text x="{px+24}" y="{py+16}" font-family="{MONO}" font-size="11.5" fill="{col}">{esc(s)}</text>')
    log.info("%s: %d cards, %dx%d", uid, len(cards), W, H)
    return svg_doc(W, H, label, "".join(out), uid)


HARNESS_CARDS = [
    dict(kicker="PRODUCTION", title="Customer-facing agents", color=PURPLE, status="In production",
         desc="Tool-using agents for real customers: context routing, memory, a judge-and-repair guardrail loop, deterministic checks and a full trace of every run."),
    dict(kicker="EVALUATION", title="TrustBench", color=TEAL, status="Powers 2 papers",
         desc="My agent benchmark harness: mock business tools, 40 scenarios in 4 language varieties, LLM-simulated customers, deterministic scoring, pass^k and over-refusal."),
    dict(kicker="DEVELOPER HARNESS", title="Claude Code skills & hooks", color=AMBER, status="Daily driver",
         desc="Project rules, custom skills, session hooks and MCP tools, so coding agents write, test and run experiments under the same rules I would."),
]

WORK_CARDS = [
    dict(kicker="DOCUMENT AI", title="Scans in, clean JSON out", color=BLUE, chips=["OCR", "vision LLMs", "schema validation"],
         desc="Pipelines that turn messy scanned documents into structured, schema-validated data."),
    dict(kicker="ML SYSTEMS", title="Forecasting & ML APIs", color=TEAL, chips=["FastAPI", "async Postgres", "RBAC"],
         desc="Services that put models behind fast, secure APIs with role-based access control."),
    dict(kicker="DEVELOPER TOOLING", title="Code generators", color=PURPLE, chips=["SQLAlchemy", "Alembic", "OpenAPI codegen"],
         desc="Tools that go from a data model to a full API and a typed frontend client in one command."),
    dict(kicker="REAL-TIME", title="Voice & live apps", color=PINK, chips=["WebRTC", "React"],
         desc="Real-time voice calling and live features inside web apps."),
]

RESEARCH_CARDS = [
    dict(kicker="EMBEDDED ML", title="Smart building control", color=GREEN, status="Published · NCIM 2025",
         desc="ML on an Arduino Uno that drives lighting and shading from motion, light, CO₂ and temperature sensors."),
    dict(kicker="AGENT TRUST", title="BanglaTau", color=PURPLE, status="Benchmark built",
         desc="Do tool-using agents still follow business policy when customers write in Bengali, romanized Bengali or Banglish?"),
    dict(kicker="AGENT TRUST", title="BD-AgentComply", color=PINK, status="Benchmark built",
         desc="Do business agents take actions that break Bangladeshi law? Same harness, statute-grounded rules."),
    dict(kicker="NLP", title="Bengali transfer", color=BLUE, status="Manuscript · TALLIP",
         desc="100 labelled Bengali sentences lift mBERT NER from 70.5 to 76.3 F1. MuRIL halves the zero-shot gap."),
    dict(kicker="GRAPH ML", title="Backprop-free graphs", color=PURPLE, status="→ TKDE / TPAMI",
         desc="SDF and DRCF: node classification with no convolutions and no gradient training at all."),
    dict(kicker="COMPLEX NETWORKS", title="Community detection", color=PINK, status="Thesis",
         desc="Deep community detection on citation networks, and how graph methods break under heterophily."),
    dict(kicker="ROBUST ML", title="BEACON", color=TEAL, status="Paper written",
         desc="Open-vocabulary aerial search that stays calibrated under a tight energy budget."),
    dict(kicker="ROBUST ML", title="KEEL", color=AMBER, status="In progress",
         desc="Catching spoofed ships: AIS tracks matched to SAR detections with unbalanced optimal transport."),
]


# ------------------------------------------------------------------ certs
# (slug, title, provider, status, color, provider_mark)
CERTS = [
    ("langchain-python", "Introduction to LangChain (Python)", "LangChain Academy", "verified", "#1C9E8F", "LC"),
    ("langchain-deep-agents", "Introduction to Deep Agents", "LangChain Academy", "verified", "#1C9E8F", "LC"),
    ("langchain-evals", "Improving Agents With Evals", "LangChain Academy", "verified", "#1C9E8F", "LC"),
    ("langchain-agent-server", "LangSmith Agent Server", "LangChain Academy", "verified", "#1C9E8F", "LC"),
    ("langchain-monitoring", "Monitoring Production Agents", "LangChain Academy", "verified", "#1C9E8F", "LC"),
    ("anthropic-claude-code", "Claude Code in Action", "Anthropic Academy", "verified", "#D97757", "A\\"),
    ("anthropic-mcp", "Model Context Protocol", "Anthropic Academy", "verified", "#D97757", "A\\"),
    ("anthropic-ai-fluency", "AI Fluency: Framework & Foundations", "Anthropic Academy", "verified", "#D97757", "A\\"),
    ("hf-agents", "AI Agents Course", "Hugging Face", "completed", "#FFD21E", "HF"),
    ("hf-mcp", "MCP Course", "Hugging Face", "completed", "#FFD21E", "HF"),
    ("hf-llm", "LLM Course", "Hugging Face", "completed", "#FFD21E", "HF"),
    ("donner-agentic", "AI Engineer Agentic Track", "Ed Donner", "completed", "#a78bfa", "ED"),
    ("donner-core", "AI Engineer Core Track", "Ed Donner", "completed", "#a78bfa", "ED"),
    ("ms-foundry", "Applied Skill: Foundry Gen AI App", "Microsoft", "verified", "#0078D4", "MS"),
    ("ms-genai-agents", "Intro to Generative AI & Agents", "Microsoft Learn", "verified", "#0078D4", "MS"),
    ("google-genai", "Introduction to Generative AI", "Google Cloud", "completed", "#4285F4", "G"),
    ("ms-data-analytics", "Get Started with Data Analytics", "Microsoft Learn", "verified", "#0078D4", "MS"),
    ("ms-tsql", "Introduction to Transact-SQL", "Microsoft Learn", "verified", "#0078D4", "MS"),
    ("ms-excel-copilot", "Work Smarter in Excel with Copilot", "Microsoft Learn", "verified", "#0078D4", "MS"),
    ("aws-mle", "AWS ML Engineer – Associate", "Amazon Web Services", "progress", "#FF9900", "AWS"),
    ("gcp-pmle", "Professional ML Engineer", "Google Cloud", "progress", "#4285F4", "GC"),
]
STATUS = {"verified": ("✓ Verified", GREEN), "completed": ("✓ Completed", TEAL), "progress": ("In progress", AMBER)}


def build_cert(slug: str, title: str, provider: str, status: str, color: str, mark: str) -> str:
    W, H = 340, 86
    label, scol = STATUS[status]
    t = title if len(title) <= 36 else title[:35] + "…"
    body = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="url(#bg{slug})" stroke="#262f4d"/>',
            shimmer(slug, 0.5, 0.5, W - 1, H - 1, 14, 4.5, 0),
            f'<circle cx="38" cy="{H/2}" r="22" fill="{color}" fill-opacity="0.16" stroke="{color}" stroke-opacity="0.7"/>',
            f'<text x="38" y="{H/2+5}" text-anchor="middle" font-family="{MONO}" font-size="{13 if len(mark) < 3 else 11}" font-weight="700" fill="{color}">{esc(mark)}</text>',
            f'<text x="72" y="30" font-family="{SANS}" font-size="13.5" font-weight="600" fill="#f1f5f9">{esc(t)}</text>',
            f'<text x="72" y="49" font-family="{MONO}" font-size="11" fill="#94a3b8">{esc(provider)}</text>']
    if status == "progress":
        body.append(f'<rect x="72" y="60" width="150" height="6" rx="3" fill="#1e293b"/>'
                    f'<rect x="72" y="60" width="60" height="6" rx="3" fill="{scol}"><animate attributeName="width" values="40;110;40" dur="4s" repeatCount="indefinite"/></rect>'
                    f'<text x="232" y="67" font-family="{MONO}" font-size="11" fill="{scol}">{label}</text>')
    else:
        body.append(pulse_dot(78, 66, scol, 3))
        body.append(f'<text x="88" y="70" font-family="{MONO}" font-size="11" fill="{scol}">{label}</text>')
    return svg_doc(W, H, f"{title}, {provider}, {label}", "".join(body), slug)


# --------------------------------------------------------- exam cover art
def build_exam_cover() -> str:
    W, H = 800, 500
    u = "ex"
    q = [("১.", "তাপের একক কোনটি?", ["জুল ✓", "নিউটন", "ওয়াট", "প্যাসকেল"]),]
    opts = "".join(
        f'<rect x="{120+i*150}" y="290" width="136" height="44" rx="10" fill="{"#14532d" if i == 0 else "#151b30"}" stroke="{"#4ade80" if i == 0 else "#334155"}"/>'
        f'<text x="{188+i*150}" y="318" text-anchor="middle" font-family="{SANS}" font-size="16" fill="#e2e8f0">{esc(o)}</text>'
        for i, o in enumerate(q[0][2]))
    body = (f'<rect width="{W}" height="{H}" fill="url(#bg{u})"/>'
            f'<text x="60" y="90" font-family="{MONO}" font-size="16" fill="{PURPLE}" letter-spacing="2">ONLINE EXAM PORTAL</text>'
            f'<text x="60" y="140" font-family="{SANS}" font-size="38" font-weight="700" fill="#f1f5f9">MCQ · Short · CQ exams</text>'
            f'<text x="60" y="176" font-family="{SANS}" font-size="18" fill="#94a3b8">Bangla, LaTeX math, photo answers, auto-submit timer</text>'
            f'<rect x="100" y="210" width="600" height="150" rx="16" fill="#111733" stroke="#334155"/>'
            f'<text x="120" y="258" font-family="{SANS}" font-size="22" fill="#f1f5f9">{esc(q[0][0])} {esc(q[0][1])}</text>{opts}'
            f'<rect x="560" y="226" width="124" height="34" rx="17" fill="{AMBER}" fill-opacity="0.15" stroke="{AMBER}"/>'
            f'<text x="622" y="249" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{AMBER}">⏱ 09:58</text>'
            f'<rect x="100" y="396" width="600" height="10" rx="5" fill="#1e293b"/>'
            f'<rect x="100" y="396" width="380" height="10" rx="5" fill="{GREEN}"><animate attributeName="width" values="300;460;300" dur="5s" repeatCount="indefinite"/></rect>'
            f'<text x="100" y="440" font-family="{MONO}" font-size="14" fill="#64748b">weakest topic: latent heat → re-teach</text>')
    return svg_doc(W, H, "Online Exam Portal cover", body, u)


# ------------------------------------------------------------------- main
def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "assets"
    for sub in ("btn", "certs", "shots"):
        (out / sub).mkdir(parents=True, exist_ok=True)
    log.info("output dir: %s", out)

    for name, (icon, label, color) in BUTTONS.items():
        (out / "btn" / f"{name}.svg").write_text(build_button(name, icon, label, color), encoding="utf-8")
    log.info("buttons: %d", len(BUTTONS))

    files = {
        "harness.svg": build_harness(),
        "harness-cards.svg": card_grid(HARNESS_CARDS, 3, 318, 196, "hc", "Three harnesses I build: customer-facing agents, TrustBench eval harness, Claude Code skills and hooks"),
        "work.svg": card_grid(WORK_CARDS, 2, 498, 160, "wk", "What else I build: document AI, ML APIs, code generators, real-time apps", wrap_chars=70),
        "research.svg": card_grid(RESEARCH_CARDS, 4, 236, 200, "rs", "Research cards", "agent trust · low-resource NLP · graph learning · complex networks · robust ML · embedded ML", wrap_chars=32),
        "shots/exam-portal.svg": build_exam_cover(),
    }
    for name, svg in files.items():
        (out / name).write_text(svg, encoding="utf-8")
        log.info("wrote %s (%.1f KB)", name, len(svg) / 1024)

    for c in CERTS:
        (out / "certs" / f"{c[0]}.svg").write_text(build_cert(*c), encoding="utf-8")
    log.info("certs: %d (%d in progress)", len(CERTS), sum(c[3] == "progress" for c in CERTS))

    # sanity: every svg is well-formed XML
    import xml.dom.minidom
    n = 0
    for f in out.rglob("*.svg"):
        xml.dom.minidom.parseString(f.read_text(encoding="utf-8"))
        n += 1
    log.info("validated %d svg files", n)


if __name__ == "__main__":
    main()
