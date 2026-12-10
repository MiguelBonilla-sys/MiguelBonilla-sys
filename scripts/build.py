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
    "light": dict(ground="#FFFFFF", ink="#0B0C10", ink2="#4A505C", hair="#D3D7DE", blue="#1D4FBF", accent="#0891B2", shadow="#0B0C10"),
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
    role, _ = text(MONO, "SYSTEMS ENGINEER / FULL STACK", 22, 68, 84, 1)
    tag1, _ = text(DISPLAY, "A BUSINESS PROCESS GOES IN.", 44, 66, 538, 1)
    tag2, _ = text(DISPLAY, "A WORKING SYSTEM COMES OUT.", 44, 66, 586, 1)
    dom, dw = text(MONO_REG, "mangel14.dev", 20, 0, 0)
    loc, lw = text(MONO_REG, "BOGOTA / REMOTE OR ON-SITE / UTC-5", 17, 0, 0, 1)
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
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Miguel Bonilla. Systems Engineer and Full Stack. A business process goes in, a working system comes out.">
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
<g transform="translate({W-60-lw} 84)"><path d="{text(MONO_REG, "BOGOTA / REMOTE OR ON-SITE / UTC-5", 17, 0, 0, 1)[0]}" fill="{t["ink2"]}"/></g>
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
        ("o", "miguel bonilla / systems engineer + full stack"),
        ("p", "$ cat now.txt"),
        ("o", "development lead @ coordenadas.co"),
        ("o", "self-hosted fedora servers, bogota utc-5"),
        ("p", "$ ls stack/"),
        ("b", "python django fastapi react next.js fedora"),
        ("p", "$ ./status --open-to"),
        ("a", "systems + full stack roles, remote or on-site"),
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
            f'aria-label="Terminal card: miguel bonilla, systems engineer and full stack, development lead at Coordenadas.co, self-hosted Fedora servers, Bogota, open to roles remote or on-site.">'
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


PROJECTS = [
    ("bikans", "Bikans", "IN PRODUCTION", "Payroll and tax withholding on one platform. Employee data is entered once and feeds both, with a mandatory second factor.", ["Django", "React", "PostgreSQL", "Docker"]),
    ("idn-phishing-detector", "IDN Homograph Phishing Detector", "THESIS", "Says whether a URL or an email is phishing, why, and what to do. 359 automated tests.", ["Python", "FastAPI", "LlamaStack", "ChromaDB"]),
    ("portafolio-content-engine", "mangel14.dev + Content Engine", "LIVE", "Turns my Telegram notes into blog and LinkedIn posts. No number goes out without its source and nothing is published without my confirmation.", ["TypeScript", "Next.js", "LangGraph"]),
    ("etl-parcial", "ETL Dow Jones", "PUBLIC", "Sentiment pipeline over 4,100+ news records, schema-validated, loads to four formats.", ["PySpark", "pytest"]),
]
STACK = [
    ("LANGUAGES", ["Python", "TypeScript", "JavaScript", "SQL"]),
    ("BACKEND AND DATA", ["FastAPI", "Django", "PostgreSQL", "Redis", "REST", "JWT"]),
    ("FRONTEND", ["React", "Next.js"]),
    ("AI AND AUTOMATION", ["LLM integration", "RAG", "LangGraph", "n8n"]),
    ("LINUX AND OPERATIONS", ["Fedora Server", "systemd", "firewalld", "SELinux", "Cockpit", "Bash"]),
    ("DELIVERY", ["Docker", "Coolify", "Traefik", "Vercel", "Git"]),
    ("TESTING", ["pytest"]),
]

def wrap(font, s, size, maxw):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if text(font, t, size, 0, 0)[1] <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    return lines + [cur]


