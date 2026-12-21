#!/usr/bin/env python3
"""Polarity diagrams: duplex A-B / A-A and MPO-12 TIA-568 methods A, B, C.

    python3 tools/illustrations/polarity.py public/media/illustrations

Writes polarnist-duplex-a-b.svg, polarnist-duplex-a-a.svg,
polarnist-mpo-a.svg, polarnist-mpo-b.svg, polarnist-mpo-c.svg.
"""
import os, sys

FONT = "Archivo,Arial,Helvetica,sans-serif"
INK, MUTE, LINE = "#13213a", "#56677f", "#d6e0ec"
HOUSING, CLIP, FERRULE = "#2a64c8", "#c9d3df", "#f4f1ea"
OK, BAD = "#1f8a4c", "#c3121a"
# TIA-598 fibre colours, positions 1..12
TIA = ["#1f6fd1", "#f08a24", "#2ca24a", "#8a5a2b", "#8c99a6", "#ffffff",
       "#d71920", "#1d1d1d", "#f5cf1d", "#7d3fb8", "#f08fb0", "#3fc6d6"]
TIA_NAMES = ["синій", "помаранчевий", "зелений", "коричневий", "сірий", "білий",
             "червоний", "чорний", "жовтий", "фіолетовий", "рожевий", "бірюзовий"]
FIB_A, FIB_B = TIA[0], TIA[1]


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" font-family="{FONT}"><title>{title}</title>'
            f'<rect width="{w}" height="{h}" fill="#fff"/>{body}</svg>\n')


