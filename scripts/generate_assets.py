#!/usr/bin/env python3
"""Generate original, watermark-free Cinematic Aurora SVGs (dark + light modes)
for shreev1120's GitHub profile README.

All SVGs are self-contained (zero external URLs, zero JS) and compatible with
GitHub's camo image proxy inside <picture> tags.
"""

from __future__ import annotations

import html
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT_SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
FONT_MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"


def palette(mode: str) -> dict[str, str]:
    if mode == "dark":
        return {
            "bg": "#060a12",
            "card": "#0b111d",
            "card2": "#0f1727",
            "card_glass": "#0d1524",
            "border": "#1e2e47",
            "border_glow": "#1f4e63",
            "text": "#f1f5f9",
            "text_soft": "#cbd5e1",
            "muted": "#8b9bb4",
            "dim": "#586882",
            "cyan": "#22d3ee",
            "teal": "#14b8a6",
            "indigo": "#818cf8",
            "violet": "#a78bfa",
            "emerald": "#34d399",
            "amber": "#fbbf24",
            "bar_bg": "#152033",
            "orb_opacity": "0.28",
            "sq_light": "#162438",
            "sq_dark": "#0c1422",
            "piece_w": "#e0f7ff",
            "piece_w_stroke": "#22d3ee",
            "piece_b": "#1e293b",
            "piece_b_stroke": "#818cf8",
            "pill_bg": "#101a2d",
        }
    return {
        "bg": "#f4f8fc",
        "card": "#ffffff",
        "card2": "#f8fbff",
        "card_glass": "#f0f6fc",
        "border": "#cfe0f0",
        "border_glow": "#7dd3e8",
        "text": "#0f172a",
        "text_soft": "#334155",
        "muted": "#475569",
        "dim": "#64748b",
        "cyan": "#0891b2",
        "teal": "#0d9488",
        "indigo": "#4f46e5",
        "violet": "#7c3aed",
        "emerald": "#059669",
        "amber": "#d97706",
        "bar_bg": "#e2ecf5",
        "orb_opacity": "0.18",
        "sq_light": "#e4f0fa",
        "sq_dark": "#c4dae9",
        "piece_w": "#ffffff",
        "piece_w_stroke": "#0891b2",
        "piece_b": "#1e293b",
        "piece_b_stroke": "#4f46e5",
        "pill_bg": "#eff6fc",
    }


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def aurora_defs(p: dict[str, str], uid: str) -> str:
    return f"""
    <linearGradient id="accent-{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p['cyan']}"/>
      <stop offset="50%" stop-color="{p['teal']}"/>
      <stop offset="100%" stop-color="{p['indigo']}"/>
    </linearGradient>
    <linearGradient id="accentDiag-{uid}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{p['cyan']}" stop-opacity="0.65"/>
      <stop offset="50%" stop-color="{p['teal']}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{p['indigo']}" stop-opacity="0.55"/>
    </linearGradient>
    <linearGradient id="cardBg-{uid}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{p['card']}"/>
      <stop offset="100%" stop-color="{p['card2']}"/>
    </linearGradient>
    <radialGradient id="orbA-{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p['cyan']}" stop-opacity="{p['orb_opacity']}"/>
      <stop offset="100%" stop-color="{p['cyan']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbB-{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p['indigo']}" stop-opacity="{p['orb_opacity']}"/>
      <stop offset="100%" stop-color="{p['indigo']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbC-{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p['teal']}" stop-opacity="{p['orb_opacity']}"/>
      <stop offset="100%" stop-color="{p['teal']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid-{uid}" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{p['border']}" stroke-width="0.6" stroke-opacity="0.4"/>
    </pattern>"""


def make_pills(
    items: list[str],
    start_x: float,
    y: float,
    p: dict[str, str],
    height: float = 26,
    gap: float = 8,
    font_size: float = 11.5,
) -> str:
    parts = []
    x = start_x
    for item in items:
        w = max(56, len(item) * 7.2 + 22)
        parts.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{height}" rx="13" '
            f'fill="{p["pill_bg"]}" stroke="{p["border_glow"]}" stroke-opacity="0.65" stroke-width="1"/>'
        )
        parts.append(
            f'<text x="{x + w / 2:.1f}" y="{y + height / 2 + 4:.1f}" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="{font_size}" font-weight="600" '
            f'fill="{p["text_soft"]}">{esc(item)}</text>'
        )
        x += w + gap
    return "\n  ".join(parts)