def featured(t):
    W, H = 1200, 512
    o = [frame(W, H, t)]
    QS = dict(steel="#91AFCD", coral="#E8714F")
    op = 0.30 if t["ground"] == "#FFFFFF" else 0.40
    # lava lamp: blobs from two identities (mangel14.dev blue/cyan, QuadShip coral/steel) merge through a goo filter
    import random
    rng = random.Random(14)
    base = [(120, 430, 74, t["blue"]), (330, 470, 58, QS["coral"]), (560, 450, 88, t["accent"]), (780, 480, 64, QS["steel"]),
            (950, 440, 82, QS["coral"]), (1090, 470, 66, t["blue"]), (450, 500, 50, t["accent"]), (860, 500, 54, t["blue"]),
            (230, 300, 46, QS["steel"]), (1000, 250, 52, t["accent"])]
    kfs, circ = [], []
    for i, (cx, cy, r, c) in enumerate(base):
        # each blob wanders its own random route (alternating high and low), with its own period
        pts = sorted(rng.sample(range(8, 92), rng.randint(5, 7)))
        fr = ""
        for k, pc in enumerate(pts):
            tx = rng.uniform(70, W - 90) - cx
            ty = (rng.uniform(70, 190) if k % 2 == 0 else rng.uniform(H - 170, H - 50)) - cy
            fr += f"{pc}%{{transform:translate({tx:.0f}px,{ty:.0f}px) scale({rng.uniform(0.7, 1.4):.2f})}}"
        kfs.append(f"@keyframes b{i}{{0%,100%{{transform:translate(0,0) scale(1)}}{fr}}}")
        dur = rng.randint(30, 60)
        circ.append(f'<circle class="bl" cx="{cx}" cy="{cy}" r="{r}" fill="{c}" style="animation:b{i} {dur}s ease-in-out infinite;animation-delay:-{rng.randint(0, dur)}s"/>')
    lamp = "".join(circ)
    o.append(f'<g clip-path="url(#cp)" opacity="{op}"><g filter="url(#goo)">{lamp}</g></g>')
    T = lambda font, s_, sz, x, y, sp=0: text(font, s_, sz, x, y, sp)
    # header: label + live badge
    o.append(f'<rect x="50" y="46" width="16" height="16" transform="rotate(45 58 54)" fill="{t["accent"]}"/>')
    d, _ = T(MONO, "MAIN PROJECT", 17, 82, 60, 2); o.append(f'<path d="{d}" fill="{t["accent"]}"/>')
    bd, bw = T(MONO, "IN DEVELOPMENT / PRE-ALPHA", 14, 0, 0, 1)
    bx = 1146 - bw - 44
    o.append(f'<rect x="{bx}" y="38" width="{bw+44}" height="32" fill="none" stroke="{t["accent"]}" stroke-width="2"/>')
    o.append(f'<circle class="live" cx="{bx+19}" cy="54" r="5" fill="{t["accent"]}"/>')
    o.append(f'<g transform="translate({bx+34} 59)"><path d="{bd}" fill="{t["accent"]}"/></g>')
    # title, tagline, description
    d, _ = T(DISPLAY, "QUADSHIP", 150, 46, 206, -1); o.append(f'<path d="{d}" fill="{t["blue"]}"/>')
    for k, ln in enumerate(("YOUR APP, ONLINE.", "THE CONTROL, IN YOUR HANDS.")):
        d, _ = T(DISPLAY, ln, 36, 50, 270 + k * 40, 1); o.append(f'<path d="{d}" fill="{t["ink"] if k == 0 else t["blue"]}"/>')
    for k, line in enumerate(wrap(MONO_REG, "Self-hosted platform written in Rust. It publishes your web app, bookings or team tool on your own servers, with isolation and human control.", 18, 560)):
        d, _ = T(MONO_REG, line, 18, 50, 356 + k * 26); o.append(f'<path d="{d}" fill="{t["ink2"]}"/>')
    # CTA
    cd, cw = T(MONO, "QUADSHIP.APP", 20, 0, 0, 2)
    bw2 = cw + 92
    o.append(f'<rect x="55" y="434" width="{bw2}" height="48" fill="{t["accent"]}"/>'
             f'<rect x="50" y="429" width="{bw2}" height="48" fill="{t["ink"]}"/>'
             f'<g transform="translate(72 461)"><path d="{cd}" fill="{t["ground"]}"/></g>'
             f'<path d="M{50+bw2-48} 453H{50+bw2-22}M{50+bw2-31} 444L{50+bw2-22} 453L{50+bw2-31} 462" fill="none" stroke="{t["ground"]}" stroke-width="3" stroke-linecap="square"/>')
    # right panel: concept diagram
    o.append(f'<rect x="650" y="100" width="500" height="366" fill="none" stroke="{t["hair"]}" stroke-width="1.5" stroke-dasharray="6 6"/>')
    d, _ = T(MONO_REG, "HOW IT WORKS", 13, 672, 128, 2); o.append(f'<path d="{d}" fill="{t["ink2"]}"/>')
    o.append('<g transform="translate(0 50)">')
    nodes = [(672, "YOUR CODE", t["ink2"], False), (850, "QUADSHIP", t["blue"], True), (1028, "YOUR SERVER", t["ink2"], False)]
    for x, label, col, hero_ in nodes:
        if hero_:
            o.append(f'<rect x="{x+5}" y="175" width="120" height="68" fill="{QS["coral"]}"/>')
        o.append(f'<rect x="{x}" y="170" width="120" height="68" fill="{t["ground"]}" stroke="{col}" stroke-width="{3 if hero_ else 2}"/>')
        d, w = T(MONO, label, 14, 0, 0, 1)
        o.append(f'<g transform="translate({x+60-w/2} 210)"><path d="{d}" fill="{t["ink"] if hero_ else t["ink2"]}"/></g>')
    # the four-square mark above QuadShip: one square lit
    for i, (dx, dy) in enumerate([(0, 0), (11, 0), (0, 11), (11, 11)]):
        o.append(f'<rect class="{"q" if i == 3 else ""}" x="{898+dx}" y="{180+dy}" width="8" height="8" fill="{QS["coral"] if i == 3 else t["blue"]}"/>')
    for x1 in (792, 970):
        o.append(f'<path d="M{x1} 204H{x1+58}" stroke="{t["ink2"]}" stroke-width="2" stroke-dasharray="3 5"/>')
    o.append(f'<circle class="dot a" cx="792" cy="204" r="5" fill="{t["accent"]}"/><circle class="dot b" cx="970" cy="204" r="5" fill="{t["accent"]}"/>')
    # chips and caption
    x = 672
    for chip in ("CI", "HTTPS", "MCP"):
        d, w = T(MONO, chip, 15, 0, 0, 1)
        o.append(f'<rect x="{x}" y="268" width="{w+28}" height="34" fill="none" stroke="{t["ink"]}" stroke-width="1.5"/>')
        o.append(f'<g transform="translate({x+14} 291)"><path d="{d}" fill="{t["ink"]}"/></g>')
        x += w + 28 + 10
    d, _ = T(MONO_REG, "SELF-HOSTED  /  ISOLATION  /  HUMAN CONTROL", 13, 672, 334, 1); o.append(f'<path d="{d}" fill="{t["ink"]}"/>')
    d, _ = T(MONO_REG, "CONCEPT MODEL. NOT A LIVE DEPLOYMENT YET.", 13, 672, 372, 1); o.append(f'<path d="{d}" fill="{t["ink2"]}"/>')
    o.append('</g>')
    css = (".bl{transform-box:fill-box;transform-origin:center}" + "".join(kfs) +
           ".live{animation:pulse 1.4s ease-in-out infinite}.q{animation:pulse 1.4s ease-in-out infinite}"
           ".dot{opacity:0;animation:run 1.8s linear infinite}.b{animation-delay:.9s}"
           "@keyframes pulse{50%{opacity:.25}}"
           "@keyframes run{0%{transform:translateX(0);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateX(58px);opacity:0}}"
           "@media (prefers-reduced-motion:reduce){.live,.q{animation:none}.bl{animation:none!important}.dot{animation:none;opacity:1}}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="QuadShip, main project, in development (pre-alpha). Self-hosted platform written in Rust: your code goes through QuadShip to your own server, with isolation and human control. Visit quadship.app.">'
            f'<title>QuadShip</title><style>{css}</style>'
            f'<defs><clipPath id="cp"><rect x="5" y="5" width="{W-30}" height="{H-30}"/></clipPath>'
            f'<filter id="goo" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><feGaussianBlur in="SourceGraphic" stdDeviation="13" result="b"/>'
            f'<feColorMatrix in="b" mode="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 22 -9"/></filter></defs>{"".join(o)}</svg>')

