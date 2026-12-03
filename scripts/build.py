"""Generates the profile README assets (hero + section rules) from the mangel14.dev brand tokens.
Text is outlined with the real brand fonts (Big Shoulders, JetBrains Mono), so it renders the same everywhere."""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "assets"))
os.makedirs(OUT, exist_ok=True)

def load(path, axes):
    return instancer.instantiateVariableFont(TTFont(os.path.join(HERE, path)), axes)

DISPLAY = load("bs.ttf", {"wght": 900, "opsz": 72})
MONO = load("jb.ttf", {"wght": 700})
MONO_REG = load("jb.ttf", {"wght": 400})

THEMES = {
    "dark": dict(ground="#0A0B10", ink="#EDEFF5", ink2="#9AA3B5", hair="#2A2E3A", blue="#3D7BFF", accent="#2EE6FF", shadow="#2EE6FF"),
    "light": dict(ground="#E9EAEC", ink="#0B0C10", ink2="#454B57", hair="#C4C7CE", blue="#1D4FBF", accent="#22C3E6", shadow="#0B0C10"),
}

def text(font, s, size, x, y, spacing=0.0):
    """Outlined text: returns (path d, advance width). y is the baseline."""
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    scale = size / font["head"].unitsPerEm
    d, cx = [], x
    for ch in s:
        name = cmap.get(ord(ch))
        if name is None:
            cx += size * 0.3
            continue
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}")
        gs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, cx, y)))
        d.append(pen.getCommands())
        cx += hmtx[name][0] * scale + spacing
    return " ".join(d), cx - x

# Sigil geometry copied from public/brand/symbol-dark.svg (mangel14.dev DESIGN.md "Symbol")
TICKS = ["M105.0 60.0L113.0 60.0", "M98.97 82.5L105.9 86.5", "M82.5 98.97L86.5 105.9", "M60.0 105.0L60.0 113.0",
         "M37.5 98.97L33.5 105.9", "M21.03 82.5L14.1 86.5", "M15.0 60.0L7.0 60.0", "M21.03 37.5L14.1 33.5",
         "M37.5 21.03L33.5 14.1", "M60.0 15.0L60.0 7.0", "M82.5 21.03L86.5 14.1", "M98.97 37.5L105.9 33.5"]

def sigil(color, cls=""):
    # pathLength=1 lets one dash value draw every stroke regardless of its real length
    p = lambda d, w, c: f'<path class="d {c}" pathLength="1" d="{d}" stroke-width="{w}"/>'
    parts = [
        f'<circle class="d r1" pathLength="1" cx="60" cy="60" r="55" stroke-width="5"/>',
        f'<circle class="d r2" pathLength="1" cx="60" cy="60" r="44" stroke-width="2.5"/>',
        *[p(t, 2.5, "tk") for t in TICKS],
        p("M60.0 16.0L98.11 82.0L21.89 82.0Z", 4, "tri"),
        p("M44 82.0V58l16 16 16-16v24.0", 7, "m"),
    ]
    return f'<g fill="none" stroke="{color}" stroke-linecap="square" stroke-linejoin="miter">{"".join(parts)}</g>'