# ---------------------------------------------------------------------------
# 1. Hero Card
# ---------------------------------------------------------------------------
def build_hero(mode: str) -> str:
    p = palette(mode)
    uid = f"hero-{mode}"
    pills = make_pills(
        ["Python", "TypeScript", "Qiskit", "PyTorch", "Java 21", "ESP32"],
        start_x=176,
        y=204,
        p=p,
    )
    stats = [
        ("9.30", "CGPA"),
        ("01", "PATENT"),
        ("11", "PROJECTS"),
        ("06", "CREDS"),
    ]
    stat_svg = []
    for i, (val, lbl) in enumerate(stats):
        col = i % 2
        row = i // 2
        sx = 772 + col * 94
        sy = 58 + row * 82
        stat_svg.append(
            f'<rect x="{sx}" y="{sy}" width="84" height="70" rx="12" '
            f'fill="{p["card_glass"]}" fill-opacity="0.9" stroke="{p["border"]}" stroke-width="1"/>'
        )
        stat_svg.append(
            f'<text x="{sx + 42}" y="{sy + 34}" text-anchor="middle" '
            f'font-family="{FONT_SANS}" font-size="22" font-weight="800" fill="{p["cyan"]}">{val}</text>'
        )
        stat_svg.append(
            f'<text x="{sx + 42}" y="{sy + 54}" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.2" '
            f'fill="{p["muted"]}">{lbl}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="270" viewBox="0 0 1000 270" role="img" aria-label="K. Shree Vignesh cinematic profile card">
  <defs>
    {aurora_defs(p, uid)}
    <clipPath id="clip-{uid}">
      <rect x="6" y="6" width="988" height="258" rx="22"/>
    </clipPath>
    <style>
      @keyframes pulseDot-{uid} {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.45; transform: scale(0.85); }}
      }}
      @keyframes driftA-{uid} {{
        0%, 100% {{ transform: translate(0px, 0px); }}
        50% {{ transform: translate(35px, 18px); }}
      }}
      @keyframes driftB-{uid} {{
        0%, 100% {{ transform: translate(0px, 0px); }}
        50% {{ transform: translate(-28px, -16px); }}
      }}
      @keyframes spinSlow-{uid} {{
        from {{ transform: rotate(0deg); }}
        to {{ transform: rotate(360deg); }}
      }}
      .dot-{uid} {{ transform-origin: 184px 245px; animation: pulseDot-{uid} 2.2s ease-in-out infinite; }}
      .orb1-{uid} {{ animation: driftA-{uid} 9s ease-in-out infinite; }}
      .orb2-{uid} {{ animation: driftB-{uid} 11s ease-in-out infinite; }}
      .ring-{uid} {{ transform-origin: 100px 135px; animation: spinSlow-{uid} 18s linear infinite; }}
    </style>
  </defs>

  <rect x="6" y="6" width="988" height="258" rx="22" fill="url(#cardBg-{uid})"/>
  <g clip-path="url(#clip-{uid})">
    <rect x="6" y="6" width="988" height="258" fill="url(#grid-{uid})"/>
    <ellipse class="orb1-{uid}" cx="150" cy="70" rx="260" ry="180" fill="url(#orbA-{uid})"/>
    <ellipse class="orb2-{uid}" cx="870" cy="210" rx="280" ry="190" fill="url(#orbB-{uid})"/>
    <ellipse cx="520" cy="260" rx="260" ry="120" fill="url(#orbC-{uid})"/>
    <rect x="6" y="6" width="988" height="4" fill="url(#accent-{uid})"/>
  </g>
  <rect x="6" y="6" width="988" height="258" rx="22" fill="none" stroke="url(#accentDiag-{uid})" stroke-width="1.5"/>

  <!-- Stylized SV. monogram emblem -->
  <g>
    <circle class="ring-{uid}" cx="100" cy="135" r="56" fill="none" stroke="url(#accent-{uid})" stroke-width="2" stroke-dasharray="10 6 3 6"/>
    <circle cx="100" cy="135" r="46" fill="{p['card_glass']}" stroke="{p['border_glow']}" stroke-width="1.5"/>
    <text x="100" y="147" text-anchor="middle" font-family="{FONT_SANS}" font-size="34" font-weight="900" letter-spacing="-1.5" fill="url(#accent-{uid})">SV.</text>
    <text x="100" y="214" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.2" fill="{p['muted']}">@shreev1120</text>
  </g>

  <!-- Identity block -->
  <text x="176" y="62" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="2" fill="{p['cyan']}">SOFTWARE ENGINEER · PUBLISHED PATENT CO-INVENTOR</text>
  <text x="176" y="114" font-family="{FONT_SANS}" font-size="44" font-weight="900" letter-spacing="-1" fill="{p['text']}">K. Shree Vignesh</text>
  <text x="176" y="149" font-family="{FONT_SANS}" font-size="15.5" font-weight="500" fill="{p['text_soft']}">Building quantum-classical ML, AI products, static analysers,</text>
  <text x="176" y="172" font-family="{FONT_SANS}" font-size="15.5" font-weight="500" fill="{p['text_soft']}">and sensor-less IoT hardware at VIT Vellore.</text>

  <!-- Tech pills -->
  {pills}

  <!-- Availability line -->
  <circle class="dot-{uid}" cx="184" cy="245" r="4.5" fill="{p['emerald']}"/>
  <text x="197" y="249" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{p['muted']}">Open to SWE internships, AI/ML research &amp; full-stack roles · Vellore, IN</text>

  <!-- Right divider & metrics -->
  <line x1="744" y1="42" x2="744" y2="228" stroke="{p['border']}" stroke-width="1" stroke-dasharray="4 4"/>
  <text x="861" y="42" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="2" fill="{p['dim']}">PROFILE TELEMETRY</text>
  {"".join(stat_svg)}
  <text x="861" y="242" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{p['muted']}">IPO APP · 202641115414</text>