def card(i, proj, t):
    slug, title, state, desc, stack = proj
    W, H = 1200, 270
    out = [frame(W, H, t)]
    num, _ = text(DISPLAY, f"{i+1:02d}", 70, 44, 94, 0)
    out.append(f'<path d="{num}" fill="{t["blue"]}"/>')
    ttl, _ = text(DISPLAY, title.upper(), 54, 150, 88, 1)
    out.append(f'<path d="{ttl}" fill="{t["ink"]}"/>')
    for k, line in enumerate(wrap(MONO_REG, desc, 18, 680)):
        d, _ = text(MONO_REG, line, 18, 150, 132 + k * 28, 0)
        out.append(f'<path d="{d}" fill="{t["ink2"]}"/>')
    # right column: stack
    lab, _ = text(MONO_REG, "BUILT WITH", 14, 940, 116, 1)
    out.append(f'<path d="{lab}" fill="{t["ink2"]}"/>')
    for k, item in enumerate(stack):
        d, _ = text(MONO, item, 18, 940, 146 + k * 24, 0)
        out.append(f'<path d="{d}" fill="{t["ink"]}"/>')
    # state badge + arrow button (top right)
    bd, bw = text(MONO, state, 14, 0, 0, 1)
    bx = 1114 - 24 - bw - 26
    out.append(f'<rect x="{bx}" y="30" width="{bw+26}" height="32" fill="none" stroke="{t["accent"]}" stroke-width="2"/>')
    out.append(f'<g transform="translate({bx+13} 51)"><path d="{bd}" fill="{t["accent"]}"/></g>')
    out.append(f'<rect x="1114" y="30" width="32" height="32" fill="{t["ink"]}"/>'
               f'<path d="M1123 46H1137M1131 39L1138 46L1131 53" fill="none" stroke="{t["ground"]}" stroke-width="2.5" stroke-linecap="square"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="{title}. {desc} Built with {", ".join(stack)}. {state.title()}.">'
            f'<title>{title}</title>{"".join(out)}</svg>')

