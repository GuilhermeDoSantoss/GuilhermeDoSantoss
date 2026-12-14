"""Generates the profile SVG assets (banner and architecture diagram, light and dark).

All text is converted to vector paths, so the SVGs render identically on every
device without depending on web fonts.

Usage:
    pip install fonttools
    # Download the latin .woff files of Space Grotesk 600, Inter 400/500 and
    # JetBrains Mono 400/500 from Google Fonts (SIL Open Font License) into
    # FONT_DIR, named e.g. SpaceGrotesk-600.woff, Inter-500.woff, JetBrainsMono-400.woff
    FONT_DIR=/path/to/fonts python3 scripts/generate_assets.py
"""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.environ.get("FONT_DIR", os.path.join(ROOT, "fonts"))
OUT = os.path.join(ROOT, "assets")
os.makedirs(OUT, exist_ok=True)
_fonts = {}


def font(name):
    if name not in _fonts:
        f = TTFont(os.path.join(FD, name + ".woff"))
        _fonts[name] = (f, f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm)
    return _fonts[name]


def width(txt, fname, size, ls=0):
    f, gs, cmap, upm = font(fname)
    s = size / upm
    return sum(gs[cmap.get(ord(c), "space")].width * s + ls for c in txt) - (ls if txt else 0)


GLYPHS = {}


def glyph_defs():
    out = "".join(f'<path id="{gid}" d="{d}"/>' for gid, d in GLYPHS.values() if d)
    GLYPHS.clear()
    return f"<defs>{out}</defs>"


def text(txt, fname, size, x, y, fill, anchor="start", ls=0, opacity=None):
    f, gs, cmap, upm = font(fname)
    s = size / upm
    w = width(txt, fname, size, ls)
    if anchor == "middle":
        x -= w / 2
    elif anchor == "end":
        x -= w
    uses = []
    cx = x
    for c in txt:
        g = cmap.get(ord(c), "space")
        key = (fname, g)
        if key not in GLYPHS:
            pen = SVGPathPen(gs, ntos=lambda v: str(round(v)))
            gs[g].draw(pen)
            GLYPHS[key] = (f"{fname[0]}{fname.split('-')[1][0]}{len(GLYPHS)}", pen.getCommands())
        gid, d = GLYPHS[key]
        if d:
            uses.append(f'<use href="#{gid}" transform="matrix({s:.5f} 0 0 {-s:.5f} {cx:.1f} {y:.1f})"/>')
        cx += gs[g].width * s + ls
    op = f' fill-opacity="{opacity}"' if opacity is not None else ""
    return f'<g fill="{fill}"{op}>' + "".join(uses) + "</g>"


THEMES = {
    "dark": dict(bg="#070912", panel="#0c1020", panel2="#10152a", line="#222a45",
                 grid="#1a2140", text="#eef1fc", muted="#a3abc6", dim="#6f7896",
                 c1="#22dcff", c2="#3d7dff", c3="#9463ff", chip="#151b33"),
    "light": dict(bg="#fbfcfe", panel="#ffffff", panel2="#f3f5fb", line="#d6dcea",
                  grid="#e3e8f3", text="#0b1020", muted="#454e6b", dim="#6b7390",
                  c1="#0a9fc2", c2="#2f62e6", c3="#7a4ce0", chip="#eef1f9"),
}


def defs(t, uid):
    return f'''<defs>
<linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{t['c1']}"/><stop offset=".5" stop-color="{t['c2']}"/><stop offset="1" stop-color="{t['c3']}"/></linearGradient>
<pattern id="dots{uid}" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{t['grid']}"/></pattern>
<radialGradient id="glow{uid}" cx=".82" cy=".45" r=".55"><stop offset="0" stop-color="{t['c2']}" stop-opacity=".16"/><stop offset="1" stop-color="{t['c2']}" stop-opacity="0"/></radialGradient>
<marker id="arr{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{t['dim']}"/></marker>
<marker id="arra{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{t['c2']}"/></marker>
</defs>'''


