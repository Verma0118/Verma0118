"""Generate animated SVG cards for the GitHub profile README.

Fonts are embedded as base64 woff2 so they render inside <img> on GitHub.
Text widths are measured with the real fonts (converted to TTF) so chip
layouts are exact. All animation respects prefers-reduced-motion.
"""
import base64, io, os, sys
from fontTools.ttLib import TTFont
from PIL import ImageFont, Image, ImageOps

ROOT = "/Users/aarav/Desktop/portfolio-site"
OUT = sys.argv[1]
NEWS = f"{ROOT}/node_modules/@fontsource-variable/newsreader/files/newsreader-latin-opsz-normal.woff2"
HANK = f"{ROOT}/node_modules/@fontsource-variable/hanken-grotesk/files/hanken-grotesk-latin-wght-normal.woff2"

G, G2, INK, INK2, ACC = "#23262B", "#2E3236", "#EDEAE3", "#A9A59C", "#6CC497"


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


def ttf_from_woff2(path):
    f = TTFont(path)
    f.flavor = None
    buf = io.BytesIO()
    f.save(buf)
    buf.seek(0)
    return buf


HANK_TTF = ttf_from_woff2(HANK).getvalue()


def measure(text, size, weight=400):
    font = ImageFont.truetype(io.BytesIO(HANK_TTF), size)
    try:
        font.set_variation_by_axes([weight])
    except Exception:
        pass
    return font.getlength(text)


from fontTools import subset as _subset


def _sub(path, chars):
    f = TTFont(path)
    opts = _subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["*"]
    sub = _subset.Subsetter(opts); sub.populate(text=chars + " "); sub.subset(f)
    f.flavor = "woff2"; buf = io.BytesIO(); f.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def fonts(news_text="", hank_text=""):
    css = ""
    if news_text:
        css += f'@font-face{{font-family:News;src:url(data:font/woff2;base64,{_sub(NEWS, news_text)}) format("woff2");font-weight:200 800}}'
    if hank_text:
        css += f'@font-face{{font-family:Hank;src:url(data:font/woff2;base64,{_sub(HANK, hank_text)}) format("woff2");font-weight:100 900}}'
    return css


ALL = "".join(chr(c) for c in range(32, 127)) + "·●’"
FONTS = fonts(ALL, ALL)
REDUCED = "text{text-rendering:geometricPrecision}@media (prefers-reduced-motion: reduce){*{animation:none!important}.hold{opacity:1!important}}"


def jpg_b64(path, maxw):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=84)
    return base64.b64encode(buf.getvalue()).decode(), im.size


# ── Header: name on the left, the interceptor under a tracking HUD ────────
def header():
    W, H = 1280, 420
    # 120-frame turntable of the real GLB, pre-composited on graphite (opaque
    # WebP is ~6 KB a frame; alpha would be ~4x). Rendered by turn.mjs.
    FR = os.environ.get("FRAMES", "/private/tmp/frames120")
    N, PX, D, PERIOD = 120, 560, 420, 10.0
    ix, iy = W - D - 50, (H - D) / 2
    frames = []
    for k in range(N):
        im = Image.open(f"{FR}/f{k:03d}.png").convert("RGBA").resize((PX, PX), Image.LANCZOS)
        bg = Image.new("RGBA", (PX, PX), (0x23, 0x26, 0x2B, 255)); bg.alpha_composite(im)
        buf = io.BytesIO(); bg.convert("RGB").save(buf, "WEBP", quality=68, method=4)
        frames.append(base64.b64encode(buf.getvalue()).decode())
    step = PERIOD / N
    pct = 100 / N
    turn = "".join(
        f'<image class="fr" style="animation-delay:{k*step:.4f}s" href="data:image/webp;base64,{b}" x="{ix}" y="{iy}" width="{D}" height="{D}"/>'
        for k, b in enumerate(frames))
    # reduced motion: show the first frame only
    still = f'<image class="still" href="data:image/webp;base64,{frames[0]}" x="{ix}" y="{iy}" width="{D}" height="{D}"/>'
    bx, bw = ix + 6, D - 12
    by, bh = 24, H - 48
    c = 26  # bracket arm length
    def brackets():
        p = []
        for (x, y, dx, dy) in [(bx, by, 1, 1), (bx + bw, by, -1, 1), (bx, by + bh, 1, -1), (bx + bw, by + bh, -1, -1)]:
            p.append(f'M{x + dx*c:.1f},{y:.1f} H{x:.1f} V{y + dy*c:.1f}')
        return " ".join(p)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Aarav Verma</title>