</svg>
"""


# ---------------------------------------------------------------------------
# 2. Terminal ASCII Wordmark
# ---------------------------------------------------------------------------
ASCII_NAME = [
    "███████╗██╗  ██╗██████╗ ███████╗███████╗    ██╗   ██╗██╗ ██████╗ ███╗   ██╗███████╗███████╗██╗  ██╗",
    "██╔════╝██║  ██║██╔══██╗██╔════╝██╔════╝    ██║   ██║██║██╔════╝ ████╗  ██║██╔════╝██╔════╝██║  ██║",
    "███████╗███████║██████╔╝█████╗  █████╗      ██║   ██║██║██║  ███╗██╔██╗ ██║█████╗  ███████╗███████║",
    "╚════██║██╔══██║██╔══██╗██╔══╝  ██╔══╝      ╚██╗ ██╔╝██║██║   ██║██║╚██╗██║██╔══╝  ╚════██║██╔══██║",
    "███████║██║  ██║██║  ██║███████╗███████╗     ╚████╔╝ ██║╚██████╔╝██║ ╚████║███████╗███████║██║  ██║",
    "╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝      ╚═══╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝╚══════╝╚═╝  ╚═╝",
]


def build_wordmark(mode: str) -> str:
    p = palette(mode)
    uid = f"wm-{mode}"
    rows = []
    for i, line in enumerate(ASCII_NAME):
        rows.append(
            f'<text x="500" y="{70 + i * 13.5:.1f}" text-anchor="middle" '
            f'xml:space="preserve" font-family="{FONT_MONO}" font-size="11.2" '
            f'font-weight="700" fill="url(#accent-{uid})">{esc(line)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="172" viewBox="0 0 1000 172" role="img" aria-label="SHREE VIGNESH animated ASCII terminal banner">
  <defs>
    {aurora_defs(p, uid)}
    <linearGradient id="scan-{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p['cyan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{p['cyan']}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{p['cyan']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="clip-{uid}">
      <rect x="6" y="6" width="988" height="160" rx="18"/>
    </clipPath>
    <style>
      @keyframes blink-{uid} {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes sweep-{uid} {{ 0% {{ transform: translateX(-340px); }} 100% {{ transform: translateX(1040px); }} }}
      .cursor-{uid} {{ animation: blink-{uid} 1.1s step-end infinite; }}
      .beam-{uid} {{ animation: sweep-{uid} 5.2s ease-in-out infinite; }}
    </style>
  </defs>

  <rect x="6" y="6" width="988" height="160" rx="18" fill="url(#cardBg-{uid})"/>
  <g clip-path="url(#clip-{uid})">
    <rect x="6" y="6" width="988" height="34" fill="{p['card_glass']}"/>
    <line x1="6" y1="40" x2="994" y2="40" stroke="{p['border']}" stroke-width="1"/>
    <circle cx="30" cy="23" r="5.5" fill="#ff5f56"/>
    <circle cx="48" cy="23" r="5.5" fill="#ffbd2e"/>
    <circle cx="66" cy="23" r="5.5" fill="#27c93f"/>
    <text x="500" y="27" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{p['muted']}">shreev1120@github:~$ ./wordmark.sh --name &quot;K. Shree Vignesh&quot;</text>

    {"".join(rows)}
    <rect class="beam-{uid}" x="0" y="42" width="240" height="122" fill="url(#scan-{uid})"/>
  </g>
  <rect x="6" y="6" width="988" height="160" rx="18" fill="none" stroke="url(#accentDiag-{uid})" stroke-width="1.3"/>
  <text x="30" y="154" font-family="{FONT_MONO}" font-size="10.5" fill="{p['dim']}">status: <tspan fill="{p['emerald']}">ready</tspan>  ·  focus: quantum-classical ML, full-stack &amp; IoT</text>
  <rect class="cursor-{uid}" x="422" y="144" width="7" height="12" rx="1" fill="{p['cyan']}"/>
  <text x="970" y="154" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{p['dim']}">vit vellore · m.tech (int.) 2024–2029</text>
</svg>
"""