def hero(name, t):
    W, H = 1200, 640
    line1, w1 = text(DISPLAY, "MIGUEL", 190, 64, 262, -2)
    line2, w2 = text(DISPLAY, "BONILLA", 190, 64, 436, -2)
    role, _ = text(MONO, "FULL STACK / AI ENGINEER", 22, 68, 84, 1)
    tag1, _ = text(DISPLAY, "A BUSINESS PROCESS GOES IN.", 44, 66, 538, 1)
    tag2, _ = text(DISPLAY, "A WORKING SYSTEM COMES OUT.", 44, 66, 586, 1)
    dom, dw = text(MONO_REG, "mangel14.dev", 20, 0, 0)
    loc, lw = text(MONO_REG, "BOGOTA / REMOTE / UTC-5", 17, 0, 0, 1)
    css = f"""
    .d{{stroke-dasharray:1;stroke-dashoffset:1;animation:draw 1.1s cubic-bezier(.16,1,.3,1) forwards}}
    .r1{{animation-delay:.05s}} .r2{{animation-delay:.2s}} .tk{{animation-delay:.45s;animation-duration:.5s}}
    .tri{{animation-delay:.55s}} .m{{animation-delay:.85s}}
    .stone{{opacity:0;animation:pop .4s ease-out 1.3s forwards}}
    .copy{{animation:sep .5s cubic-bezier(.16,1,.3,1) 1.3s both}}
    @keyframes draw{{to{{stroke-dashoffset:0}}}}
    @keyframes pop{{to{{opacity:1}}}}
    @keyframes sep{{from{{transform:translate(0,0)}}to{{transform:translate(4px,4px)}}}}
    @media (prefers-reduced-motion:reduce){{.d,.stone,.copy{{animation:none;stroke-dashoffset:0;opacity:1;transform:translate(4px,4px)}}}}
    """
    sx, sy, ss = 790, 110, 340  # sigil box
    k = ss / 130
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Miguel Bonilla. Full Stack and AI Engineer. A business process goes in, a working system comes out.">
<title>Miguel Bonilla</title>
<style>{css}</style>
<rect x="22" y="22" width="{W-30}" height="{H-30}" fill="{t["shadow"]}"/>
<rect x="5" y="5" width="{W-30}" height="{H-30}" fill="{t["ground"]}" stroke="{t["ink"]}" stroke-width="2"/>
<path d="{role}" fill="{t["accent"]}"/>
<path d="{line1}" fill="{t["blue"]}"/>
<path d="{line2}" fill="{t["ink"]}"/>
<path d="M66 476H{W-60}" stroke="{t["hair"]}" stroke-width="1"/>
<path d="{tag1}" fill="{t["ink"]}"/>
<path d="{tag2}" fill="{t["ink2"]}"/>
<g transform="translate({sx} {sy}) scale({k:.4f}) translate(0 0)">
  <g class="copy">{sigil(t["accent"])}</g>
  {sigil(t["blue"])}
  <rect class="stone" x="56" y="12" width="8" height="8" transform="rotate(45 60 16)" fill="{t["accent"]}"/>
</g>
<g transform="translate({W-60-dw} 586)"><path d="{text(MONO_REG, "mangel14.dev", 20, 0, 0)[0]}" fill="{t["ink"]}"/></g>
<g transform="translate({W-60-dw-lw-36} 586)"><path d="{text(MONO_REG, "BOGOTA / REMOTE / UTC-5", 17, 0, 0, 1)[0]}" fill="{t["ink2"]}"/></g>
</svg>'''

def rule(label, note, t):
    W, H = 1200, 96
    lab, lw = text(DISPLAY, label, 72, 0, 66, 1)
    n, nw = text(MONO_REG, note, 17, 0, 0, 1)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label.title()}">
<title>{label.title()}</title>
<path d="{lab}" fill="{t["ink"]}"/>
<rect x="{lw+22}" y="30" width="22" height="22" transform="rotate(45 {lw+33} 41)" fill="{t["accent"]}"/>
<g transform="translate({W-nw} 62)"><path d="{n}" fill="{t["ink2"]}"/></g>
<path d="M0 80H{W}" stroke="{t["ink"]}" stroke-width="2"/>
</svg>'''

SECTIONS = {
    "now": ("NOW", "WHAT I AM DOING"),
    "work": ("WORK", "REAL CODE, PUBLIC WHEN IT CAN BE"),
    "stack": ("STACK", "WHAT I SHIP WITH"),
    "contact": ("CONTACT", "WRITE ME"),
}


# ── Extras: terminal card, live metrics card, social buttons ──
import json, datetime

ICONS = json.load(open(os.path.join(HERE, "icons.json")))
ASCII = open(os.path.join(HERE, "ascii.txt")).read().split("\n")

def frame(W, H, t):
    return (f'<rect x="22" y="22" width="{W-30}" height="{H-30}" fill="{t["shadow"]}"/>'
            f'<rect x="5" y="5" width="{W-30}" height="{H-30}" fill="{t["ground"]}" stroke="{t["ink"]}" stroke-width="2"/>')