def text(x, y, s, size=16, fill=INK, weight=600, anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def lc(cx, cy, flip):
    """One LC simplex lying horizontally, ferrule outward. flip=False: ferrule to the left."""
    s = -1 if flip else 1
    X = lambda dx: cx + s * dx
    def rect(x0, x1, y0, y1, fill, rx=3, extra=""):
        a, b = sorted((X(x0), X(x1)))
        return f'<rect x="{a}" y="{cy + y0}" width="{b - a}" height="{y1 - y0}" rx="{rx}" fill="{fill}"{extra}/>'
    out = [rect(0, 16, -5, 5, FERRULE, 2, ' stroke="#b9b2a2" stroke-width="1"'),
           rect(14, 62, -13, 13, HOUSING),
           f'<polygon points="{X(22)},{cy - 13} {X(52)},{cy - 24} {X(56)},{cy - 20} {X(32)},{cy - 13}" fill="{HOUSING}"/>',
           f'<polygon points="{X(62)},{cy - 11} {X(118)},{cy - 6} {X(118)},{cy + 6} {X(62)},{cy + 11}" fill="{HOUSING}"/>']
    for k in range(5):
        x = X(72 + 10 * k)
        hh = 8.5 - 0.9 * k
        out.append(f'<line x1="{x}" y1="{cy - hh}" x2="{x}" y2="{cy + hh}" stroke="#000" stroke-opacity=".2" stroke-width="2"/>')
    return "".join(out)


def badge(x, y, letter):
    return (f'<rect x="{x - 12}" y="{y - 12}" width="24" height="24" rx="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + text(x, y + 6, letter, 16, INK, 800))


def duplex(cross):
    """cross=True: A-B (standard). End 2 is turned over, so A-B fibres run straight and A-A cross."""
    W, H = 760, 230
    ya, yb = 92, 156
    lx, rx = 34, W - 34               # ferrule tips
    b = []
    # end captions
    b.append(text(lx + 60, 30, "Кінець 1", 15, MUTE, 600))
    b.append(text(rx - 60, 30, "Кінець 2", 15, MUTE, 600))
    # fibres (under connectors)
    x0, x1 = lx + 118 + 6, rx - 118 - 6
    def fibre(y0, y1, col):
        mx = (x0 + x1) / 2
        d = f"M{lx + 110},{y0} L{x0},{y0} C{mx},{y0} {mx},{y1} {x1},{y1} L{rx - 110},{y1}"
        return (f'<path d="{d}" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="9" stroke-linecap="round"/>'
                f'<path d="{d}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
    # End 2 is drawn turned over, as a cord lying flat: B on top, A below.
    if cross:
        b.append(fibre(ya, ya, FIB_A)); b.append(fibre(yb, yb, FIB_B))
    else:
        b.append(fibre(ya, yb, FIB_A)); b.append(fibre(yb, ya, FIB_B))
    # connectors + duplex clip
    for x, flip in ((lx, False), (rx, True)):
        s = -1 if flip else 1
        cx0, cx1 = sorted((x + s * 34, x + s * 58))
        b.append(f'<rect x="{cx0}" y="{ya - 20}" width="{cx1 - cx0}" height="{yb - ya + 40}" rx="4" fill="{CLIP}"/>')
        b.append(lc(x, ya, flip)); b.append(lc(x, yb, flip))
        b.append(f'<rect x="{cx0}" y="{ya - 20}" width="{cx1 - cx0}" height="{yb - ya + 40}" rx="4" fill="none" stroke="#9aa8b8" stroke-width="1.5"/>')
        bx = x + s * 140
        top, bot = ("B", "A") if flip else ("A", "B")
        b.append(badge(bx, ya - 24, top)); b.append(badge(bx, yb + 26, bot))
        # Tx / Rx beside the ferrules
        tx = x - s * 6
        anchor = "end" if not flip else "start"
        b.append(text(tx, ya + 5, "Rx" if flip else "Tx", 14, MUTE, 700, anchor))
        b.append(text(tx, yb + 5, "Tx" if flip else "Rx", 14, MUTE, 700, anchor))
    # verdict in the middle
    mid = W / 2
    if cross:
        b.append(text(mid, 30, "Tx → Rx  ✓", 17, OK, 800))
    else:
        b.append(text(mid, 30, "Tx → Tx  ✗", 17, BAD, 800))
    b.append(text(mid, H - 14, "A → B,  B → A" if cross else "A → A,  B → B", 16, INK, 700))
    title = ("Дуплексний патчкорд A–B (стандартний): A на одному кінці з'єднано з B на іншому"
             if cross else "Дуплексний патчкорд A–A: A з'єднано з A, B з B")
    return svg(W, H, "".join(b), title)


def mpo(kind):
    """kind: 'A' straight 1-1, 'B' reversed 1-12, 'C' pair-wise flipped 1-2."""
    W, H = 300, 470
    top, step = 78, 28
    cw = 46
    lx0, rx0 = 40, W - 40 - cw
    ys = [top + i * step for i in range(12)]
    if kind == "A":
        dst = list(range(12))
    elif kind == "B":
        dst = [11 - i for i in range(12)]
    else:
        dst = [i + 1 if i % 2 == 0 else i - 1 for i in range(12)]
    b = []
    b.append(text(lx0 + cw / 2, 30, "Кінець 1", 14, MUTE, 600))
    b.append(text(rx0 + cw / 2, 30, "Кінець 2", 14, MUTE, 600))
    # connector bodies
    for x in (lx0, rx0):
        b.append(f'<rect x="{x}" y="{top - 26}" width="{cw}" height="{11 * step + 52}" rx="6" fill="#eef3f9" stroke="{INK}" stroke-width="2"/>')
    # key nub: key up on end 1 always; end 2 key up for B, key down for A and C
    key_up_2 = kind == "B"
    def key(x, up, outward):
        kx = x - 10 if outward == "left" else x + cw
        ky = top - 6 if up else ys[-1] - 22
        return f'<rect x="{kx}" y="{ky}" width="10" height="28" rx="2" fill="{INK}"/>'
    b.append(key(lx0, True, "left"))
    b.append(key(rx0, key_up_2, "right"))
    # fibres
    x0, x1 = lx0 + cw - 6, rx0 + 6
    mx = (x0 + x1) / 2
    for i in range(12):
        j = dst[i]
        d = f"M{x0},{ys[i]} C{mx},{ys[i]} {mx},{ys[j]} {x1},{ys[j]}"
        b.append(f'<path d="{d}" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="5.5" stroke-linecap="round"/>')
        b.append(f'<path d="{d}" fill="none" stroke="{TIA[i]}" stroke-width="3.5" stroke-linecap="round"/>')
    # position dots and numbers
    for i, y in enumerate(ys):
        src = dst.index(i)  # which fibre arrives at right position i
        for x, col in ((lx0 + cw - 12, TIA[i]), (rx0 + 12, TIA[src])):
            b.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{col}" stroke="{INK}" stroke-width="1.5"/>')
        b.append(text(lx0 + 16, y + 5, str(i + 1), 14, INK, 700))
        b.append(text(rx0 + cw - 16, y + 5, str(i + 1), 14, INK, 700))
    # key captions
    yk = top + 11 * step + 50
    b.append(text(lx0 + cw / 2, yk, "ключ ↑", 14, MUTE, 600))
    b.append(text(rx0 + cw / 2, yk, "ключ ↑" if key_up_2 else "ключ ↓", 14, MUTE, 600))
    rule = {"A": "1 → 1, 2 → 2 … 12 → 12", "B": "1 → 12, 2 → 11 … 12 → 1", "C": "1 → 2, 2 → 1 … 12 → 11"}[kind]
    b.append(text(W / 2, H - 10, rule, 15, INK, 700))
    title = {"A": "Полярність MPO тип A (пряма): волокно 1 з'єднано з позицією 1",
             "B": "Полярність MPO тип B (перевернута): волокно 1 з'єднано з позицією 12",
             "C": "Полярність MPO тип C (попарно перехрещена): волокно 1 з'єднано з позицією 2"}[kind]
    return svg(W, H, "".join(b), title)


# ---------- 3D view of a real LC duplex cord bent into a U, connector end faces toward the viewer ----------
import math
VIEW = (0.55, -1.25, 0.75)          # direction from the scene towards the viewer (front-right, above)

def _norm(v):
    l = math.sqrt(sum(c * c for c in v)); return tuple(c / l for c in v)

def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

_F = _norm(tuple(-c for c in VIEW))
_R = _norm(_cross(_F, (0, 0, 1)))
_U = _cross(_R, _F)
_V = _norm(VIEW)

def proj(p):
    return (sum(a * b for a, b in zip(p, _R)), -sum(a * b for a, b in zip(p, _U)))

def depth(p):
    return sum(a * b for a, b in zip(p, _V))

def shade(hexc, k):
    h = hexc.lstrip('#'); r, g, bb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    f = lambda v: max(0, min(255, int(v * k if k < 1 else v + (255 - v) * (k - 1))))
    return f"#{f(r):02x}{f(g):02x}{f(bb):02x}"

LIGHT = {(0, 0, 1): 1.35, (1, 0, 0): .72, (-1, 0, 0): .72, (0, -1, 0): 1.0, (0, 1, 0): .8, (0, 0, -1): .6}

def _box(x0, x1, y0, y1, z0, z1, col, taper=None):
    """Axis box; taper=(sx, sz) shrinks the +y end (for boots). Returns visible faces."""
    cx, cz = (x0 + x1) / 2, (z0 + z1) / 2
    def v(x, y, z):
        if taper and y == y1:
            return (cx + (x - cx) * taper[0], y, cz + (z - cz) * taper[1])
        return (x, y, z)
    faces = {
        (0, 0, 1): [v(x0, y0, z1), v(x1, y0, z1), v(x1, y1, z1), v(x0, y1, z1)],
        (0, 0, -1): [v(x0, y0, z0), v(x0, y1, z0), v(x1, y1, z0), v(x1, y0, z0)],
        (1, 0, 0): [v(x1, y0, z0), v(x1, y1, z0), v(x1, y1, z1), v(x1, y0, z1)],
        (-1, 0, 0): [v(x0, y0, z0), v(x0, y0, z1), v(x0, y1, z1), v(x0, y1, z0)],
        (0, -1, 0): [v(x0, y0, z0), v(x1, y0, z0), v(x1, y0, z1), v(x0, y0, z1)],
        (0, 1, 0): [v(x0, y1, z0), v(x0, y1, z1), v(x1, y1, z1), v(x1, y1, z0)],
    }
    out = []
    for n, pts in faces.items():
        if sum(a * b for a, b in zip(n, _V)) <= 0:
            continue
        c = shade(col, LIGHT[n])
        out.append((pts, c, shade(col, .6)))
    return out

def _ferrule(x, z, y0, y1, r, core):
    ring = lambda y: [(x + r * math.cos(t), y, z + r * math.sin(t)) for t in [2 * math.pi * i / 32 for i in range(32)]]
    side = ring(y0) + ring(y1)
    # silhouette of the barrel: hull in screen space
    pts2 = {proj(p): p for p in side}
    q = sorted(pts2)
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in q:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(q):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    hull = [pts2[k] for k in lo[:-1] + up[:-1]]
    face = [(x + r * math.cos(t), y0, z + r * math.sin(t)) for t in [2 * math.pi * i / 32 for i in range(32)]]
    corep = [(x + r * .42 * math.cos(t), y0 - .01, z + r * .42 * math.sin(t)) for t in [2 * math.pi * i / 24 for i in range(24)]]
    return [(hull, "#ddd6c6", "#b9b2a2"), (face, FERRULE, "#b9b2a2"), (corep, core, INK)]

def _lc_simplex(x, core):
    """LC simplex pointing -y; front face at y=0, latch on top (+z)."""
    w, h = 4.5, 4.5
    polys = []
    polys.append(_box(x - 2.0, x + 2.0, 12, 24, .5, 4.0, HOUSING, taper=(.6, .6)))      # boot
    polys.append(_box(x - w / 2, x + w / 2, 0, 12, 0, h, HOUSING))                    # housing
    lw = 1.5
    latch = [(x - lw, 1.2, h), (x + lw, 1.2, h), (x + lw, 7.6, h + 2.2), (x - lw, 7.6, h + 2.2)]
    polys.append([(latch, shade(HOUSING, 1.15), shade(HOUSING, .6))])
    polys.append(_ferrule(x, h / 2, -2.8, 0, .95, core))
    return polys

def duplex_iso(cross=False):
    """A-B duplex cord lying in a U; both duplex connectors point at the viewer, latches up.
    Looking at the end faces with latches up, A is on the left and B on the right on BOTH ends.
    The outer fibre runs from A of end 1 round the outside of the U to B of end 2, without crossing."""
    pitch = 6.25
    ends = {1: -20.0, 2: 20.0}
    zc = 2.25
    # fibre paths: (start x, end x, U radius, colour)
    def path(xs, xe, rs, re):
        pts = []
        side = lambda x: -1 if x < 0 else 1
        xr_s, xr_e = side(xs) * rs, side(xe) * re
        n = 12
        for i in range(n + 1):                      # leave boot, converge to zip cord
            t = i / n; s = t * t * (3 - 2 * t)
            pts.append((xs + (xr_s - xs) * s, 24 + 12 * t, zc))
        for i in range(1, 17):                     # left leg; A-A swaps lanes here
            t = i / 16; t = min(1, max(0, (t - .15) / .7)); t = t * t * (3 - 2 * t)
            pts.append((xr_s + (-re - xr_s) * t if xr_s < 0 else xr_s, 36 + 18 * i / 16, zc))
        for i in range(1, 49):                     # U turn, centre (0, 54)
            a = math.pi - math.pi * i / 48
            r = re
            pts.append(((r if xr_s < 0 else -r) * math.cos(a), 54 + r * math.sin(a), zc))
        for i in range(1, 9):
            pts.append((xr_e, 54 - 18 * i / 8, zc))
        for i in range(1, n + 1):
            t = i / n; s = t * t * (3 - 2 * t)
            pts.append((xr_e + (xe - xr_e) * s, 36 - 12 * t, zc))
        return pts
    xa1, xb1 = ends[1] - pitch / 2, ends[1] + pitch / 2
    xa2, xb2 = ends[2] - pitch / 2, ends[2] + pitch / 2
    if cross:   # fibres swap lanes on the way: A -> A, B -> B
        cables = [(path(xa1, xa2, 21.05, 18.95), FIB_A), (path(xb1, xb2, 18.95, 21.05), FIB_B)]
    else:
        cables = [(path(xa1, xb2, 21.05, 21.05), FIB_A), (path(xb1, xa2, 18.95, 18.95), FIB_B)]
    # connectors; the core colour shows which fibre is in which position
    parts = []
    for n, c in ends.items():
        polys = []
        for x, letter in ((c - pitch / 2, "A"), (c + pitch / 2, "B")):
            core = (FIB_A if letter == "A" else FIB_B) if (n == 1 or cross) else (FIB_B if letter == "A" else FIB_A)
            for grp in _lc_simplex(x, core):
                polys.append(grp)
        # duplex clip bridging the two housings behind the latches
        polys.append(_box(c - pitch / 2 - 2.6, c + pitch / 2 + 2.6, 8.2, 12, 4.5, 5.6, CLIP))
        parts.append((n, c, polys))
    # ---- fit to canvas ----
    allp = [p for cb, _ in cables for p in cb] + [pt for _, _, polys in parts for g in polys for poly, _, _ in g for pt in poly]
    xs = [proj(p)[0] for p in allp]; ys = [proj(p)[1] for p in allp]
    W, H = 760, 560
    top_pad, bot_pad = 70, 120
    k = min((W - 80) / (max(xs) - min(xs)), (H - top_pad - bot_pad) / (max(ys) - min(ys)))
    ox = W / 2 - (min(xs) + max(xs)) / 2 * k
    oy = top_pad - min(ys) * k
    S = lambda p: (proj(p)[0] * k + ox, proj(p)[1] * k + oy)
    poly_svg = lambda pts, fill, stroke: ('<polygon points="' + " ".join(f"{S(p)[0]:.1f},{S(p)[1]:.1f}" for p in pts)
                                          + f'" fill="{fill}" stroke="{stroke}" stroke-width="1" stroke-linejoin="round"/>')
    out = []
    # ---- cables: each split at x=0; on each side the cable nearer the viewer goes last ----
    cw = 2.0 * k
    def piece(pts, col):
        d = "M" + " L".join(f"{S(p)[0]:.1f},{S(p)[1]:.1f}" for p in pts)
        return (f'<path d="{d}" fill="none" stroke="#a8861e" stroke-width="{cw + 2.4:.1f}" stroke-linecap="butt" stroke-linejoin="round"/>'
                f'<path d="{d}" fill="none" stroke="#f1c232" stroke-width="{cw:.1f}" stroke-linecap="butt" stroke-linejoin="round"/>'
                f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{max(2.5, cw * .26):.1f}" stroke-linecap="butt" stroke-linejoin="round"/>')
    def halves(pts):
        # split where the cable comes back down the right leg; until then the inner cable is nearer
        top = max(range(len(pts)), key=lambda j: pts[j][1])
        i = next(j for j in range(top, len(pts)) if pts[j][1] <= 54)
        return pts[:i + 1], pts[i:]
    if cross:   # B is nearer on both legs after/before the swap: draw A, then B
        out.append(piece(cables[0][0], cables[0][1])); out.append(piece(cables[1][0], cables[1][1]))
    else:
        (o_l, o_r), (i_l, i_r) = halves(cables[0][0]), halves(cables[1][0])
        out.append(piece(o_l, cables[0][1])); out.append(piece(i_l, cables[1][1]))
        out.append(piece(i_r, cables[1][1])); out.append(piece(o_r, cables[0][1]))
    # ---- connectors ----
    labels = []
    for n, c, polys in sorted(parts, key=lambda t: t[1]):
        flat = [(sum(depth(p) for p in poly) / len(poly), poly, f, st) for g in polys for poly, f, st in g]
        # keep ferrule pieces in their own order (barrel, face, core) by nudging depth
        for i, (dd, poly, f, st) in enumerate(sorted(flat, key=lambda t: t[0])):
            out.append(poly_svg(poly, f, st))
        base = max(S((x, -2.8, -1.5))[1] for x in (c - pitch / 2, c + pitch / 2)) + 30
        for x, letter in ((c - pitch / 2, "A"), (c + pitch / 2, "B")):
            fx, fy = S((x, -2.8, 2.25))[0], base
            labels.append(badge(fx, fy, letter))
            labels.append(text(fx, fy + 34, "Tx" if letter == "A" else "Rx", 14, MUTE, 700))
        lx = (S((c - pitch / 2, -2.8, 2.25))[0] + S((c + pitch / 2, -2.8, 2.25))[0]) / 2
        labels.append(text(lx, base + 62, f"Кінець {n}", 15, MUTE, 600))
    out += labels
    if cross:
        out.append(text(W / 2, 30, "A → A,  B → B", 20, INK, 800))
        out.append(text(W / 2, 54, "волокна перехрещені", 14, BAD, 700))
        mx, my = S((ends[1], 45, zc))
        out.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="{3.6 * k:.1f}" fill="none" stroke="{BAD}" stroke-width="2.5" stroke-dasharray="7 5"/>')
        out.append(text(mx - 3.6 * k - 10, my + 5, "перехрещення", 15, BAD, 700, "end"))
        title = ("Дуплексний патчкорд A–A, покладений петлею: обидва конектори дивляться на нас, засувки догори. "
                 "Волокна по дорозі перехрещуються, тому A одного кінця приходить в A іншого")
    else:
        out.append(text(W / 2, 30, "A → B,  B → A", 20, INK, 800))
        out.append(text(W / 2, 54, "волокна не перехрещуються", 14, MUTE, 600))
        title = ("Дуплексний патчкорд A–B, покладений петлею: обидва конектори дивляться на нас, засувки догори. "
                 "Волокна йдуть паралельно, але A одного кінця приходить у B іншого")
    return svg(W, H, "".join(out), title)


def main(out):
    files = {"polarnist-duplex-a-b.svg": duplex(True),
             "polarnist-duplex-a-a.svg": duplex(False),
             "polarnist-duplex-a-b-petlia.svg": duplex_iso(),
             "polarnist-duplex-a-a-petlia.svg": duplex_iso(True)}
    for k in "ABC":
        files[f"polarnist-mpo-{k.lower()}.svg"] = mpo(k)
    for name, s in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(s)
        print(name)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "public/media/illustrations")