# ---------------------------------------------------------------------------
# 3. Highlights ("In the current cut")
# ---------------------------------------------------------------------------
def build_highlights(mode: str) -> str:
    p = palette(mode)
    uid = f"hl-{mode}"
    cards = [
        {
            "tag": "PUBLISHED PATENT · TRL 4",
            "title": "Hybrid QML Zero-Day IDS",
            "line1": "Qiskit 4-qubit + PyTorch autoencoder",
            "line2": "fused via 15-D MLP arbiter (NSL-KDD).",
            "metric": "0.892 AUC · 92.1% Prec.",
            "foot": "IPO App No. 202641115414 · Oct 2026",
            "color": p["cyan"],
        },
        {
            "tag": "QUANTUM & AI PRODUCTS",
            "title": "QFallback & Nikora PWA",
            "line1": "Classical surrogate fallback for VQE",
            "line2": "& EN/TA/HI MSME accounting AI.",
            "metric": "~2.77x Speedup · Ed25519",
            "foot": "Active research & live production",
            "color": p["teal"],
        },
        {
            "tag": "SYSTEMS & EMBEDDED IOT",
            "title": "WindIoT & PatGuard CLI",
            "line1": "Sensor-less ESP32 turbine controller",
            "line2": "& Java 21 GoF AST static analyser.",
            "metric": "10ms Probe · 0.982 F1",
            "foot": "Bridging hardware, ASTs & cloud",
            "color": p["indigo"],
        },
    ]

    card_svgs = []
    for i, c in enumerate(cards):
        cx = 24 + i * 324
        card_svgs.append(
            f"""
  <g class="card-{i}-{uid}">
    <rect x="{cx}" y="48" width="304" height="156" rx="16" fill="{p['card_glass']}" stroke="{p['border_glow']}" stroke-opacity="0.7" stroke-width="1.2"/>
    <rect x="{cx}" y="48" width="304" height="4" rx="2" fill="{c['color']}"/>
    <text x="{cx + 20}" y="76" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{c['color']}">{esc(c['tag'])}</text>
    <text x="{cx + 20}" y="106" font-family="{FONT_SANS}" font-size="18.5" font-weight="800" fill="{p['text']}">{esc(c['title'])}</text>
    <text x="{cx + 20}" y="130" font-family="{FONT_SANS}" font-size="12.5" fill="{p['muted']}">{esc(c['line1'])}</text>
    <text x="{cx + 20}" y="148" font-family="{FONT_SANS}" font-size="12.5" fill="{p['muted']}">{esc(c['line2'])}</text>
    <rect x="{cx + 20}" y="160" width="184" height="22" rx="11" fill="{p['pill_bg']}" stroke="{c['color']}" stroke-opacity="0.45" stroke-width="0.9"/>
    <text x="{cx + 112}" y="175" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" fill="{c['color']}">{esc(c['metric'])}</text>
    <text x="{cx + 20}" y="196" font-family="{FONT_MONO}" font-size="9.5" fill="{p['dim']}">{esc(c['foot'])}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="224" viewBox="0 0 1000 224" role="img" aria-label="Current highlights">
  <defs>
    {aurora_defs(p, uid)}
    <style>
      @keyframes floatSoft-{uid} {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-3px); }} }}
      .card-0-{uid} {{ animation: floatSoft-{uid} 5.2s ease-in-out infinite; }}
      .card-1-{uid} {{ animation: floatSoft-{uid} 5.8s ease-in-out 0.6s infinite; }}
      .card-2-{uid} {{ animation: floatSoft-{uid} 6.4s ease-in-out 1.2s infinite; }}
    </style>
  </defs>
  <rect x="6" y="6" width="988" height="212" rx="20" fill="url(#cardBg-{uid})" stroke="url(#accentDiag-{uid})" stroke-width="1.2"/>
  <text x="26" y="33" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="2" fill="{p['cyan']}">HIGHLIGHTS · CURRENT CUT</text>
  <text x="974" y="33" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{p['dim']}">03 FEATURED TRACKS</text>
  {"".join(card_svgs)}
</svg>
"""


# ---------------------------------------------------------------------------
# 4. Production Palette / Tech Stack Bars
# ---------------------------------------------------------------------------
def build_stack(mode: str) -> str:
    p = palette(mode)
    uid = f"stk-{mode}"
    bars = [
        ("Python · PyTorch · FastAPI · Qiskit", 94, "AI / QML", p["cyan"]),
        ("TypeScript · React 19 · Node.js · Express", 90, "Full-Stack", p["teal"]),
        ("C / C++ · ESP32 · Arduino · Web Serial", 86, "IoT / HW", p["indigo"]),
        ("Java 21 · JavaParser AST · Maven", 84, "Analysis", p["violet"]),
        ("Kubernetes (Kind) · Docker · PostgreSQL", 78, "Cloud / Ops", p["emerald"]),
        ("MongoDB · MySQL · PHP · SHA-256 / Ed25519", 74, "Data / Sec", p["amber"]),
    ]

    bar_svgs = []
    for i, (label, pct, tag, col) in enumerate(bars):
        y = 74 + i * 36
        max_w = 500
        fill_w = max_w * pct / 100
        bar_svgs.append(
            f"""
  <text x="30" y="{y + 13}" font-family="{FONT_SANS}" font-size="13" font-weight="600" fill="{p['text_soft']}">{esc(label)}</text>
  <rect x="348" y="{y}" width="{max_w}" height="18" rx="9" fill="{p['bar_bg']}"/>
  <rect x="348" y="{y}" width="{fill_w:.1f}" height="18" rx="9" fill="{col}" fill-opacity="0.9">
    <animate attributeName="fill-opacity" values="0.72;0.98;0.72" dur="{2.8 + i * 0.25:.2f}s" repeatCount="indefinite"/>
  </rect>
  <text x="862" y="{y + 13.5}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{col}">{pct}%</text>
  <text x="970" y="{y + 13.5}" text-anchor="end" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" fill="{p['dim']}">{esc(tag)}</text>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="306" viewBox="0 0 1000 306" role="img" aria-label="Production palette and technology stack">
  <defs>{aurora_defs(p, uid)}</defs>
  <rect x="6" y="6" width="988" height="294" rx="20" fill="url(#cardBg-{uid})" stroke="url(#accentDiag-{uid})" stroke-width="1.2"/>
  <rect x="6" y="6" width="988" height="44" rx="20" fill="{p['card_glass']}"/>
  <rect x="6" y="34" width="988" height="16" fill="{p['card_glass']}"/>
  <line x1="6" y1="50" x2="994" y2="50" stroke="{p['border']}" stroke-width="1"/>
  <text x="30" y="34" font-family="{FONT_SANS}" font-size="15.5" font-weight="800" fill="{p['text']}">Engineering Stack</text>
  <text x="172" y="34" font-family="{FONT_MONO}" font-size="11" fill="{p['muted']}">·  Portfolio &amp; project-weighted capabilities</text>
  <text x="970" y="33" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{p['cyan']}">&gt; stack.scan</text>
  {"".join(bar_svgs)}
  <line x1="30" y1="286" x2="970" y2="286" stroke="{p['border']}" stroke-opacity="0.5" stroke-width="0.8"/>
</svg>
"""


# ---------------------------------------------------------------------------
# 5. Featured Reel ("PROJECTS.LIST")
# ---------------------------------------------------------------------------
def ring_arc(cx: float, cy: float, r: float, pct: float, color: str, bg: str) -> str:
    circ = 2 * math.pi * r
    dash = circ * pct / 100
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{bg}" stroke-width="3.2"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="3.2" '
        f'stroke-linecap="round" stroke-dasharray="{dash:.1f} {circ:.1f}" '
        f'transform="rotate(-90 {cx} {cy})"/>'
    )


def build_reel(mode: str) -> str:
    p = palette(mode)
    uid = f"reel-{mode}"
    projects = [
        ("zero-day-attack-detection  (IDS)", "Qiskit · PyTorch · React", "0.892 ROC-AUC", "PATENT", 96, p["cyan"]),
        ("vernacular  (Nikora MSME PWA)", "FastAPI · Gemini · OCR", "EN / TA / HI", "LIVE", 92, p["teal"]),
        ("windiot", "ESP32 · Web Serial · React", "10 ms Probe", "IOT", 88, p["indigo"]),
        ("patguard", "Java 21 · JavaParser AST", "0.982 Dev F1", "CLI", 94, p["violet"]),
        ("surrgoatemodel  (QFallback)", "Qiskit 2.x · Aer · Pydantic", "2.77x Speedup", "QUANTUM", 90, p["emerald"]),
        ("ffcs  (VIT FFCS Agent)", "React · Express · MongoDB", "0% Clash Rate", "LIVE", 95, p["amber"]),
    ]

    rows = []
    for i, (name, stack, metric, badge, score, col) in enumerate(projects):
        col_i = i % 2
        row_i = i // 2
        rx = 26 + col_i * 484
        ry = 68 + row_i * 80
        rows.append(
            f"""
  <g>
    <rect x="{rx}" y="{ry}" width="464" height="66" rx="14" fill="{p['card_glass']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="{rx}" y="{ry + 12}" width="3.5" height="42" rx="2" fill="{col}"/>
    <text x="{rx + 18}" y="{ry + 28}" font-family="{FONT_MONO}" font-size="11.6" font-weight="700" fill="{p['text']}">{esc(name)}</text>
    <text x="{rx + 18}" y="{ry + 48}" font-family="{FONT_SANS}" font-size="11.3" fill="{p['muted']}">{esc(stack)}</text>
    <rect x="{rx + 284}" y="{ry + 14}" width="66" height="19" rx="9.5" fill="{p['pill_bg']}" stroke="{col}" stroke-opacity="0.55" stroke-width="0.9"/>
    <text x="{rx + 317}" y="{ry + 27}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="800" fill="{col}">{esc(badge)}</text>
    <text x="{rx + 350}" y="{ry + 50}" text-anchor="end" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" fill="{p['text_soft']}">{esc(metric)}</text>
    {ring_arc(rx + 422, ry + 33, 18, score, col, p['bar_bg'])}
    <text x="{rx + 422}" y="{ry + 37}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" fill="{p['text']}">{score}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="320" viewBox="0 0 1000 320" role="img" aria-label="Featured projects reel">
  <defs>{aurora_defs(p, uid)}</defs>
  <rect x="6" y="6" width="988" height="308" rx="20" fill="url(#cardBg-{uid})" stroke="url(#accentDiag-{uid})" stroke-width="1.2"/>
  <rect x="6" y="6" width="988" height="44" rx="20" fill="{p['card_glass']}"/>
  <rect x="6" y="34" width="988" height="16" fill="{p['card_glass']}"/>
  <line x1="6" y1="50" x2="994" y2="50" stroke="{p['border']}" stroke-width="1"/>
  <text x="30" y="34" font-family="{FONT_MONO}" font-size="12.5" font-weight="800" letter-spacing="1.2" fill="{p['cyan']}">PROJECTS.LIST</text>
  <text x="158" y="34" font-family="{FONT_MONO}" font-size="11" fill="{p['dim']}">./projects.sh --featured (6 of 11 case studies)</text>
  <text x="970" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{p['muted']}">11 SHIPPED</text>
  {"".join(rows)}
</svg>
"""


# ---------------------------------------------------------------------------
# 6. Academic GPA Trend Card (from Portfolio)
# ---------------------------------------------------------------------------
def build_academics(mode: str) -> str:
    p = palette(mode)
    uid = f"acad-{mode}"
    sems = [
        ("Fall '24", 9.33),
        ("Win '25", 9.00),
        ("Fall '25", 9.27),
        ("Win '26", 9.53),
        ("Fall '26", 9.33),
    ]
    # Chart area x: 52..540, y: 74..166 (scale 8.8..9.7)
    pts = []
    nodes = []
    for i, (lbl, gpa) in enumerate(sems):
        x = 80 + i * 110
        y = 162 - (gpa - 8.8) / 0.9 * 82
        pts.append(f"{x:.1f},{y:.1f}")
        nodes.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{p["card"]}" stroke="{p["cyan"]}" stroke-width="2.5"/>'
        )
        nodes.append(
            f'<text x="{x:.1f}" y="{y - 12:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{p["text"]}">{gpa:.2f}</text>'
        )
        nodes.append(
            f'<text x="{x:.1f}" y="182" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" fill="{p["muted"]}">{lbl}</text>'
        )

    area_pts = f"80,166 " + " ".join(pts) + " 520,166"

    grades = [("S Grade", 48, p["cyan"]), ("A Grade", 66.5, p["teal"]), ("B Grade", 11, p["indigo"])]
    grade_svgs = []
    for i, (gl, cr, col) in enumerate(grades):
        gy = 80 + i * 33
        gw = cr / 70 * 240
        grade_svgs.append(
            f'<text x="610" y="{gy + 12}" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{p["text_soft"]}">{gl}</text>'
            f'<rect x="682" y="{gy}" width="240" height="15" rx="7.5" fill="{p["bar_bg"]}"/>'
            f'<rect x="682" y="{gy}" width="{gw:.1f}" height="15" rx="7.5" fill="{col}"/>'
            f'<text x="932" y="{gy + 12}" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{col}">{cr:g}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="206" viewBox="0 0 1000 206" role="img" aria-label="Academic GPA trend and grade credits">
  <defs>
    {aurora_defs(p, uid)}
    <linearGradient id="area-{uid}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{p['cyan']}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{p['cyan']}" stop-opacity="0.02"/>
    </linearGradient>
  </defs>
  <rect x="6" y="6" width="988" height="194" rx="20" fill="url(#cardBg-{uid})" stroke="url(#accentDiag-{uid})" stroke-width="1.2"/>
  <text x="30" y="34" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.8" fill="{p['cyan']}">ACADEMIC TRAJECTORY · VIT VELLORE</text>
  <text x="30" y="54" font-family="{FONT_SANS}" font-size="13.5" font-weight="700" fill="{p['text']}">CGPA 9.30 <tspan font-family="{FONT_MONO}" font-size="11" font-weight="500" fill="{p['muted']}">(Peak 9.53 · M.Tech Integrated SWE · 2024–2029)</tspan></text>

  <!-- Gridlines -->
  <line x1="56" y1="90" x2="544" y2="90" stroke="{p['border']}" stroke-dasharray="3 4" stroke-width="0.8"/>
  <line x1="56" y1="128" x2="544" y2="128" stroke="{p['border']}" stroke-dasharray="3 4" stroke-width="0.8"/>
  <line x1="56" y1="166" x2="544" y2="166" stroke="{p['border']}" stroke-width="1"/>
  <polygon points="{area_pts}" fill="url(#area-{uid})"/>
  <polyline points="{" ".join(pts)}" fill="none" stroke="url(#accent-{uid})" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  {"".join(nodes)}

  <line x1="578" y1="30" x2="578" y2="176" stroke="{p['border']}" stroke-width="1" stroke-dasharray="4 4"/>
  <text x="610" y="42" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.6" fill="{p['teal']}">CREDITS BY GRADE · 125.5 TOTAL</text>
  {"".join(grade_svgs)}
  <text x="610" y="182" font-family="{FONT_MONO}" font-size="10" fill="{p['dim']}">CBSE 12th: 91.6% (2024) · CBSE 10th: 89.8% (2022)</text>
</svg>
"""


# ---------------------------------------------------------------------------
# 7. Animated Chess Replay SVG ("Play the next move")
# ---------------------------------------------------------------------------
def build_chess(mode: str) -> str:
    p = palette(mode)
    uid = f"ch-{mode}"
    sq = 44
    ox, oy = 84, 58

    # Classic crisp geometric chess glyphs rendered safely across platforms
    squares = []
    for r in range(8):
        for c in range(8):
            fill = p["sq_light"] if (r + c) % 2 == 0 else p["sq_dark"]
            squares.append(f'<rect x="{ox + c * sq}" y="{oy + r * sq}" width="{sq}" height="{sq}" fill="{fill}"/>')

    labels = []
    for i, f in enumerate("abcdefgh"):
        labels.append(
            f'<text x="{ox + i * sq + sq / 2}" y="{oy + 8 * sq + 18}" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="11" fill="{p["dim"]}">{f}</text>'
        )
    for i in range(8):
        labels.append(
            f'<text x="{ox - 16}" y="{oy + i * sq + sq / 2 + 4}" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="11" fill="{p["dim"]}">{8 - i}</text>'
        )

    def pos(file_idx: int, rank_idx: int) -> tuple[float, float]:
        # rank_idx: 0 = rank 8 (top), 7 = rank 1 (bottom)
        return ox + file_idx * sq + sq / 2, oy + rank_idx * sq + sq / 2 + 10

    def piece(glyph: str, color: str, stroke: str, file_idx: int, rank_idx: int, anim: str = "") -> str:
        x, y = pos(file_idx, rank_idx)
        return (
            f'<g {anim}>'
            f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="29" '
            f'font-family="Apple Symbols,Segoe UI Symbol,DejaVu Sans,serif" '
            f'fill="{color}" stroke="{stroke}" stroke-width="0.9">{glyph}</text>'
            f'</g>'
        )

    # Build static back ranks + pawns with animated key pieces
    pieces = []
    # White back rank (rank 1 = idx 7)
    back_w = [("♖", 0), ("♘", 1), ("♗", 2), ("♕", 3), ("♔", 4), ("♗", 5), ("♘", 6), ("♖", 7)]
    for g, c in back_w:
        if c == 6:  # Nf3 (g1 -> f3)
            pieces.append(
                f'<g><animateTransform attributeName="transform" type="translate" '
                f'values="0 0; 0 0; {-sq} {-2*sq}; {-sq} {-2*sq}; 0 0" '
                f'keyTimes="0; 0.28; 0.36; 0.92; 1" dur="10s" repeatCount="indefinite"/>'
                f'<text x="{pos(c,7)[0]:.1f}" y="{pos(c,7)[1]:.1f}" text-anchor="middle" font-size="29" font-family="Apple Symbols,Segoe UI Symbol,DejaVu Sans,serif" fill="{p["piece_w"]}" stroke="{p["piece_w_stroke"]}" stroke-width="0.9">{g}</text></g>'
            )
        elif c == 5:  # Bc4 (f1 -> c4)
            pieces.append(
                f'<g><animateTransform attributeName="transform" type="translate" '
                f'values="0 0; 0 0; {-3*sq} {-3*sq}; {-3*sq} {-3*sq}; 0 0" '
                f'keyTimes="0; 0.56; 0.65; 0.92; 1" dur="10s" repeatCount="indefinite"/>'
                f'<text x="{pos(c,7)[0]:.1f}" y="{pos(c,7)[1]:.1f}" text-anchor="middle" font-size="29" font-family="Apple Symbols,Segoe UI Symbol,DejaVu Sans,serif" fill="{p["piece_w"]}" stroke="{p["piece_w_stroke"]}" stroke-width="0.9">{g}</text></g>'
            )
        else:
            pieces.append(piece(g, p["piece_w"], p["piece_w_stroke"], c, 7))

    # White pawns (rank 2 = idx 6)
    for c in range(8):
        if c == 4:  # e2 -> e4
            pieces.append(
                f'<g><animateTransform attributeName="transform" type="translate" '
                f'values="0 0; 0 0; 0 {-2*sq}; 0 {-2*sq}; 0 0" '
                f'keyTimes="0; 0.04; 0.12; 0.92; 1" dur="10s" repeatCount="indefinite"/>'
                f'<text x="{pos(c,6)[0]:.1f}" y="{pos(c,6)[1]:.1f}" text-anchor="middle" font-size="28" font-family="Apple Symbols,Segoe UI Symbol,DejaVu Sans,serif" fill="{p["piece_w"]}" stroke="{p["piece_w_stroke"]}" stroke-width="0.9">♙</text></g>'
            )
        else:
            pieces.append(piece("♙", p["piece_w"], p["piece_w_stroke"], c, 6))

    # Black back rank (rank 8 = idx 0)
    back_b = [("♜", 0), ("♞", 1), ("♝", 2), ("♛", 3), ("♚", 4), ("♝", 5), ("♞", 6), ("♜", 7)]
    for g, c in back_b:
        if c == 1:  # Nc6 (b8 -> c6)
            pieces.append(
                f'<g><animateTransform attributeName="transform" type="translate" '
                f'values="0 0; 0 0; {sq} {2*sq}; {sq} {2*sq}; 0 0" '
                f'keyTimes="0; 0.42; 0.50; 0.92; 1" dur="10s" repeatCount="indefinite"/>'
                f'<text x="{pos(c,0)[0]:.1f}" y="{pos(c,0)[1]:.1f}" text-anchor="middle" font-size="29" font-family="Apple Symbols,Segoe UI Symbol,DejaVu Sans,serif" fill="{p["piece_b"]}" stroke="{p["piece_b_stroke"]}" stroke-width="0.9">{g}</text></g>'
            )
        elif c == 5:  # Bc5 (f8 -> c5)
            pieces.append(
                f'<g><animateTransform attributeName="transform" type="translate" '
                f'values="0 0; 0 0; {-3*sq} {3*sq}; {-3*sq} {3*sq}; 0 0" '
                f'keyTimes="0; 0.70; 0.78; 0.92; 1" dur="10s" repeatCount="indefinite"/>'
                f'<text x="{pos(c,0)[0]:.1f}" y="{pos(c,0)[1]:.1f}" text-anchor="middle" font-size="29" font-family="Apple Symbols,Segoe UI Symbol,DejaVu Sans,serif" fill="{p["piece_b"]}" stroke="{p["piece_b_stroke"]}" stroke-width="0.9">{g}</text></g>'
            )
        else:
            pieces.append(piece(g, p["piece_b"], p["piece_b_stroke"], c, 0))

    # Black pawns (rank 7 = idx 1)
    for c in range(8):
        if c == 4:  # e7 -> e5
            pieces.append(
                f'<g><animateTransform attributeName="transform" type="translate" '
                f'values="0 0; 0 0; 0 {2*sq}; 0 {2*sq}; 0 0" '
                f'keyTimes="0; 0.16; 0.24; 0.92; 1" dur="10s" repeatCount="indefinite"/>'
                f'<text x="{pos(c,1)[0]:.1f}" y="{pos(c,1)[1]:.1f}" text-anchor="middle" font-size="28" font-family="Apple Symbols,Segoe UI Symbol,DejaVu Sans,serif" fill="{p["piece_b"]}" stroke="{p["piece_b_stroke"]}" stroke-width="0.9">♟</text></g>'
            )
        else:
            pieces.append(piece("♟", p["piece_b"], p["piece_b_stroke"], c, 1))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="520" height="476" viewBox="0 0 520 476" role="img" aria-label="Animated aurora chess opening replay">
  <defs>{aurora_defs(p, uid)}</defs>
  <rect x="6" y="6" width="508" height="464" rx="20" fill="url(#cardBg-{uid})" stroke="url(#accentDiag-{uid})" stroke-width="1.3"/>
  <text x="28" y="34" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.6" fill="{p['cyan']}">ITALIAN GAME · REPLAY</text>
  <text x="492" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{p['muted']}">1.e4 e5 2.Nf3 Nc6 3.Bc4 Bc5</text>
  <rect x="{ox - 2}" y="{oy - 2}" width="{8 * sq + 4}" height="{8 * sq + 4}" rx="6" fill="none" stroke="url(#accent-{uid})" stroke-width="1.5"/>
  {"".join(squares)}
  {"".join(pieces)}
  {"".join(labels)}
  <text x="260" y="456" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" fill="{p['dim']}">Strategy, constraint solving &amp; calm execution</text>
</svg>
"""


# ---------------------------------------------------------------------------
# 8. Closing Contact Pill Card
# ---------------------------------------------------------------------------
def build_social(mode: str) -> str:
    p = palette(mode)
    uid = f"soc-{mode}"
    items = [
        ("GITHUB", "@shreev1120", p["cyan"]),
        ("PORTFOLIO", "shree-portfolio", p["teal"]),
        ("LINKEDIN", "Shree Vignesh K", p["indigo"]),
        ("EMAIL", "shreevigneshk00", p["violet"]),
    ]
    pills = []
    for i, (k, v, col) in enumerate(items):
        px = 26 + i * 241
        pills.append(
            f'<rect x="{px}" y="22" width="225" height="68" rx="15" fill="{p["card_glass"]}" stroke="{col}" stroke-opacity="0.55" stroke-width="1.2"/>'
            f'<circle cx="{px + 22}" cy="56" r="5" fill="{col}"/>'
            f'<text x="{px + 38}" y="47" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{col}">{k}</text>'
            f'<text x="{px + 38}" y="70" font-family="{FONT_SANS}" font-size="14" font-weight="700" fill="{p["text"]}">{esc(v)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="112" viewBox="0 0 1000 112" role="img" aria-label="Contact links card">
  <defs>{aurora_defs(p, uid)}</defs>
  <rect x="6" y="6" width="988" height="100" rx="20" fill="url(#cardBg-{uid})" stroke="url(#accentDiag-{uid})" stroke-width="1.2"/>
  {"".join(pills)}
</svg>
"""


BUILDERS = {
    "hero": build_hero,
    "wordmark": build_wordmark,
    "highlights": build_highlights,
    "stack": build_stack,
    "reel": build_reel,
    "academics": build_academics,
    "chess": build_chess,
    "social": build_social,
}


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for name, fn in BUILDERS.items():
        for mode in ("dark", "light"):
            out = ASSETS / f"{name}-{mode}.svg"
            out.write_text(fn(mode), encoding="utf-8")
            print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
