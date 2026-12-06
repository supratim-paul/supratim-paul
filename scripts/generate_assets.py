import base64
import html
import json
import os
import re
import urllib.request
from datetime import date, datetime

USER = os.environ.get("GH_USER", "supratim-paul")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")
FONT_DIR = os.path.join(HERE, "fonts")
os.makedirs(OUT, exist_ok=True)

# Palette: olive and white, flat fills only (no background gradients).
WHITE = "#FFFFFF"
SURFACE = "#F4F7EC"
BORDER = "#D5DDBF"
INK = "#3F4F1F"
BODY = "#4A5A2A"
MUTED = "#5F6B4A"
DEEP = "#556B2F"
OLIVE = "#6B8E23"
WORD_MUTED = "#C5CABC"  # INK at 30 percent over white
LEVELS = ["#E8EDD9", "#C5D6A0", "#9DB95F", "#6B8E23", "#3F4F1F"]

# Metrics of Manrope used to place baselines inside Tailwind line boxes.
ASC, DESC = 1.066, 0.3

# Named text styles. Sizes come from the Tailwind type scale only.
BASE_CSS = (
    'text{font-family:"Manrope","Geist",system-ui,sans-serif;font-style:normal;font-synthesis:none}'
    ".heading-1{font-size:60px;font-weight:600}"
    ".heading-3{font-size:36px;font-weight:600}"
    ".heading-4{font-size:30px;font-weight:600}"
    ".heading-5{font-size:24px;font-weight:600}"
    ".title-2{font-size:18px;font-weight:500}"
    ".body-2{font-size:16px;font-weight:500}"
    ".body-5{font-size:14px;font-weight:500}"
    ".button-md{font-size:16px;font-weight:600}"
    ".caption-3{font-size:12px;font-weight:600}"
    ".caption-4{font-size:12px;font-weight:500}"
)


def get(url, api=False):
    headers = {"User-Agent": "profile-assets"}
    if api and TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        return r.read().decode("utf-8")


def contributions():
    page = get(f"https://github.com/users/{USER}/contributions")
    cells = re.findall(
        r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*?id="(contribution-day-component-\d+-\d+)"[^>]*?data-level="(\d)"',
        page,
    )
    tips = dict(
        re.findall(r'for="(contribution-day-component-\d+-\d+)"[^>]*>\s*(No|\d+) contributions?', page)
    )
    days = []
    for d, cid, lvl in cells:
        n = tips.get(cid, "0")
        days.append((datetime.strptime(d, "%Y-%m-%d").date(), 0 if n == "No" else int(n), int(lvl)))
    days.sort()
    return days


def profile():
    try:
        u = json.loads(get(f"https://api.github.com/users/{USER}", api=True))
        repos = json.loads(get(f"https://api.github.com/users/{USER}/repos?per_page=100", api=True))
        return u["public_repos"], u["followers"], sum(r["stargazers_count"] for r in repos)
    except Exception:
        return 5, 0, 5


def streaks(days):
    today = date.today()
    counted = [(d, n) for d, n, _ in days if d <= today]
    longest = run = 0
    for _, n in counted:
        run = run + 1 if n > 0 else 0
        longest = max(longest, run)
    cur = 0
    for i in range(len(counted) - 1, -1, -1):
        if counted[i][1] > 0:
            cur += 1
        elif i == len(counted) - 1:
            continue
        else:
            break
    return cur, longest


def fonts_css():
    out = []
    for weight in (500, 600):
        with open(os.path.join(FONT_DIR, f"manrope-{weight}.woff2"), "rb") as f:
            data = base64.b64encode(f.read()).decode()
        out.append(
            f'@font-face{{font-family:"Manrope";font-weight:{weight};font-style:normal;'
            f'src:url(data:font/woff2;base64,{data}) format("woff2")}}'
        )
    return "".join(out)


def base(top, size, line_height):
    """Baseline y for text of a given size inside a line box that starts at top."""
    return round(top + (line_height - (ASC + DESC) * size) / 2 + ASC * size, 1)