# --------------------------------------------------------------------------- banner
def banner(mode):
    t = THEMES[mode]
    W, H = 1280, 400
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
         '<title id="t">Guilherme dos Santos</title>',
         '<desc id="d">Software Engineer focused on backend, product engineering and applied AI. '
         'Java, Spring Boot, distributed systems and event-driven architecture.</desc>',
         defs(t, "b"),
         '<style>@media (prefers-reduced-motion:no-preference){.flow{animation:f 3.2s linear infinite}'
         '.pulse{animation:p 3.2s ease-in-out infinite}}'
         '@keyframes f{to{stroke-dashoffset:-240}}@keyframes p{0%,100%{opacity:.35}50%{opacity:1}}</style>',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="{t["bg"]}" stroke="{t["line"]}"/>',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#dotsb)" opacity=".7"/>',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#glowb)"/>',
         f'<rect x="72" y="88" width="56" height="4" rx="2" fill="url(#gb)"/>']
    o.append(text("SOFTWARE ENGINEER", "JetBrainsMono-500", 17, 144, 97, t["muted"], ls=3.2))
    o.append(text("Guilherme dos Santos", "SpaceGrotesk-600", 70, 68, 182, t["text"], ls=-1.2))
    o.append(text("Backend  ·  Product Engineering  ·  Applied AI", "Inter-500", 30, 72, 238, t["muted"]))
    o.append(text("java / spring boot / distributed systems / event-driven",
                  "JetBrainsMono-400", 18, 72, 316, t["dim"]))
    o.append(text("Rio de Janeiro, Brazil", "JetBrainsMono-400", 18, 72, 346, t["dim"]))

    # schematic: client -> api -> broker -> workers -> store
    nodes = [("api", 905, 92), ("broker", 1065, 92), ("worker", 1065, 212),
             ("store", 1065, 312), ("client", 905, 212)]
    pos = {}
    for name, x, y in nodes:
        w, h = 116, 44
        pos[name] = (x, y, w, h)
    paths = [
        ("M963 212 L963 136", False),            # client -> api
        ("M1021 114 L1065 114", True),           # api -> broker
        ("M1123 136 L1123 212", True),           # broker -> worker
        ("M1123 256 L1123 312", True),           # worker -> store
        ("M1065 234 L1021 234", False),          # worker -> client (status)
    ]
    for d, accent in paths:
        o.append(f'<path d="{d}" stroke="{t["line"]}" stroke-width="2" fill="none"/>')
    flow = "M963 212 L963 114 L1123 114 L1123 334"
    o.append(f'<path class="flow" d="{flow}" stroke="url(#gb)" stroke-width="2.5" fill="none" '
             f'stroke-linecap="round" stroke-dasharray="18 222"/>')
    for name, (x, y, w, h) in pos.items():
        hl = name in ("broker",)
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{t["panel"]}" '
                 f'stroke="{"url(#gb)" if hl else t["line"]}" stroke-width="{2 if hl else 1.5}"/>')
        o.append(text(name, "JetBrainsMono-500", 16, x + w / 2 + (7 if hl else 0), y + 28, t["text"] if hl else t["muted"], "middle"))
    o.append(f'<circle class="pulse" cx="1083" cy="114" r="3.5" fill="{t["c3"]}"/>')
    o.append(text("event-driven · idempotent · observable", "JetBrainsMono-400", 13, 1181, 384,
                  t["dim"], "end", ls=0.4))
    o.append(glyph_defs())
    o.append("</svg>")
    return "\n".join(o)


# --------------------------------------------------------------------------- diagram
def box(t, x, y, w, h, title, sub=None, accent=False, uid="p"):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{t["panel"]}" '
         f'stroke="{f"url(#g{uid})" if accent else t["line"]}" stroke-width="{2 if accent else 1.5}"/>']
    ty = y + (h / 2 + 7 if not sub else h / 2 - 3)
    o.append(text(title, "Inter-500", 19, x + w / 2, ty, t["text"], "middle"))
    if sub:
        o.append(text(sub, "JetBrainsMono-400", 14, x + w / 2, ty + 24, t["dim"], "middle"))
    return "\n".join(o)