def terminal(t):
    W, H = 1200, 540
    # title bar: three square buttons in the brand's hard-edge style
    bar = f'<path d="M5 62H{W-25}" stroke="{t["ink"]}" stroke-width="2"/>'
    dots = "".join(f'<rect x="{34+i*26}" y="26" width="14" height="14" fill="{c}"/>' for i, c in enumerate([t["blue"], t["accent"], t["ink2"]]))
    title, _ = text(MONO_REG, "mangel14.dev  ~  zsh", 17, 0, 0, 1)
    ttl = f'<g transform="translate(940 38)"><path d="{title}" fill="{t["ink2"]}"/></g>'
    # ASCII sigil, one path per character class so each class gets its own colour
    classes = {"o": t["ink2"], ".": t["hair"], "+": t["accent"], "*": t["blue"], "#": t["ink"]}
    size, adv, lh, x0, y0 = 16, 16 * 0.6, 18, 56, 122
    paths = {k: [] for k in classes}
    for r, line in enumerate(ASCII):
        for c, ch in enumerate(line):
            if ch in classes:
                d, _ = text(MONO, ch, size, x0 + c * adv, y0 + r * lh)
                paths[ch].append(d)
    art = "".join(f'<path d="{" ".join(v)}" fill="{classes[k]}"/>' for k, v in paths.items())
    lines = [
        ("p", "$ whoami"),
        ("o", "miguel bonilla / full stack + ai engineer"),
        ("p", "$ cat now.txt"),
        ("o", "development lead @ coordenadas.co"),
        ("o", "remote from bogota, utc-5"),
        ("p", "$ ls stack/"),
        ("b", "python django fastapi react next.js langgraph"),
        ("p", "$ ./status --open-to"),
        ("a", "remote full stack + ai engineer roles"),
    ]
    col = {"p": t["accent"], "o": t["ink"], "b": t["blue"], "a": t["ink"]}
    tx, ty, step = 520, 120, 36
    body, anim = [], []
    for i, (k, s) in enumerate(lines):
        d, w = text(MONO if k in "pa" else MONO_REG, s, 21, tx, ty + i * step)
        body.append(f'<path class="ln l{i}" d="{d}" fill="{col[k]}"/>')
        anim.append(f".l{i}{{animation-delay:{0.2+i*0.14:.2f}s}}")
    cy = ty + len(lines) * step - 17
    prompt, pw = text(MONO, "$ ", 21, tx, cy + 17)
    body.append(f'<path class="ln l{len(lines)}" d="{prompt}" fill="{t["accent"]}"/>')
    body.append(f'<rect class="cur" x="{tx+pw}" y="{cy}" width="12" height="22" fill="{t["accent"]}"/>')
    anim.append(f".l{len(lines)}{{animation-delay:{0.2+len(lines)*0.14:.2f}s}}")
    css = (".ln{opacity:0;animation:show .01s steps(1) forwards}" + "".join(anim) +
           "@keyframes show{to{opacity:1}}"
           ".cur{opacity:0;animation:show .01s steps(1) 1.8s forwards,blink 1.1s steps(1) 1.8s infinite}"
           "@keyframes blink{50%{opacity:0}}"
           "@media (prefers-reduced-motion:reduce){.ln,.cur{animation:none;opacity:1}}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="Terminal card: miguel bonilla, full stack and AI engineer, development lead at Coordenadas.co, remote from Bogota, open to remote roles.">'
            f'<title>whoami</title><style>{css}</style>{frame(W, H, t)}{bar}{dots}{ttl}{art}{"".join(body)}</svg>')

