#!/usr/bin/env python3
"""Generate self-hosted SVG cards for the GitHub profile README.

Data refreshed from GitHub API on 2026-12-09.
Run this script again whenever the numbers need updating.
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#0d1117", "border": "#30363d", "title": "#e6edf3",
        "text": "#c9d1d9", "muted": "#8b949e", "track": "#21262d",
    },
    "light": {
        "bg": "#ffffff", "border": "#d0d7de", "title": "#1f2328",
        "text": "#1f2328", "muted": "#656d76", "track": "#eaeef2",
    },
}

STATS = [
    ("Total Stars Earned", "41", "#e3b341"),
    ("Repositories", "9", "#7c8cff"),
    ("Followers", "3", "#45d0c8"),
    ("Total Forks", "6", "#a371f7"),
]

LANGS = [
    ("Kotlin", 82.7, "#A97BFF"),
    ("Java", 10.9, "#E76F00"),
    ("Rust", 3.5, "#DEA584"),
    ("Python", 1.7, "#3572A5"),
    ("JavaScript", 0.3, "#f1e05a"),
    ("HTML", 0.2, "#e34c26"),
    ("C++", 0.2, "#f34b7d"),
    ("Shell", 0.2, "#89e051"),
]

FONT = "'Segoe UI', 'Microsoft YaHei', Helvetica, Arial, sans-serif"


def frame(t, title, subtitle, height=250):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="440" height="{height}" viewBox="0 0 440 {height}" role="img" aria-label="{title}">',
        f'<rect x="1" y="1" width="438" height="{height-2}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'<text x="24" y="40" font-family="{FONT}" font-size="17" font-weight="700" fill="{t["title"]}">{title}</text>',
        f'<text x="24" y="62" font-family="{FONT}" font-size="11" fill="{t["muted"]}">{subtitle}</text>',
        f'<line x1="24" y1="78" x2="416" y2="78" stroke="{t["border"]}"/>',
    ]


def stats_card(theme):
    t = THEMES[theme]
    lines = frame(t, "lovkem1's GitHub stats", "GitHub public data · 2026-12-09")
    for i, (label, value, color) in enumerate(STATS):
        y = 110 + i * 36
        lines += [
            f'<rect x="24" y="{y-11}" width="4" height="16" rx="2" fill="{color}"/>',
            f'<text x="40" y="{y+2}" font-family="{FONT}" font-size="13" fill="{t["text"]}">{label}</text>',
            f'<text x="416" y="{y+2}" text-anchor="end" font-family="{FONT}" font-size="15" font-weight="700" fill="{t["title"]}">{value}</text>',
        ]
    lines.append('</svg>')
    return "\n".join(lines)


def langs_card(theme):
    t = THEMES[theme]
    lines = frame(t, "Most Used Languages", "Top languages by bytes")
    for i, (name, pct, color) in enumerate(LANGS):
        y = 100 + i * 18
        width = max(3, 220 * pct / 100)
        lines += [
            f'<text x="24" y="{y}" font-family="{FONT}" font-size="11" fill="{t["text"]}">{name}</text>',
            f'<text x="416" y="{y}" text-anchor="end" font-family="{FONT}" font-size="11" fill="{t["muted"]}">{pct}%</text>',
            f'<rect x="110" y="{y-8}" width="220" height="8" rx="4" fill="{t["track"]}"/>',
            f'<rect x="110" y="{y-8}" width="{width:.1f}" height="8" rx="4" fill="{color}"/>',
        ]
    lines.append('</svg>')
    return "\n".join(lines)


def trophies_card(theme):
    t = THEMES[theme]
    lines = frame(t, "Milestones", "A few numbers worth keeping", 130)
    items = [("★", "41 Stars", "#e3b341"), ("◆", "9 Repos", "#7c8cff"),
             ("●", "3 Followers", "#45d0c8"), ("▲", "Since 2023", "#a371f7")]
    for i, (symbol, label, color) in enumerate(items):
        x = 24 + i * 101
        lines += [
            f'<rect x="{x}" y="96" width="92" height="66" rx="8" fill="{t["track"]}" stroke="{t["border"]}"/>',
            f'<text x="{x+46}" y="124" text-anchor="middle" font-family="{FONT}" font-size="20" fill="{color}">{symbol}</text>',
            f'<text x="{x+46}" y="145" text-anchor="middle" font-family="{FONT}" font-size="10" fill="{t["text"]}">{label}</text>',
        ]
    lines.append('</svg>')
    return "\n".join(lines)


for theme in ("dark", "light"):
    (OUT / f"stats-{theme}.svg").write_text(stats_card(theme), encoding="utf-8")
    (OUT / f"langs-{theme}.svg").write_text(langs_card(theme), encoding="utf-8")
    (OUT / f"trophies-{theme}.svg").write_text(trophies_card(theme), encoding="utf-8")

print(f"Generated 6 SVGs in {OUT}")