def diagram(mode):
    t = THEMES[mode]
    W, H = 1040, 560
    u = "p"
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="pt pd">',
         '<title id="pt">Pedacinhos de Maria architecture</title>',
         '<desc id="pd">Three static frontends talk to a Spring Boot modular monolith over REST and STOMP. '
         'Online PIX confirmations flow from the OpenPix webhook through API Gateway, a signature-verifying Lambda, '
         'SQS with a dead-letter queue and a consumer Lambda that calls the backend with HMAC. The backend re-verifies '
         'the charge with the provider, persists to MongoDB Atlas and notifies via WhatsApp Cloud API.</desc>',
         defs(t, u),
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="{t["bg"]}" stroke="{t["line"]}"/>']
    # lane labels
    o.append(text("ASYNC PAYMENT CONFIRMATION  ·  AWS SAM", "JetBrainsMono-500", 13, 40, 44, t["dim"], ls=1.6))
    o.append(text("CORE  ·  SPRING BOOT MODULAR MONOLITH", "JetBrainsMono-500", 13, 40, 236, t["dim"], ls=1.6))
    # top row
    top = [(40, "OpenPix", "webhook"), (290, "Webhook Lambda", "API Gateway \u00b7 RSA-SHA256"),
           (540, "Amazon SQS", "retries · DLQ"), (790, "Consumer Lambda", "HMAC-SHA256 call")]
    for x, a, b in top:
        o.append(box(t, x, 64, 210, 76, a, b, accent=(a == "Amazon SQS"), uid=u))
    for x in (250, 500, 750):
        o.append(f'<path d="M{x+2} 102 L{x+38} 102" stroke="{t["c2"]}" stroke-width="2" marker-end="url(#arra{u})"/>')
    # consumer -> core
    o.append(f'<path d="M895 140 L895 186 L620 186 L620 256" fill="none" stroke="{t["c2"]}" stroke-width="2" marker-end="url(#arra{u})"/>')
    o.append(text("POST /internal/payments", "JetBrainsMono-400", 13, 880, 178, t["muted"], "end"))
    # provider verification (dashed)
    o.append(f'<path d="M460 256 L460 166 L145 166 L145 142" fill="none" stroke="{t["dim"]}" stroke-width="1.6" '
             f'stroke-dasharray="5 5" marker-end="url(#arr{u})"/>')
    o.append(text("re-verify charge", "JetBrainsMono-400", 13, 160, 158, t["muted"]))
    # clients
    cl = [(256, "Customer App", "REST · STOMP status"), (352, "Kitchen Dashboard", "JWT · live queue"),
          (448, "Admin App", "JWT · ROLE_OWNER")]
    for y, a, b in cl:
        o.append(box(t, 40, y, 210, 76, a, b, uid=u))
        o.append(f'<path d="M252 {y+38} L288 {y+38}" stroke="{t["dim"]}" stroke-width="1.6" '
                 f'marker-start="url(#arr{u})" marker-end="url(#arr{u})"/>')
    # core
    o.append(f'<rect x="290" y="256" width="460" height="268" rx="14" fill="{t["panel2"]}" stroke="url(#g{u})" stroke-width="2"/>')
    o.append(text("Spring Boot API", "SpaceGrotesk-600", 26, 520, 300, t["text"], "middle"))
    o.append(text("Java 21 · Spring Security · STOMP broker", "JetBrainsMono-400", 14, 520, 326, t["dim"], "middle"))
    chips = ["auth", "menu", "order", "payment"]
    cw, gap = 92, 14
    sx = 520 - (len(chips) * cw + (len(chips) - 1) * gap) / 2
    for i, c in enumerate(chips):
        x = sx + i * (cw + gap)
        o.append(f'<rect x="{x}" y="352" width="{cw}" height="40" rx="8" fill="{t["chip"]}" stroke="{t["line"]}"/>')
        o.append(text(c, "JetBrainsMono-500", 15, x + cw / 2, 377, t["text"], "middle"))
    notes = ["use case per class · explicit state machine",
             "port / adapter at external integrations",
             "atomic, idempotent payment confirmation"]
    for i, n in enumerate(notes):
        o.append(f'<circle cx="326" cy="{428 + i*30}" r="3" fill="{t["c2"]}"/>')
        o.append(text(n, "Inter-400", 16, 340, 434 + i * 30, t["muted"]))
    # right column
    rc = [(256, "MongoDB Atlas", "unique + TTL indexes"), (352, "WhatsApp Cloud API", "order-ready notice"),
          (448, "GitHub Actions", "CI · E2E · health")]
    for y, a, b in rc:
        o.append(box(t, 790, y, 210, 76, a, b, uid=u))
    for y in (294, 390):
        o.append(f'<path d="M752 {y} L788 {y}" stroke="{t["dim"]}" stroke-width="1.6" marker-end="url(#arr{u})"/>')
    o.append(f'<path d="M788 486 L752 486" stroke="{t["dim"]}" stroke-width="1.6" stroke-dasharray="4 4" marker-end="url(#arr{u})"/>')
    o.append(glyph_defs())
    o.append("</svg>")
    return "\n".join(o)


for m in ("dark", "light"):
    open(f"{OUT}/banner-{m}.svg", "w").write(banner(m))
    open(f"{OUT}/pedacinhos-architecture-{m}.svg", "w").write(diagram(m))
print(sorted(os.listdir(OUT)))
