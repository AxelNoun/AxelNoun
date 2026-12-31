"""Archive art direction (charcoal, hairlines, luminous wireframes): every SVG image of the profile README.

Reads:   project cards from make_assets.CARDS; live numbers are passed in by tools/live.py.
Writes:  assets/{hero,triptych,divider,footer}.svg, assets/card-<slug>.svg, assets/tag-<name>.svg,
         and, only when they do not exist yet, placeholder assets/{counters,activity}.svg
         (tools/live.py owns those two files and redraws them from the GitHub API).
Assumes: GitHub shows these files inside <img> tags, so no script and no external resource:
         CSS and SMIL animations, system fonts only (letter shapes vary with the visitor's OS).
Run:     python tools/nocturne.py
"""
from __future__ import annotations

import datetime as dt
import math
import os
import random

from make_assets import CARDS, OUT

# ------------------------------------------------------------------ parameters
SEED = 7                 # one seed: every drawing is identical from one run to the next
W = 1280                 # canvas width shared by the full-width images
C = dict(bg0="#151617", bg1="#242524", fg="#F2F2EE", muted="#A2A39E", faint="#7D7E7A",
         v="#8EC3E6", p="#CFCFCA", a="#E8C27E")
SANS = "Inter,'Segoe UI Variable Display','SF Pro Display',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
SERIF = "Newsreader,'Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif"
MONO = "'JetBrains Mono',ui-monospace,SFMono-Regular,'SF Mono','Cascadia Mono',Menlo,Consolas,monospace"

NAME = "Axel Coiffard-Donaty"
KICKER = "SELF-TAUGHT · INDEPENDENT RESEARCH"
ARCHIVE = "AXN · VOL. I CONSCIOUSNESS · VOL. II SPIKING NETWORKS · VOL. III OPEN TOOLS"
TAGLINE = "I find the bugs that don’t crash."
ROTATING = [             # shown one after the other under the tagline
    "Spiking neural networks · Brian2 · SpikingJelly · snnTorch",
    "On-device inference · PyTorch ExecuTorch · MLX · C++",
    "Computational neuroscience · HSSM · Neo · Neuropixels",
]
ROTATE_SLOT = 3.6        # seconds each rotating line stays on screen
OPEN_TO = "Open to full-time roles & contracts"
TAGS = [("email", "Email", False), ("linkedin", "LinkedIn", False), ("x", "X · @AxelNoun", False),
        ("open", OPEN_TO, True)]
SPEEDUP = (73, 80)       # Qwen3.5 decode, tok/s, measured by the reviewer of pytorch/executorch#20685
CHAR = .52               # average glyph width of the sans stack, in em (used to size pills)

RM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w: int, h: int, label: str, body: list[str]) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{esc(label)}">' + "\n".join(body) + "</svg>")