def stack_chips(t):
    W, row = 1200, 58
    H = 24 + row * len(STACK) + 34
    out = [frame(W, H, t)]
    for r, (cat, items) in enumerate(STACK):
        y = 24 + r * row
        if r:
            out.append(f'<path d="M40 {y}H{W-60}" stroke="{t["hair"]}" stroke-width="1"/>')
        d, _ = text(MONO, cat, 15, 44, y + 36, 1)
        out.append(f'<path d="{d}" fill="{t["blue"]}"/>')
        x = 340
        for it in items:
            d, w = text(MONO_REG, it, 18, 0, 0, 0)
            out.append(f'<rect x="{x}" y="{y+11}" width="{w+30}" height="36" fill="none" stroke="{t["ink"]}" stroke-width="1.5"/>')
            out.append(f'<g transform="translate({x+15} {y+35})"><path d="{d}" fill="{t["ink"]}"/></g>')
            x += w + 30 + 12
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="Stack: {"; ".join(c.title() + " - " + ", ".join(i) for c, i in STACK)}.">'
            f'<title>Stack</title>{"".join(out)}</svg>')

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
    for i, pj in enumerate(PROJECTS):
        open(f"{OUT}/project-{pj[0]}-{tn}.svg", "w").write(card(i, pj, t))
    open(f"{OUT}/featured-quadship-{tn}.svg", "w").write(featured(t))
    open(f"{OUT}/stack-chips-{tn}.svg", "w").write(stack_chips(t))
    for k, lab in SOCIALS.items():
        open(f"{OUT}/social-{k}-{tn}.svg", "w").write(social(k, k, lab, t) if False else social(k, lab, k, t))
print(sorted(os.listdir(OUT)))
