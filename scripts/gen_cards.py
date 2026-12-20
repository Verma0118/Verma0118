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


FONTS = f"""
@font-face{{font-family:News;src:url(data:font/woff2;base64,{b64(NEWS)}) format("woff2");font-weight:200 800}}
@font-face{{font-family:Hank;src:url(data:font/woff2;base64,{b64(HANK)}) format("woff2");font-weight:100 900}}
"""
REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}.hold{opacity:1!important}}"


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
    img, (iw, ih) = jpg_b64(f"{ROOT}/pdf/figures/interceptor.jpg", 900)
    # image placement: height 470, right aligned like the static banner
    dh = 470
    dw = dh * iw / ih
    ix, iy = W - dw + 10, -26
    # lock box around the airframe (measured on the render)
    bx, bw = ix + dw * 0.17, dw * 0.66
    by, bh = 24, H - 48
    c = 26  # bracket arm length
    def brackets():
        p = []
        for (x, y, dx, dy) in [(bx, by, 1, 1), (bx + bw, by, -1, 1), (bx, by + bh, 1, -1), (bx + bw, by + bh, -1, -1)]:
            p.append(f'M{x + dx*c:.1f},{y:.1f} H{x:.1f} V{y + dy*c:.1f}')
        return " ".join(p)
    grid = "".join(
        f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(800, W, 40)
    ) + "".join(f'<line x1="780" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(20, H, 40))
    readouts = [("BUILD", "4 entries"), ("FEA", "5 studies"), ("SF FLAGGED", "0.995"), ("PAPER", "31 pages")]
    ro = ""
    for k, (a, b) in enumerate(readouts):
        y = 92 + k * 52
        ro += (f'<g class="ro hold" style="animation-delay:{1.6 + k*0.25:.2f}s">'
               f'<text x="{W-40}" y="{y}" class="rk" text-anchor="end">{a}</text>'
               f'<text x="{W-40}" y="{y+22}" class="rv" text-anchor="end">{b}</text></g>')
    roles = ["UAV hardware", "Structural analysis", "Flight software"]
    cyc = "".join(
        f'<text x="72" y="300" class="role" style="animation-delay:{k*3}s">{r}</text>' for k, r in enumerate(roles)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Aarav Verma</title>
<desc id="d">Aerospace Engineering at UIUC with a minor in Computer Science. UAV hardware, structural analysis and flight software. Currently project manager on the Haylon Technologies interceptor UAV at NOBE.</desc>
<style>{FONTS}
.k{{font:400 20px Hank;fill:{INK2};letter-spacing:.01em}}
.n{{font:300 96px News;fill:{INK};letter-spacing:-.025em}}
.s{{font:400 23px Hank;fill:#D9D5CC}}
.role{{font:500 23px Hank;fill:{ACC};opacity:0;animation:role 9s infinite}}
@keyframes role{{0%{{opacity:0;transform:translateY(8px)}}4%,30%{{opacity:1;transform:none}}34%,100%{{opacity:0;transform:translateY(-6px)}}}}
.c{{font:400 19px Hank;fill:{INK2}}} .cb{{font-weight:500;fill:{INK}}}
.dot{{fill:{ACC};animation:pulse 2.4s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
.grid line{{stroke:{INK};stroke-opacity:.045;stroke-width:1}}
.br{{fill:none;stroke-width:2.5;stroke-linecap:square;transform-box:fill-box;transform-origin:center;animation:lock 6s cubic-bezier(.16,1,.3,1) infinite}}
@keyframes lock{{0%{{transform:scale(1.22);stroke:{INK2};opacity:0}}8%{{opacity:1}}24%{{transform:scale(1);stroke:{INK2}}}27%,92%{{transform:scale(1);stroke:{ACC};opacity:1}}100%{{transform:scale(1);opacity:0}}}}
.lk{{font:600 15px Hank;letter-spacing:.14em;fill:{ACC};opacity:0;animation:lk 6s infinite}}
@keyframes lk{{0%,26%{{opacity:0}}30%,92%{{opacity:1}}100%{{opacity:0}}}}
.ch{{stroke:{ACC};stroke-width:1;stroke-opacity:.5;opacity:0;animation:lk 6s infinite}}
.rk{{font:600 12px Hank;letter-spacing:.16em;fill:{INK2}}}
.rv{{font:500 19px Hank;fill:{INK}}}
.ro{{opacity:0;animation:ro .8s ease-out forwards}}
@keyframes ro{{to{{opacity:1}}}}
{REDUCED}
</style>
<rect width="{W}" height="{H}" fill="{G}"/>
<g class="grid">{grid}</g>
<image href="data:image/jpeg;base64,{img}" x="{ix:.1f}" y="{iy}" width="{dw:.1f}" height="{dh}"/>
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
.v{{font:300 64px News;fill:{INK};letter-spacing:-.02em}} .a{{fill:{ACC}}}
.l{{font:400 19px Hank;fill:{INK2}}}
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
.g{{font:300 26px News;fill:{INK}}}
.i{{font:450 18px Hank;fill:{INK}}}
.c{{opacity:0;animation:in .6s ease-out forwards}}
@keyframes in{{to{{opacity:1}}}}
{REDUCED}
</style><rect width="{W}" height="{H}" fill="{G}"/>{out}</svg>'''


os.makedirs(OUT, exist_ok=True)
for name, fn in [("header.svg", header), ("numbers.svg", numbers), ("toolbox.svg", toolbox)]:
    s = fn()
    open(f"{OUT}/{name}", "w").write(s)
    print(name, len(s) // 1024, "KB")