def defs(extra: str = "") -> str:
    return (f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{C["bg0"]}"/><stop offset="1" stop-color="{C["bg1"]}"/></linearGradient>'
            f'<linearGradient id="g1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C["v"]}"/><stop offset=".55" stop-color="{C["p"]}"/><stop offset="1" stop-color="{C["a"]}"/></linearGradient>'
            f'<filter id="bl" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="60"/></filter>'
            f'<filter id="gl" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            f'{extra}</defs>')


def panel(uid: str, x: float, y: float, w: float, h: float, blobs: list[tuple] = (), r: int = 18) -> list[str]:
    """Rounded indigo panel with soft colour blobs clipped inside it. blobs: (cx, cy, radius, colour, opacity, css class)."""
    o = [f'<clipPath id="{uid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>',
         f'<g clip-path="url(#{uid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#bg)"/>']
    for cx, cy, rad, col, op, cls in blobs:
        o.append(f'<circle class="{cls}" cx="{cx}" cy="{cy}" r="{rad}" fill="#FFFFFF" opacity="{op*.32:.3f}" filter="url(#bl)"/>')
    o.append('</g>')
    o.append(f'<rect x="{x+.5}" y="{y+.5}" width="{w-1}" height="{h-1}" rx="{r}" fill="none" stroke="#FFFFFF" stroke-opacity=".08"/>')
    return o


DRIFT = (".b1{animation:d1 16s ease-in-out infinite alternate}.b2{animation:d2 19s ease-in-out infinite alternate}"
         "@keyframes d1{to{transform:translate(90px,40px)}}@keyframes d2{to{transform:translate(-110px,-50px)}}")


def curve(p: tuple, q: tuple) -> str:
    dx = (q[0] - p[0]) * .5
    return f"M{p[0]:.1f},{p[1]:.1f} C{p[0]+dx:.1f},{p[1]:.1f} {q[0]-dx:.1f},{q[1]:.1f} {q[0]:.1f},{q[1]:.1f}"


def hop(path: str, s: float, e: float, cyc: float, begin: float, col: str, r: float = 3.4) -> str:
    """A glowing dot that travels `path` between fractions s and e of a cycle and is hidden the rest of the time."""
    tm = f'dur="{cyc:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"'
    return (f'<circle r="{r}" fill="{col}" opacity="0" filter="url(#gl)">'
            f'<animateMotion path="{path}" keyPoints="0;0;1;1" keyTimes="0;{s:.4f};{e:.4f};1" calcMode="linear" {tm}/>'
            f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{s:.4f};{s+.004:.4f};{e-.004:.4f};{e:.4f};1" {tm}/></circle>')


def flash(tag: str, t: float, cyc: float, begin: float, col: str, peak: float = .55) -> str:
    """A shape (given as an open tag without '>') that lights up at fraction t of the cycle."""
    return (f'{tag} fill="{col}" opacity="0" filter="url(#gl)"><animate attributeName="opacity" values="0;0;{peak};0;0" '
            f'keyTimes="0;{max(t-.01, 0):.4f};{t:.4f};{min(t+.09, .999):.4f};1" dur="{cyc:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/></circle>')


def network(rng: random.Random, xs: list[tuple], y0: float, y1: float, routes: int) -> list[str]:
    """Layered network: spikes travel from layer to layer, then the route stays silent."""
    layers = [[(x + rng.uniform(-14, 14), y0 + (k + .5) * (y1 - y0) / n + rng.uniform(-10, 10)) for k in range(n)] for x, n in xs]
    o = []
    for la, lb in zip(layers, layers[1:]):
        for p in la:
            for q in lb:
                o.append(f'<path d="{curve(p, q)}" fill="none" stroke="#FFFFFF" stroke-opacity=".085"/>')
    hops, hop_s = len(layers) - 1, .8
    cyc = hop_s * hops + 2.6
    halos = []
    for r in range(routes):
        route, begin, col = [rng.choice(layer) for layer in layers], r * cyc / routes, [C["v"], C["p"], C["a"]][r % 3]
        for h in range(hops):
            s, e = h * hop_s / cyc, (h + 1) * hop_s / cyc
            o.append(hop(curve(route[h], route[h + 1]), s, e, cyc, begin, col))
            n = route[h + 1]
            halos.append(flash(f'<circle cx="{n[0]:.1f}" cy="{n[1]:.1f}" r="15"', e, cyc, begin, col))
    o += halos
    for layer in layers:
        for x, y in layer:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{C["bg0"]}" stroke="{C["fg"]}" stroke-opacity=".55" stroke-width="1.1"/>')
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.8" fill="{C["fg"]}"/>')
    return o


def trace(x0: float, w: float, y: float, amp: float, spikes: list[float], rng: random.Random, periods: int = 1) -> str:
    """Schematic membrane potential: sub-threshold rise, action potential, reset. Repeated `periods` times."""
    sp, pts, last, x, i = sorted(spikes), [], -40.0, 0.0, 0
    while x < w:
        if i < len(sp) and x >= sp[i]:
            s = sp[i]
            pts += [(s, -amp), (s + 2.5, amp * .22), (s + 9, 0.0)]
            last, x, i = s + 9, s + 12, i + 1
            continue
        nxt = sp[i] if i < len(sp) else w + 40
        pts.append((x, -amp * .38 * ((x - last) / max(1.0, nxt - last)) ** 1.6 + rng.gauss(0, amp * .025)))
        x += 5
    return "M" + " L".join(f"{x0+k*w+a:.1f},{y+b:.1f}" for k in range(periods) for a, b in pts)


def pill_width(text: str, size: float, pad: float) -> float:
    return len(text) * size * CHAR + 2 * pad


# ======================================================================== hero
def orbits(cx: float, cy: float, rng: random.Random) -> list[str]:
    """Thin rotating ellipses with a lit satellite each: the archive motif around the network."""
    o = []
    for k, (rx, ry, rot, dur, dash) in enumerate([(250, 92, -18, 60, ""), (215, 150, 24, 80, ""), (285, 60, 6, 46, "3 9")]):
        o.append(f'<g class="orb" style="transform-origin:{cx}px {cy}px;animation-duration:{dur}s;animation-direction:{"reverse" if k % 2 else "normal"}">'
                 f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" fill="none" stroke="#FFFFFF" '
                 f'stroke-opacity="{.18 if k == 1 else .1}" stroke-dasharray="{dash}"/>')
        a = rng.uniform(0, 2 * math.pi)
        px = cx + rx * math.cos(a) * math.cos(math.radians(rot)) - ry * math.sin(a) * math.sin(math.radians(rot))
        py = cy + rx * math.cos(a) * math.sin(math.radians(rot)) + ry * math.sin(a) * math.cos(math.radians(rot))
        o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.6" fill="{C["fg"]}" filter="url(#gl)"/></g>')
    return o


def hero() -> str:
    rng, H = random.Random(SEED), 440
    cyc = ROTATE_SLOT * len(ROTATING)
    on = ROTATE_SLOT / cyc * 100
    o = [defs(), f"<style>{DRIFT}.pd{{animation:pd 2.4s ease-in-out infinite}}@keyframes pd{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}"
                 f".orb{{animation:orb 60s linear infinite}}@keyframes orb{{to{{transform:rotate(360deg)}}}}"
                 f".r{{opacity:0;animation:r {cyc:.1f}s linear infinite}}@keyframes r{{0%{{opacity:0}}3%{{opacity:1}}{on-3:.1f}%{{opacity:1}}{on:.1f}%{{opacity:0}}100%{{opacity:0}}}}{RM}</style>"]
    o += panel("cp", 0, 0, W, H, [(1020, 210, 210, C["fg"], .5, "b1"), (160, 470, 150, C["fg"], .25, "b2")])
    o.append(f'<line x1="72" x2="{W-72}" y1="58" y2="58" stroke="#FFFFFF" stroke-opacity=".08"/>')
    o.append(f'<text x="72" y="42" font-family="{MONO}" font-size="12.5" letter-spacing="1.5" fill="{C["muted"]}">{esc(ARCHIVE)}</text>')
    o.append(f'<text x="{W-72}" y="42" text-anchor="end" font-family="{MONO}" font-size="12.5" letter-spacing="1.5" fill="{C["muted"]}">github.com/AxelNoun</text>')
    o.append(f'<text x="72" y="108" font-family="{MONO}" font-size="13.5" letter-spacing="3" fill="{C["v"]}">{KICKER}</text>')
    o.append(f'<text x="70" y="172" font-family="{SANS}" font-size="44" font-weight="200" letter-spacing="9" fill="{C["fg"]}">{NAME.upper()}</text>')
    o.append(f'<text x="72" y="226" font-family="{SERIF}" font-size="31" font-style="italic" fill="{C["fg"]}">{TAGLINE}</text>')
    for i, line in enumerate(ROTATING):
        o.append(f'<text class="r" style="animation-delay:{i*ROTATE_SLOT:.1f}s" x="72" y="270" font-family="{SANS}" font-size="19" font-weight="300" fill="{C["p"]}">{esc(line)}</text>')
    pw = pill_width(OPEN_TO, 16, 22) + 22
    o.append(f'<rect x="72" y="318" width="{pw:.0f}" height="42" rx="6" fill="{C["bg0"]}" fill-opacity=".6" stroke="#FFFFFF" stroke-opacity=".32"/>')
    o.append(f'<circle class="pd" cx="96" cy="339" r="4.5" fill="{C["a"]}" filter="url(#gl)"/>')
    o.append(f'<text x="112" y="345" font-family="{SANS}" font-size="16" fill="{C["fg"]}">{esc(OPEN_TO)}</text>')
    o.append(f'<line x1="72" x2="{W-72}" y1="{H-40}" y2="{H-40}" stroke="#FFFFFF" stroke-opacity=".08"/>')
    o.append(f'<text x="72" y="{H-16}" font-family="{MONO}" font-size="12.5" letter-spacing="1" fill="{C["faint"]}">Now: an open spiking model to test whether consciousness starts in the brainstem or the cortex</text>')
    o += orbits(1030, 214, random.Random(SEED + 9))
    o += network(rng, [(870, 3), (980, 4), (1090, 4), (1200, 3)], 84, 344, 7)
    return svg(W, H, f"{NAME}. {KICKER.capitalize()}. {TAGLINE} {' / '.join(ROTATING)}. {OPEN_TO}.", o)


# ==================================================================== counters
def counters(merged: int | None, opened: int | None, projects: int | None, updated: str | None) -> str:
    """Four tiles. The first three numbers come from the GitHub API through tools/live.py; None draws a dash."""
    rng, H, tw, gap = random.Random(SEED + 1), 190, 305, 20
    show = lambda v: "–" if v is None else str(v)
    tiles = [(show(merged), "", "PRs merged upstream", f"updated {updated}" if updated else "first refresh pending"),
             (show(opened), "", "PRs in review", "open in other people’s projects"),
             (show(projects), "", "open-source projects", "each merge reviewed by maintainers"),
             (f"{SPEEDUP[0]}→{SPEEDUP[1]}", " tok/s", "Qwen3.5 decode", "ExecuTorch MLX · PR #20685")]
    o = [defs(), f"<style>.tk{{fill:#FFFFFF;opacity:.16;animation:tk 4.2s linear infinite}}@keyframes tk{{0%{{fill:{C['a']};opacity:1}}8%{{fill:{C['p']};opacity:1}}30%{{fill:{C['v']};opacity:.7}}60%,100%{{fill:#FFFFFF;opacity:.16}}}}"
                 f".rg{{fill:none;stroke:{C['p']};stroke-width:1.6;transform-box:fill-box;transform-origin:center;animation:rg 3.3s ease-out infinite}}@keyframes rg{{0%{{transform:scale(.15);opacity:.9}}100%{{transform:scale(1);opacity:0}}}}"
                 f".nd{{fill:{C['v']};opacity:.45;animation:nd 4s linear infinite}}@keyframes nd{{0%{{fill:{C['a']};opacity:1}}18%{{fill:{C['v']};opacity:.45}}100%{{opacity:.45}}}}"
                 f".gr{{transform-box:fill-box;transform-origin:left center;animation:gr 3.4s ease-in-out infinite}}@keyframes gr{{0%,12%{{transform:scaleX({SPEEDUP[0]/SPEEDUP[1]:.4f})}}55%,100%{{transform:scaleX(1)}}}}{RM}</style>"]
    for i, (big, unit, lab, note) in enumerate(tiles):
        x = i * (tw + gap)
        o += panel(f"c{i}", x, 0, tw, H)
        o.append(f'<text x="{x+26}" y="92" font-family="{SANS}" font-size="62" font-weight="300" fill="{C["fg"]}">{esc(big)}'
                 f'<tspan font-size="20" font-weight="400" fill="{C["muted"]}">{esc(unit)}</tspan></text>')
        o.append(f'<text x="{x+28}" y="128" font-family="{SANS}" font-size="15.5" letter-spacing="1.6" fill="{C["fg"]}" fill-opacity=".9">{esc(lab.upper())}</text>')
        o.append(f'<text x="{x+28}" y="158" font-family="{SANS}" font-size="14" fill="{C["faint"]}">{esc(note)}</text>')
        gx, gy = x + tw - 62, 58                       # centre of the small animation of each tile
        if i == 0:                                     # a spike train
            tx = x + 176
            while tx < x + tw - 24:
                h = rng.choice([14, 22, 30])
                o.append(f'<rect class="tk" x="{tx:.1f}" y="{gy-h/2:.1f}" width="2.6" height="{h}" rx="1.3" style="animation-delay:{(tx-x-176)/105*2.4-4.2:.2f}s"/>')
                tx += rng.uniform(6, 14)
        elif i == 1:                                   # review requests going out
            for k in range(3):
                o.append(f'<circle class="rg" cx="{gx}" cy="{gy}" r="30" style="animation-delay:{k*1.1-3.3:.1f}s"/>')
            o.append(f'<circle cx="{gx}" cy="{gy}" r="4.5" fill="{C["a"]}" filter="url(#gl)"/>')
        elif i == 2:                                   # one node per project, capped so the ring stays legible
            n = max(3, min(projects or 12, 20))
            for k in range(n):
                ang = -math.pi / 2 + k * 2 * math.pi / n
                o.append(f'<circle class="nd" cx="{gx+30*math.cos(ang):.1f}" cy="{gy+30*math.sin(ang):.1f}" r="3.6" style="animation-delay:{k*4/n-4:.2f}s"/>')
            o.append(f'<circle cx="{gx}" cy="{gy}" r="5" fill="url(#g1)"/>')
        else:                                          # the faster decode bar grows past the old one
            bx, by = x + tw - 108, 20                  # above the number: "73→80 tok/s" fills the tile width
            o.append(f'<rect x="{bx}" y="{by}" width="{SPEEDUP[0]:.0f}" height="5" rx="2.5" fill="#FFFFFF" fill-opacity=".22"/>')
            o.append(f'<rect class="gr" x="{bx}" y="{by+10}" width="{SPEEDUP[1]:.0f}" height="5" rx="2.5" fill="url(#g1)"/>')
    label = "; ".join(f"{b}{u} {l}" for b, u, l, _ in tiles) + (f". Updated {updated}." if updated else "")
    return svg(W, H, label, o)


# ======================================================================== tags
def tag(text: str, hot: bool) -> str:
    w = math.ceil(pill_width(text, 17, 24))
    o = [defs()]
    if hot:
        o.append(f'<rect x=".75" y=".75" width="{w-1.5}" height="44.5" rx="6" fill="{C["fg"]}"/>')
    else:
        o.append(f'<rect x=".75" y=".75" width="{w-1.5}" height="44.5" rx="6" fill="{C["bg0"]}" stroke="#FFFFFF" stroke-opacity=".32" stroke-width="1.2"/>')
    o.append(f'<text x="{w/2:.1f}" y="29" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="{500 if hot else 400}" fill="{C["bg0"] if hot else C["fg"]}">{esc(text)}</text>')
    return svg(w, 46, text, o)


# ==================================================================== triptych
def triptych() -> str:
    rng, H, pw, gap = random.Random(SEED + 2), 440, 413, 20
    heads = [("NEUROSCIENCE", "Listening to neurons", "extracellular spikes, channel by channel"),
             ("NEUROMORPHIC", "Compute only on events", "cores stay idle until a spike arrives"),
             ("AI", "Route tokens, sort by expert", "grouped by expert: one matmul each")]
    TW, SCROLL = 300, 7.0                             # visible trace width, seconds per scroll
    o = [defs(), f"<style>{DRIFT}.st{{fill:#FFFFFF;opacity:.22;animation:st 2.8s linear infinite}}@keyframes st{{0%{{fill:{C['a']};opacity:1}}14%{{fill:#FFFFFF;opacity:.22}}100%{{opacity:.22}}}}"
                 f".sc{{animation:sc {SCROLL}s linear infinite}}@keyframes sc{{to{{transform:translateX(-{TW}px)}}}}{RM}</style>"]
    for i, (kick, title, cap) in enumerate(heads):
        x = i * (pw + gap)
        o += panel(f"t{i}", x, 0, pw, H, [(x + pw - 60, 60, 120, [C["v"], C["p"], C["v"]][i], .26, "b1")])
        o.append(f'<text x="{x+28}" y="44" font-family="{SANS}" font-size="13.5" letter-spacing="3" fill="{C["muted"]}">{kick}</text>')
        o.append(f'<text x="{x+28}" y="76" font-family="{SANS}" font-size="24" font-weight="600" fill="{C["fg"]}">{esc(title)}</text>')
        o.append(f'<text x="{x+28}" y="{H-26}" font-family="{SANS}" font-size="15" fill="{C["muted"]}">{esc(cap)}</text>')
    # --- A: a probe records five channels; traces scroll past the recording sites
    o.append(f'<rect x="40" y="104" width="18" height="276" rx="9" fill="#FFFFFF" fill-opacity=".06" stroke="#FFFFFF" stroke-opacity=".22"/>')
    for k in range(12):
        o.append(f'<circle class="st" cx="{45 if k % 2 else 53}" cy="{120+k*22}" r="2.6" style="animation-delay:{-rng.uniform(0, 2.8):.2f}s"/>')
    o.append(f'<clipPath id="tr"><rect x="84" y="96" width="{TW}" height="292"/></clipPath><g clip-path="url(#tr)">')
    for k in range(5):
        spikes = sorted(rng.uniform(20, TW - 20) for _ in range(rng.randint(2, 4)))
        spikes = [s for j, s in enumerate(spikes) if j == 0 or s - spikes[j - 1] > 30]
        o.append(f'<path class="sc" d="{trace(84, TW, 150+k*54, 30, spikes, rng, periods=2)}" fill="none" stroke="{[C["v"], C["p"], C["a"]][k % 3]}" stroke-width="1.7" stroke-linejoin="round"/>')
    o.append('</g>')
    # --- B: a spike wanders across a 4 x 4 grid of cores; only the core it reaches lights up
    S, G, x0 = 54, 16, pw + gap + (pw - (4 * 54 + 3 * 16)) / 2
    centre = lambda cell: (x0 + cell[0] * (S + G) + S / 2, 108 + cell[1] * (S + G) + S / 2)
    for r in range(4):
        for k in range(4):
            o.append(f'<rect x="{x0+k*(S+G):.1f}" y="{108+r*(S+G)}" width="{S}" height="{S}" rx="13" fill="#FFFFFF" fill-opacity=".05" stroke="#FFFFFF" stroke-opacity=".14"/>')
    walk = [(1, 1)]
    while len(walk) < 9:
        cx, cy = walk[-1]
        nxt = rng.choice([(cx + dx, cy + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= cx + dx < 4 and 0 <= cy + dy < 4])
        if nxt not in walk[-2:]:
            walk.append(nxt)
    cyc = .5 * (len(walk) - 1) + 1.5
    for h in range(len(walk) - 1):
        p, q = centre(walk[h]), centre(walk[h + 1])
        s, e = h * .5 / cyc, (h + 1) * .5 / cyc
        col = [C["a"], C["p"], C["v"]][h % 3]
        o.append(f'<rect x="{q[0]-S/2:.1f}" y="{q[1]-S/2:.1f}" width="{S}" height="{S}" rx="13" fill="{col}" opacity="0"><animate attributeName="opacity" values="0;0;.75;0;0" '
                 f'keyTimes="0;{max(e-.01, 0):.4f};{e:.4f};{min(e+.12, .999):.4f};1" dur="{cyc:.2f}s" repeatCount="indefinite"/></rect>')
        o.append(hop(f"M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}", s, e, cyc, 0, C["fg"], 3.8))
    # --- C: tokens go through the router, then to their expert
    x0 = 2 * (pw + gap)
    words, router = ["neurons", "fire", "only", "when", "input", "crosses"], (x0 + 214, 236)
    experts = [(x0 + 318, 112 + j * 66) for j in range(4)]
    ecol = [C["v"], C["p"], C["a"], C["fg"]]
    assign = [0, 2, 1, 3, 0, 2]
    cyc = len(words) * .55 + 2.2
    for j, (ex, ey) in enumerate(experts):
        o.append(f'<path d="{curve(router, (ex, ey+20))}" fill="none" stroke="#FFFFFF" stroke-opacity=".10"/>')
    for k, word in enumerate(words):
        ty = 116 + k * 42
        o.append(f'<path d="{curve((x0+118, ty), router)}" fill="none" stroke="#FFFFFF" stroke-opacity=".10"/>')
        o.append(f'<rect x="{x0+28}" y="{ty-15}" width="90" height="30" rx="15" fill="#FFFFFF" fill-opacity=".06" stroke="#FFFFFF" stroke-opacity=".16"/>')
        o.append(f'<text x="{x0+73}" y="{ty+5}" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{C["fg"]}">{word}</text>')
        e_id, begin = assign[k], k * .55
        o.append(hop(curve((x0 + 118, ty), router), 0, .5 / cyc, cyc, begin, ecol[e_id]))
        o.append(hop(curve(router, (experts[e_id][0], experts[e_id][1] + 20)), .5 / cyc, 1.0 / cyc, cyc, begin, ecol[e_id]))
    for j, (ex, ey) in enumerate(experts):
        o.append(f'<rect x="{ex}" y="{ey}" width="68" height="40" rx="12" fill="{C["bg1"]}" stroke="{ecol[j]}" stroke-width="1.6"/>')
        o.append(f'<text x="{ex+34}" y="{ey+26}" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{C["fg"]}">E{j}</text>')
    o.append(f'<circle cx="{router[0]}" cy="{router[1]}" r="24" fill="{C["bg1"]}" stroke="url(#g1)" stroke-width="1.8"/>')
    o.append(f'<text x="{router[0]}" y="{router[1]+5}" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{C["fg"]}">router</text>')
    return svg(W, H, "Three animated panels: a probe recording spikes channel by channel; a neuromorphic chip whose cores wake only "
               "when a spike arrives; a mixture-of-experts router sending tokens to experts.", o)


# ===================================================================== divider
def divider() -> str:
    H = 36
    o = [defs(), f'<rect x="0" y="17.5" width="{W}" height="1" fill="#FFFFFF" opacity=".18"/>',
         f'<circle cy="18" r="4" fill="{C["fg"]}" filter="url(#gl)"><animate attributeName="cx" from="-10" to="{W+10}" dur="6s" repeatCount="indefinite"/></circle>']
    return svg(W, H, "", o)


# ======================================================================= cards
def glyph(kind: str, gx: float, gy: float, rng: random.Random) -> list[str]:
    o, cols = [], [C["v"], C["p"], C["a"]]
    if kind == "heat":                                 # activity map of a layer
        for r in range(4):
            for k in range(5):
                o.append(f'<rect class="gh" x="{gx-52+k*22}" y="{gy-42+r*22}" width="17" height="17" rx="5" fill="{rng.choice(cols)}" style="animation-delay:{-rng.uniform(0, 4):.2f}s"/>')
    elif kind == "cloud":                              # twelve tests, crossed out one after the other
        for k in range(12):
            cx, cy = gx - 45 + (k % 4) * 30, gy - 30 + (k // 4) * 30
            o.append(f'<circle cx="{cx}" cy="{cy}" r="8" fill="none" stroke="#FFFFFF" stroke-opacity=".35" stroke-width="1.3"/>')
            o.append(f'<line class="gx" x1="{cx-5.5}" y1="{cy+5.5}" x2="{cx+5.5}" y2="{cy-5.5}" stroke="{cols[k % 3]}" style="animation-delay:{k*.28-7:.2f}s"/>')
    elif kind == "mol":                                # a ring with an electron going round
        pts = [(gx + 34 * math.cos(math.pi / 6 + j * math.pi / 3), gy + 34 * math.sin(math.pi / 6 + j * math.pi / 3)) for j in range(6)]
        o.append(f'<path d="M{" L".join(f"{x:.1f},{y:.1f}" for x, y in pts)} Z" fill="none" stroke="#FFFFFF" stroke-opacity=".3" stroke-width="1.4"/>')
        o.append(f'<path d="M{pts[0][0]:.1f},{pts[0][1]:.1f} L{pts[0][0]+26:.1f},{pts[0][1]+15:.1f}" stroke="#FFFFFF" stroke-opacity=".3" stroke-width="1.4"/>')
        for j, (x, y) in enumerate(pts):
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{C["bg1"]}" stroke="{cols[j % 3]}" stroke-width="1.6"/>')
        ring = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
        o.append(f'<circle r="3.6" fill="{C["a"]}" filter="url(#gl)"><animateMotion dur="6s" repeatCount="indefinite" path="{ring}"/></circle>')
    elif kind == "circuit":                            # an excitatory-inhibitory loop, one bead per projection
        tri = f"M{gx:.1f},{gy-46:.1f} L{gx+26:.1f},{gy-4:.1f} L{gx-26:.1f},{gy-4:.1f} Z"
        ways = [(f"M{gx-62:.1f},{gy-18:.1f} L{gx-20:.1f},{gy-18:.1f}", cols[0], 0.0),
                (f"M{gx-8:.1f},{gy-4:.1f} L{gx-8:.1f},{gy+22:.1f}", cols[0], 1.2),
                (f"M{gx+8:.1f},{gy+22:.1f} L{gx+8:.1f},{gy-4:.1f}", cols[2], 2.4)]
        # same frame as a plate, and the drawing enlarged to fill it
        o.append('<rect x="452.5" y="14.5" width="163" height="163" rx="10" fill="#FFFFFF" fill-opacity=".03" stroke="#FFFFFF" stroke-opacity=".12"/>')
        o.append(f'<g transform="translate(534 96) scale(1.5) translate({-(gx-6):.1f} {-gy:.1f})">')
        for path, _, _ in ways:
            o.append(f'<path d="{path}" fill="none" stroke="#FFFFFF" stroke-opacity=".3" stroke-width="1.4"/>')
        o.append(f'<path d="{tri}" fill="{C["bg1"]}" stroke="{cols[0]}" stroke-width="1.8" stroke-linejoin="round"/>')
        o.append(f'<circle cx="{gx:.1f}" cy="{gy+40:.1f}" r="18" fill="{C["bg1"]}" stroke="{cols[2]}" stroke-width="1.8"/>')
        for path, col, delay in ways:
            o.append(f'<circle r="3.6" fill="{col}" filter="url(#gl)"><animateMotion dur="3.6s" begin="-{delay:.1f}s" repeatCount="indefinite" path="{path}"/></circle>')
        o.append("</g>")
    elif kind == "fork":                               # one cortex, two candidate roles for the brainstem below it
        o.append('<rect x="452.5" y="14.5" width="163" height="163" rx="10" fill="#FFFFFF" fill-opacity=".03" stroke="#FFFFFF" stroke-opacity=".12"/>')
        top, low = 52.0, 140.0
        o.append(f'<rect x="478" y="{top-14:.0f}" width="112" height="28" rx="14" fill="{C["bg1"]}" stroke="#FFFFFF" stroke-opacity=".45" stroke-width="1.6"/>')
        for x, col, delay in ((502.0, cols[0], 0.0), (566.0, cols[2], 1.5)):
            path = f"M{x:.1f},{low-17:.1f} L{x:.1f},{top+14:.1f}"
            o.append(f'<path d="{path}" fill="none" stroke="#FFFFFF" stroke-opacity=".3" stroke-width="1.4"/>')
            o.append(f'<circle cx="{x:.1f}" cy="{low:.1f}" r="17" fill="{C["bg1"]}" stroke="{col}" stroke-width="1.8"/>')
            o.append(f'<circle r="3.6" fill="{col}" filter="url(#gl)"><animateMotion dur="3s" begin="-{delay:.1f}s" repeatCount="indefinite" path="{path}"/></circle>')
        for x, letter in ((502.0, "A"), (566.0, "B")):
            o.append(f'<text x="{x:.1f}" y="{low+5.5:.1f}" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="600" fill="{C["fg"]}">{letter}</text>')
    else:                                              # lines of text being measured
        for r, wd in enumerate([96, 70, 104, 54, 84]):
            o.append(f'<rect x="{gx-52}" y="{gy-40+r*19}" width="{wd}" height="6" rx="3" fill="#FFFFFF" fill-opacity=".12"/>')
            o.append(f'<rect class="gt" x="{gx-52}" y="{gy-40+r*19}" width="{wd}" height="6" rx="3" fill="{cols[r % 3]}" style="animation-delay:{r*.5-6:.1f}s"/>')
    return o


def card(cd: dict) -> str:
    rng, CW, H = random.Random(SEED + len(cd["slug"])), 630, 262
    o = [defs(), f"<style>.gh{{opacity:.25;animation:gh 4s ease-in-out infinite}}@keyframes gh{{0%,100%{{opacity:.2}}40%{{opacity:1}}}}"
                 f".gx{{stroke-width:1.8;stroke-linecap:round;stroke-dasharray:16;stroke-dashoffset:16;animation:gx 7s linear infinite}}@keyframes gx{{0%{{stroke-dashoffset:16}}6%{{stroke-dashoffset:0}}82%{{stroke-dashoffset:0}}88%,100%{{stroke-dashoffset:16}}}}"
                 f".gt{{transform-box:fill-box;transform-origin:left center;animation:gt 6s ease-in-out infinite}}@keyframes gt{{0%{{transform:scaleX(0)}}30%,80%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}{RM}</style>"]
    o += panel("cp", 0, 0, CW, H, [(540, 70, 110, C["v"], .30, "")])
    o.append(f'<text x="34" y="50" font-family="{SANS}" font-size="13" letter-spacing="2.4" fill="{C["muted"]}">{esc(cd["tag"])}</text>')
    o.append(f'<text x="33" y="96" font-family="{SANS}" font-size="35" font-weight="600" fill="{C["fg"]}">{esc(cd["title"])}</text>')
    for i, line in enumerate(cd["desc"]):
        o.append(f'<text x="34" y="{130+i*24}" font-family="{SANS}" font-size="16.5" fill="{C["muted"]}">{esc(line)}</text>')
    x = 34.0
    for chip in cd["chips"]:
        w = pill_width(chip, 14.5, 14)
        o.append(f'<rect x="{x:.1f}" y="208" width="{w:.1f}" height="32" rx="16" fill="#FFFFFF" fill-opacity=".07" stroke="#FFFFFF" stroke-opacity=".16"/>')
        o.append(f'<text x="{x+w/2:.1f}" y="229" text-anchor="middle" font-family="{SANS}" font-size="14.5" fill="{C["fg"]}">{esc(chip)}</text>')
        x += w + 8
    plate = os.path.join(os.path.dirname(OUT), "assets", "plates", f'{cd["slug"]}.jpg')
    if os.path.exists(plate):                          # a net-sculpture plate rendered by AXN Studio
        import base64
        b64 = base64.b64encode(open(plate, "rb").read()).decode()
        o.append(f'<clipPath id="pc"><rect x="452" y="14" width="164" height="164" rx="10"/></clipPath>'
                 f'<image clip-path="url(#pc)" x="452" y="14" width="164" height="164" href="data:image/jpeg;base64,{b64}"/>'
                 f'<rect x="452.5" y="14.5" width="163" height="163" rx="10" fill="none" stroke="#FFFFFF" stroke-opacity=".12"/>')
    else:
        o += glyph(cd["glyph"], 540, 78, rng)
    return svg(CW, H, f'{cd["title"]}: {" ".join(cd["desc"])}', o)


# ==================================================================== activity
def activity(days: list[dict] | None, total: int | None, updated: str | None) -> str:
    """GitHub contribution calendar as a spike raster: one row per weekday, one column per week."""
    H, x0, y0, cs, rs, P = 310, 112, 108, 21, 22, 9.0
    o = [defs(f'<linearGradient id="atr" x1="0" x2="1"><stop offset="0" stop-color="{C["p"]}" stop-opacity="0"/><stop offset="1" stop-color="{C["p"]}" stop-opacity=".18"/></linearGradient>'),
         f"<style>.k{{opacity:.85;animation:fk {P}s linear infinite}}@keyframes fk{{0%{{fill:#FFFFFF;opacity:1}}6%{{opacity:1}}12%{{fill:var(--c)}}45%,100%{{fill:var(--c);opacity:.6}}}}"
         f".cur{{animation:sw {P}s linear infinite}}@keyframes sw{{0%{{transform:translateX(0);opacity:0}}2%{{opacity:1}}97%{{opacity:1}}100%{{transform:translateX({53*cs}px);opacity:0}}}}{RM}</style>"]
    o += panel("cp", 0, 0, W, H, [(1160, 40, 150, C["v"], .22, "")])
    o.append(f'<text x="34" y="46" font-family="{SANS}" font-size="13.5" letter-spacing="3" fill="{C["muted"]}">ACTIVITY · LAST 12 MONTHS</text>')
    sub = f"{total:,} contributions, one spike per active day" if total is not None else "First refresh pending"
    o.append(f'<text x="34" y="78" font-family="{SANS}" font-size="24" font-weight="600" fill="{C["fg"]}">{esc(sub)}</text>')
    if updated:
        o.append(f'<text x="{W-34}" y="46" text-anchor="end" font-family="{SANS}" font-size="14" fill="{C["faint"]}">updated {esc(updated)}</text>')
    for r, lab in [(0, "Sun"), (1, "Mon"), (3, "Wed"), (5, "Fri")]:
        o.append(f'<text x="{x0-16}" y="{y0+r*rs+4}" text-anchor="end" font-family="{SANS}" font-size="12.5" fill="{C["faint"]}">{lab}</text>')
    for r in range(7):
        o.append(f'<line x1="{x0}" x2="{x0+53*cs}" y1="{y0+r*rs}" y2="{y0+r*rs}" stroke="#FFFFFF" stroke-opacity=".07"/>')
    if days:
        counts = sorted(d["count"] for d in days if d["count"] > 0) or [1]

        def colour(v: int) -> str:                    # quantile of the day among active days
            k = sum(1 for c in counts if c <= v) / len(counts)
            return C["v"] if k < .5 else (C["p"] if k < .85 else C["a"])

        first = dt.date.fromisoformat(days[0]["date"])
        start = first - dt.timedelta(days=(first.weekday() + 1) % 7)
        last_month = None
        for d in days:
            day = dt.date.fromisoformat(d["date"])
            col, row = (day - start).days // 7, (day.weekday() + 1) % 7
            x = x0 + col * cs + cs / 2
            if day.day <= 7 and day.month != last_month and row == 0:
                last_month = day.month
                o.append(f'<text x="{x-6:.1f}" y="{y0+6*rs+32}" font-family="{SANS}" font-size="12.5" fill="{C["faint"]}">{day.strftime("%b")}</text>')
            if d["count"] <= 0:
                continue
            h = min(18, 5 + 4 * math.log2(1 + d["count"]))
            cl = colour(d["count"])
            o.append(f'<rect class="k" style="--c:{cl};animation-delay:{(x-x0)/(53*cs)*P-P:.2f}s" x="{x-1.4:.1f}" y="{y0+row*rs-h/2:.1f}" width="2.8" height="{h:.1f}" rx="1.4" fill="{cl}"/>')
    o.append(f'<g class="cur"><rect x="{x0-60}" y="{y0-16}" width="60" height="{6*rs+32}" fill="url(#atr)"/><line x1="{x0}" x2="{x0}" y1="{y0-18}" y2="{y0+6*rs+18}" stroke="{C["p"]}" opacity=".8"/></g>')
    return svg(W, H, f"GitHub activity over the last 12 months as a spike raster: {total if total is not None else 'pending'} contributions.", o)


# ====================================================================== footer
def footer() -> str:
    rng, H = random.Random(SEED + 3), 250
    o = [defs(), f"<style>{DRIFT}{RM}</style>"]
    o += panel("cp", 0, 0, W, H, [(1040, 60, 160, C["p"], .22, "b2"), (240, 260, 150, C["v"], .22, "b1")])
    o.append(f'<text x="70" y="112" font-family="{SANS}" font-size="52" font-weight="300" fill="{C["fg"]}">Thanks for reading.</text>')
    o.append(f'<text x="72" y="160" font-family="{SERIF}" font-size="26" font-style="italic" fill="{C["p"]}">Let’s build things that compute only when something happens.</text>')
    o += network(rng, [(880, 2), (990, 3), (1100, 3), (1210, 2)], 40, 210, 5)
    return svg(W, H, "Thanks for reading. Let’s build things that compute only when something happens.", o)


# ------------------------------------------------------------------------ main
def write(name: str, content: str) -> None:
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


if __name__ == "__main__":
    write("hero.svg", hero())
    write("triptych.svg", triptych())
    write("divider.svg", divider())
    write("footer.svg", footer())
    for slug, text, hot in TAGS:
        write(f"tag-{slug}.svg", tag(text, hot))
    for cd in CARDS:
        write(f"card-{cd['slug']}.svg", card(cd))
    # tools/live.py owns these two: only draw placeholders when they are missing
    if not os.path.exists(os.path.join(OUT, "counters.svg")):
        write("counters.svg", counters(None, None, None, None))
    if not os.path.exists(os.path.join(OUT, "activity.svg")):
        write("activity.svg", activity(None, None, None))
    print("ok", sorted(n for n in os.listdir(OUT) if "-dark" not in n and "-light" not in n))