def svg(w, h, label, body, css="", defs=""):
    label = html.escape(label)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{label}">\n<title>{label}</title>\n'
        f"<defs>{defs}</defs>\n<style>{fonts_css()}{BASE_CSS}{css}</style>\n{body}\n</svg>\n"
    )


def card(w, h):
    # Full border all the way around. Outer radius is rounded-2xl (16px).
    return f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="{WHITE}" stroke="{BORDER}"/>'


def button(x, y, w=140):
    # Button-md: 8px vertical and 12px horizontal padding, rounded-lg (8px).
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="8" fill="{DEEP}"/>'
        f'<text class="button-md" x="{x + w / 2}" y="{base(y + 8, 16, 24)}" text-anchor="middle" fill="{WHITE}">Email Supratim</text>'
    )


def hero_svg():
    w, pad = 832, 64
    h = 528
    lines = ["Full stack apps", "built secure,", "shipped live."]
    sub = [
        "I am Supratim Paul, a software developer from Siliguri.",
        "I build real time collaboration, security tooling and IoT products",
        "with Node.js, React, FastAPI and PostgreSQL.",
    ]
    defs = (
        f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="{pad}" y1="0" x2="{pad + 680}" y2="0">'
        f'<stop offset="0" stop-color="{INK}"/><stop offset="1" stop-color="{OLIVE}"/></linearGradient>'
    )
    b = [card(w, h)]
    b.append(
        f'<text class="caption-3" x="{pad}" y="{base(64, 12, 16)}" fill="{DEEP}">'
        "Supratim Paul, software developer in Siliguri, India</text>"
    )
    for i, line in enumerate(lines):
        b.append(f'<text class="heading-1" x="{pad}" y="{base(104 + i * 60, 60, 60)}" fill="url(#g)">{line}</text>')
    for i, line in enumerate(sub):
        b.append(f'<text class="title-2" x="{pad}" y="{base(308 + i * 28, 18, 28)}" fill="{BODY}">{line}</text>')
    b.append(button(pad, 424))
    b.append(
        f'<text class="body-5" x="{pad + 140 + 16}" y="{base(434, 14, 20)}" fill="{MUTED}">'
        "3 live demos you can open today</text>"
    )
    return svg(w, h, "Full stack apps built secure, shipped live. Supratim Paul, software developer.", "\n".join(b), defs=defs)


def tagline_svg():
    w, pad = 832, 64
    lines = [["Secure", "by", "default."], ["Reliable", "by", "design."], ["Live", "for", "anyone", "to", "try."]]
    css = (
        f".w{{fill:{WORD_MUTED};animation:reveal 9s cubic-bezier(0.22,1,0.36,1) infinite both}}"
        f"@keyframes reveal{{0%{{fill:{WORD_MUTED}}}8%{{fill:{INK}}}88%{{fill:{INK}}}100%{{fill:{WORD_MUTED}}}}}"
        f"@media (prefers-reduced-motion:reduce){{.w{{animation:none;fill:{INK}}}}}"
    )
    b = [card(w, 64 + 3 * 40 + 64)]
    n = 0
    for i, words in enumerate(lines):
        spans = []
        for j, word in enumerate(words):
            tail = " " if j < len(words) - 1 else ""
            spans.append(f'<tspan class="w" style="animation-delay:{n * 0.2:.1f}s">{word}{tail}</tspan>')
            n += 1
        b.append(
            f'<text class="heading-3" xml:space="preserve" x="{pad}" y="{base(64 + i * 40, 36, 40)}">{"".join(spans)}</text>'
        )
    return svg(w, 248, "Secure by default. Reliable by design. Live for anyone to try.", "\n".join(b), css=css)


def cta_svg():
    w, h, pad = 832, 228, 48
    b = [
        card(w, h),
        f'<text class="heading-4" x="{pad}" y="{base(48, 30, 36)}" fill="{INK}">Open to internships and freelance work</text>',
        f'<text class="body-2" x="{pad}" y="{base(92, 16, 24)}" fill="{BODY}">'
        "Full stack and backend roles, from a short internship to a freelance build.</text>",
        button(pad, 140),
    ]
    return svg(w, h, "Open to internships and freelance work. Email Supratim.", "\n".join(b))