<desc id="d">Aerospace Engineering at UIUC with a minor in Computer Science. UAV hardware, structural analysis and flight software. Currently project manager on the Haylon Technologies interceptor UAV at NOBE.</desc>
<style>{FONTS}
.k{{font:450 20px Hank;fill:{INK2};letter-spacing:.01em}}
.n{{font:340 96px News;fill:{INK};letter-spacing:-.025em}}
.s{{font:450 23px Hank;fill:#D9D5CC}}
.c{{font:450 19px Hank;fill:{INK2}}} .cb{{font-weight:500;fill:{INK}}}
.dot{{fill:{ACC};animation:pulse 2.4s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
.fr{{opacity:0;animation:fr {PERIOD}s step-end infinite}}
@keyframes fr{{0%{{opacity:1}}{pct:.4f}%,100%{{opacity:0}}}}
.still{{opacity:0}}
@media (prefers-reduced-motion: reduce){{.fr{{display:none}}.still{{opacity:1}}}}
.br{{fill:none;stroke-width:2.5;stroke-linecap:square;transform-box:fill-box;transform-origin:center;animation:lock 6s cubic-bezier(.16,1,.3,1) infinite}}
@keyframes lock{{0%{{transform:scale(1.22);stroke:{INK2};opacity:0}}8%{{opacity:1}}24%{{transform:scale(1);stroke:{INK2}}}27%,92%{{transform:scale(1);stroke:{ACC};opacity:1}}100%{{transform:scale(1);opacity:0}}}}
.lk{{font:600 15px Hank;letter-spacing:.14em;fill:{ACC};opacity:0;animation:lk 6s infinite}}
@keyframes lk{{0%,26%{{opacity:0}}30%,92%{{opacity:1}}100%{{opacity:0}}}}
.ch{{stroke:{ACC};stroke-width:1;stroke-opacity:.5;opacity:0;animation:lk 6s infinite}}
{REDUCED}
</style>
<rect width="{W}" height="{H}" fill="{G}"/>
{still}{turn}
<path class="br" d="{brackets()}"/>
<line class="ch" x1="{bx+bw/2:.1f}" y1="{by+bh/2-14:.1f}" x2="{bx+bw/2:.1f}" y2="{by+bh/2+14:.1f}"/>
<line class="ch" x1="{bx+bw/2-14:.1f}" y1="{by+bh/2:.1f}" x2="{bx+bw/2+14:.1f}" y2="{by+bh/2:.1f}"/>
<text class="lk" x="{bx+bw-14:.1f}" y="{by+30:.1f}" text-anchor="end">● LOCKED</text>
<text x="72" y="92" class="k">Aerospace Engineering, UIUC  ·  Minor in Computer Science</text>
<text x="72" y="196" class="n">Aarav Verma</text>
<rect x="72" y="226" width="64" height="2" fill="{ACC}"/>
<text x="72" y="268" class="s">UAV hardware, structural analysis, and the software that flies it.</text>
<circle class="dot" cx="77" cy="370" r="5"/>
<text x="92" y="376" class="c">Currently  <tspan class="cb">Project Manager, Haylon Technologies interceptor UAV</tspan>  at NOBE</text>
</svg>'''


# ── By the numbers: five tiles, staggered in ──────────────────────────────
def numbers():
    W, H = 1280, 210
    tiles = [("6", "developers led"), ("3", "build sessions"), ("5", "FEA studies reviewed"),
             ("0.995", "safety factor caught"), ("31", "page project paper")]
    tw = (W - 4 * 12) / 5
    out = ""
    for k, (v, l) in enumerate(tiles):
        x = k * (tw + 12)
        acc = v == "0.995"
        out += (f'<g class="t hold" style="animation-delay:{k*0.18:.2f}s">'
                f'<rect x="{x:.1f}" y="0" width="{tw:.1f}" height="{H}" fill="{G}"/>'
                f'<rect x="{x:.1f}" y="0" width="{tw:.1f}" height="3" fill="{ACC if acc else G2}"/>'
                f'<text x="{x+28:.1f}" y="112" class="v{" a" if acc else ""}">{v}</text>'
                f'<text x="{x+28:.1f}" y="160" class="l">{l}</text></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">Haylon interceptor by the numbers: 6 developers led, 3 build sessions, 5 FEA studies reviewed, a 0.995 safety factor caught, and a 31-page project paper.</title>
<style>{FONTS}
.v{{font:340 64px News;fill:{INK};letter-spacing:-.02em}} .a{{fill:{ACC}}}
.l{{font:450 19px Hank;fill:{INK2}}}
.t{{opacity:0;animation:up .9s cubic-bezier(.16,1,.3,1) forwards}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
{REDUCED}
</style>{out}</svg>'''


# ── Toolbox: chips grouped by discipline, laid out with real font metrics ─
def toolbox():
    W = 1280
    groups = [
        ("CAD & design", ["Siemens NX", "SolidWorks", "Fusion 360", "Onshape", "GD&T (ASME Y14.5)", "3D printing"]),
        ("Simulation & analysis", ["ANSYS FEA", "ANSYS Fluent", "MATLAB PDE Toolbox", "Simulink"]),
        ("Software", ["Python", "MATLAB", "TypeScript", "React", "OpenCV", "Betaflight"]),
    ]
    pad, ch, gap, size = 18, 44, 10, 18
    lx, cx0 = 40, 300
    y, out = 40, ""
    for gi, (name, items) in enumerate(groups):
        out += f'<text x="{lx}" y="{y+29}" class="g">{name.replace("&","&amp;")}</text>'
        x = cx0
        for k, it in enumerate(items):
            w = measure(it, size, 450) + 2 * pad
            if x + w > W - 40:
                x, y = cx0, y + ch + gap
            out += (f'<g class="c hold" style="animation-delay:{gi*0.3 + k*0.06:.2f}s">'
                    f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ch}" fill="{G2}"/>'
                    f'<text x="{x+pad:.1f}" y="{y+28}" class="i">{it.replace("&","&amp;")}</text></g>')
            x += w + gap
        y += ch + 34
    H = y + 6
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">Toolbox. CAD and design: Siemens NX, SolidWorks, Fusion 360, Onshape, GD&amp;T, 3D printing. Simulation and analysis: ANSYS FEA, ANSYS Fluent, MATLAB PDE Toolbox, Simulink. Software: Python, MATLAB, TypeScript, React, OpenCV, Betaflight.</title>
<style>{FONTS}
.g{{font:360 26px News;fill:{INK}}}
.i{{font:450 18px Hank;fill:{INK}}}
.c{{opacity:0;animation:in .6s ease-out forwards}}
@keyframes in{{to{{opacity:1}}}}
{REDUCED}
</style><rect width="{W}" height="{H}" fill="{G}"/>{out}</svg>'''


# ── Link buttons: one SVG each, so every one can carry its own link ───────
def button(label, hint):
    size, hs, pad, gap, h = 17, 17, 22, 10, 46
    lw = measure(label, size, 500)
    hw = measure(hint, hs, 450)
    W = round(pad + lw + gap + hw + 8 + 14 + pad)
    ax = W - pad - 12
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{label}: {hint}">
<style>{fonts("", label + hint)}
text{{text-rendering:geometricPrecision}}
.a{{font:500 {size}px Hank;fill:{INK}}} .b{{font:450 {hs}px Hank;fill:{INK2}}}
</style>
<rect x=".5" y=".5" width="{W-1}" height="{h-1}" fill="{G}" stroke="{INK2}" stroke-opacity=".45"/>
<text x="{pad}" y="29" class="a">{label}</text>
<text x="{pad + lw + gap:.1f}" y="29" class="b">{hint}</text>
<path d="M{ax},{h/2+5} l9,-9 m-6.5,0 h6.5 v6.5" fill="none" stroke="{ACC}" stroke-width="1.6" stroke-linecap="square"/>
</svg>'''


BUTTONS = [("btn-portfolio.svg", "Portfolio", "verma0118.github.io"), ("btn-resume.svg", "Resume", "PDF"),
           ("btn-linkedin.svg", "LinkedIn", "aaravverma0118"), ("btn-email.svg", "Email", "Say hi")]

os.makedirs(OUT, exist_ok=True)
for name, label, hint in BUTTONS:
    open(f"{OUT}/{name}", "w").write(button(label, hint))
for name, fn in [("header.svg", header), ("numbers.svg", numbers), ("toolbox.svg", toolbox)]:
    s = fn()
    open(f"{OUT}/{name}", "w").write(s)
    print(name, len(s) // 1024, "KB")