def load_metrics():
    p = os.path.join(HERE, "data.json")
    if not os.path.exists(p):
        return None
    u = json.load(open(p))["data"]["user"]
    cal = u["contributionsCollection"]["contributionCalendar"]
    langs = {}
    for r in u["repositories"]["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    tot = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:4]
    rest = 100 - round(sum(v for _, v in top) * 100 / tot)
    mix = [(k, v * 100 / tot) for k, v in top] + ([("Other", rest)] if rest > 0 else [])
    return dict(total=cal["totalContributions"], weeks=cal["weeks"], repos=u["repositories"]["totalCount"],
                followers=u["followers"]["totalCount"], langs=mix)

def metrics(t, m):
    W, H = 1200, 560
    label = lambda s, x, y, c, sz=15: f'<path d="{text(MONO_REG, s, sz, x, y, 1)[0]}" fill="{c}"/>'
    out = [frame(W, H, t)]
    # headline numbers
    for i, (num, lab) in enumerate([(m["total"], "CONTRIBUTIONS / LAST 12 MONTHS"), (m["repos"], "PUBLIC REPOSITORIES"), (m["followers"], "FOLLOWERS")]):
        x = 60 + i * 380
        d, _ = text(DISPLAY, str(num), 92, x, 130, -1)
        out.append(f'<path d="{d}" fill="{t["blue"] if i == 0 else t["ink"]}"/>')
        out.append(label(lab, x + 2, 162, t["ink2"]))
    out.append(f'<path d="M60 190H{W-60}" stroke="{t["hair"]}" stroke-width="1"/>')
    # contribution heatmap
    counts = sorted(d["contributionCount"] for w in m["weeks"] for d in w["contributionDays"] if d["contributionCount"])
    q = [counts[int(len(counts) * f)] if counts else 1 for f in (0.25, 0.5, 0.75)]
    level = lambda n: 0 if n == 0 else 1 if n <= q[0] else 2 if n <= q[1] else 3 if n <= q[2] else 4
    pal = [t["hair"], t["blue"] + "55", t["blue"], t["accent"], t["ink"]]
    cell, gap, gx, gy = 15, 3, 60, 214
    for wi, w in enumerate(m["weeks"][-53:]):
        for di, d in enumerate(w["contributionDays"]):
            out.append(f'<rect x="{gx+wi*(cell+gap)}" y="{gy+di*(cell+gap)}" width="{cell}" height="{cell}" fill="{pal[level(d["contributionCount"])]}"/>')
    lx = gx + 53 * (cell + gap) - 5 * (cell + gap) - 90
    out.append(label("LESS", lx, gy + 7 * (cell + gap) + 22, t["ink2"]))
    for i in range(5):
        out.append(f'<rect x="{lx+62+i*(cell+gap)}" y="{gy+7*(cell+gap)+9}" width="{cell}" height="{cell}" fill="{pal[i]}"/>')
    out.append(label("MORE", lx + 62 + 5 * (cell + gap) + 8, gy + 7 * (cell + gap) + 22, t["ink2"]))
    # language mix
    out.append(f'<path d="M60 392H{W-60}" stroke="{t["hair"]}" stroke-width="1"/>')
    out.append(label("LANGUAGES / PUBLIC REPOS", 60, 428, t["ink2"]))
    colors = [t["blue"], t["accent"], t["ink"], t["ink2"], t["hair"]]
    x, bw = 60, W - 120
    for i, (name, pct) in enumerate(m["langs"]):
        w = max(bw * pct / 100, 6)
        out.append(f'<rect x="{x:.1f}" y="446" width="{w:.1f}" height="22" fill="{colors[i]}"/>')
        x += w
        lx2 = 60 + i * 215
        out.append(f'<rect x="{lx2}" y="486" width="14" height="14" fill="{colors[i]}"/>')
        out.append(label(f"{name.upper()} {pct:.0f}%", lx2 + 24, 499, t["ink"], 16))
    last = m["weeks"][-1]["contributionDays"][-1]["date"]
    upd, uw = text(MONO_REG, f"UPDATED {last}", 14, 0, 0, 1)
    out.append(f'<g transform="translate({W-60-uw} 428)"><path d="{upd}" fill="{t["ink2"]}"/></g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="GitHub metrics: {m["total"]} contributions in the last year, {m["repos"]} public repositories, mostly Python.">'
            f'<title>GitHub metrics</title>{"".join(out)}</svg>')

def social(name, label_txt, icon, t):
    W, H = 280, 78
    ic = {
        "github": f'<g transform="translate(24 24) scale(1.25)" fill="{t["ink"]}"><path d="{ICONS["github"]}"/></g>',
        "linkedin": f'<g transform="translate(24 24) scale(1.25)" fill="{t["ink"]}"><path d="{ICONS["linkedin"]}"/></g>',
        "mail": f'<g transform="translate(24 24) scale(1.25)" fill="none" stroke="{t["ink"]}" stroke-width="2.25" stroke-linecap="square"><rect x="2.5" y="4.5" width="19" height="15"/><path d="M3 5.5l9 7 9-7"/></g>',
        "web": f'<rect x="32" y="32" width="14" height="14" transform="rotate(45 39 39)" fill="{t["accent"]}"/>',
    }[icon]
    d, _ = text(MONO, label_txt, 21, 72, 47, 1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label_txt}">'
            f'<title>{label_txt}</title><rect x="9" y="9" width="{W-14}" height="{H-14}" fill="{t["shadow"]}"/>'
            f'<rect x="3" y="3" width="{W-14}" height="{H-14}" fill="{t["ground"]}" stroke="{t["ink"]}" stroke-width="2"/>'
            f'{ic}<path d="{d}" fill="{t["ink"]}"/></svg>')

SECTIONS["metrics"] = ("METRICS", "LIVE FROM GITHUB")
SOCIALS = {"github": "GITHUB", "linkedin": "LINKEDIN", "mail": "EMAIL", "web": "MANGEL14.DEV"}
M = load_metrics()

for tn, t in THEMES.items():
    open(f"{OUT}/hero-{tn}.svg", "w").write(hero("hero", t))
    open(f"{OUT}/terminal-{tn}.svg", "w").write(terminal(t))
    if M:
        open(f"{OUT}/metrics-card-{tn}.svg", "w").write(metrics(t, M))
    for k, (label_, note) in SECTIONS.items():
        open(f"{OUT}/{k}-{tn}.svg", "w").write(rule(label_, note, t))
    for k, lab in SOCIALS.items():
        open(f"{OUT}/social-{k}-{tn}.svg", "w").write(social(k, k, lab, t) if False else social(k, lab, k, t))
print(sorted(os.listdir(OUT)))