def activity_svg(days):
    w, cell, gap = 828, 12, 2
    pitch = cell + gap
    first = days[0][0]
    offset = (first.weekday() + 1) % 7
    weeks = (len(days) + offset + 6) // 7
    left = (w - (weeks * pitch - gap)) // 2
    month_top, grid_top = 52, 72
    h = grid_top + 7 * pitch - gap + 12 + 16 + 12
    total = sum(n for _, n, _ in days)
    b = [
        card(w, h),
        f'<text class="title-2" x="12" y="{base(12, 18, 28)}" fill="{INK}">{total} contributions in the last year</text>',
    ]
    for i, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        b.append(
            f'<text class="caption-4" x="12" y="{base(grid_top + i * pitch - 2, 12, 16)}" fill="{MUTED}">{label}</text>'
        )
    last_month, last_x = None, -100
    for i, (d, n, lvl) in enumerate(days):
        idx = i + offset
        col, row = idx // 7, idx % 7
        x, y = left + col * pitch, grid_top + row * pitch
        if row == 0 and d.month != last_month and x - last_x >= 32:
            b.append(f'<text class="caption-4" x="{x}" y="{base(month_top, 12, 16)}" fill="{MUTED}">{d.strftime("%b")}</text>')
            last_month, last_x = d.month, x
        b.append(
            f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{LEVELS[lvl]}">'
            f"<title>{n} contributions on {d.isoformat()}</title></rect>"
        )
    ly = h - 12 - 16
    squares = 5 * pitch - gap
    more_x = w - 12
    sq_x = more_x - 36 - squares
    b.append(f'<text class="caption-4" x="{more_x}" y="{base(ly, 12, 16)}" text-anchor="end" fill="{MUTED}">More</text>')
    for i, c in enumerate(LEVELS):
        b.append(f'<rect x="{sq_x + i * pitch}" y="{ly + 2}" width="{cell}" height="{cell}" rx="2" fill="{c}"/>')
    b.append(f'<text class="caption-4" x="{sq_x - 8}" y="{base(ly, 12, 16)}" text-anchor="end" fill="{MUTED}">Less</text>')
    return svg(w, h, f"{total} contributions in the last year", "\n".join(b))


def trophies_svg(days):
    repos, followers, stars = profile()
    total = sum(n for _, n, _ in days)
    cur, longest = streaks(days)
    items = [
        ("Contributions", total, "past year"),
        ("Repositories", repos, "public"),
        ("Followers", followers, "on GitHub"),
        ("Stars", stars, "earned"),
        ("Longest streak", longest, "days"),
        ("Current streak", cur, "days"),
    ]
    cw, ch, g, pad = 124, 120, 12, 12
    w = len(items) * cw + (len(items) - 1) * g + 2 * pad
    h = ch + 2 * pad
    b = [card(w, h)]
    for i, (name, val, sub) in enumerate(items):
        x = pad + i * (cw + g)
        cx, cy = x + cw / 2, pad + 16 + 28
        # Inner radius = outer 16 minus the 12px gap = 4px.
        b += [
            f'<rect x="{x + 0.5}" y="{pad + 0.5}" width="{cw - 1}" height="{ch - 1}" rx="4" fill="{SURFACE}" stroke="{BORDER}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="28" fill="none" stroke="{OLIVE}" stroke-width="3"/>',
            f'<text class="heading-5" x="{cx}" y="{base(cy - 16, 24, 32)}" text-anchor="middle" fill="{INK}">{val}</text>',
            f'<text class="caption-3" x="{cx}" y="{base(92, 12, 16)}" text-anchor="middle" fill="{INK}">{name}</text>',
            f'<text class="caption-4" x="{cx}" y="{base(108, 12, 16)}" text-anchor="middle" fill="{MUTED}">{sub}</text>',
        ]
    return svg(w, h, "GitHub profile totals", "\n".join(b))


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


if __name__ == "__main__":
    write("hero.svg", hero_svg())
    write("tagline.svg", tagline_svg())
    write("cta.svg", cta_svg())
    days = contributions()
    write("activity.svg", activity_svg(days))
    write("trophies.svg", trophies_svg(days))
    print("ok", len(days), "days")
