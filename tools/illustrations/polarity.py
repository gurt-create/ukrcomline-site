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


def duplex_loop():
    """A-B duplex cord bent into a loop, both connector end faces towards the viewer.
    The fibres run side by side without crossing, yet A of one end lands in B of the other."""
    W, H = 660, 420
    fy, fh, d = 328, 40, 16           # face bottom, face height, depth offset
    w, gap = 42, 10
    ends = {1: 190, 2: 470}           # duplex centre x
    def pos(c):                       # A, B face left x
        return c - gap / 2 - w, c + gap / 2
    b = []
    # fibres first, behind boots
    (a1, b1), (a2, b2) = pos(ends[1]), pos(ends[2])
    fx = lambda x: x + w / 2 + d / 2
    y0 = fy - fh - d - 72
    cx = (fx(a1) + fx(b2)) / 2
    def arch(xl, xr, col):
        r = (xr - xl) / 2
        dd = f"M{xl},{fy - fh - d / 2} L{xl},{y0} A{r},{r} 0 0 1 {xr},{y0} L{xr},{fy - fh - d / 2}"
        return (f'<path d="{dd}" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="10" stroke-linecap="round"/>'
                f'<path d="{dd}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    b.append(arch(fx(a1), fx(b2), FIB_A))   # outer: A of end 1 -> B of end 2
    b.append(arch(fx(b1), fx(a2), FIB_B))   # inner: B of end 1 -> A of end 2
    for n, c in ends.items():
        xa, xb = pos(c)
        top = fy - fh
        # duplex clip behind housings
        b.append(f'<polygon points="{xa - 6 + d * .4},{top - d * .4} {xb + w + 6 + d * .4},{top - d * .4} {xb + w + 6 + d * .9},{top - d * .9 - 10} {xa - 6 + d * .9},{top - d * .9 - 10}" fill="{CLIP}" stroke="#9aa8b8" stroke-width="1.5"/>')
        for x, letter, col in ((xa, "A", FIB_A), (xb, "B", FIB_B)):
            bx = x + w / 2 + d / 2
            # boot
            b.append(f'<polygon points="{bx - 12},{top - d / 2} {bx + 12},{top - d / 2} {bx + 6},{y0 + 4} {bx - 6},{y0 + 4}" fill="{HOUSING}"/>')
            for k in range(4):
                yy = top - d / 2 - 14 - k * 14
                hw = 11 - k * 1.3
                b.append(f'<line x1="{bx - hw}" y1="{yy}" x2="{bx + hw}" y2="{yy}" stroke="#000" stroke-opacity=".2" stroke-width="2"/>')
            # top face, side face, front face
            b.append(f'<polygon points="{x},{top} {x + w},{top} {x + w + d},{top - d} {x + d},{top - d}" fill="#5b8be0"/>')
            b.append(f'<polygon points="{x + w},{top} {x + w + d},{top - d} {x + w + d},{fy - d} {x + w},{fy}" fill="#1f4f9e"/>')
            b.append(f'<rect x="{x}" y="{top}" width="{w}" height="{fh}" fill="{HOUSING}"/>')
            # latch on top
            b.append(f'<polygon points="{x + 12},{top - 2} {x + w - 12},{top - 2} {x + w - 12 + d * .7},{top - d * .7 - 12} {x + 12 + d * .7},{top - d * .7 - 12}" fill="{HOUSING}" stroke="#1f4f9e" stroke-width="1.5"/>')
            # ferrule end-on with the fibre core coloured
            fcx, fcy = x + w / 2, top + fh / 2
            b.append(f'<circle cx="{fcx}" cy="{fcy}" r="11" fill="{FERRULE}" stroke="#b9b2a2" stroke-width="1.5"/>')
            b.append(f'<circle cx="{fcx}" cy="{fcy}" r="4.5" fill="{col if n == 1 else (FIB_B if letter == "A" else FIB_A)}" stroke="{INK}" stroke-width="1"/>')
            b.append(badge(fcx, fy + 26, letter))
            b.append(text(fcx, fy + 60, "Tx" if letter == "A" else "Rx", 14, MUTE, 700))
        b.append(text(c, fy + 86, f"Кінець {n}", 15, MUTE, 600))
    mid_y = y0 - 10
    b.append(text(cx, mid_y - 52, "Tx → Rx  ✓", 17, OK, 800))
    b.append(text(cx, mid_y - 24, "A → B,  B → A", 18, INK, 800))
    b.append(text(cx, mid_y + 4, "волокна не перехрещуються", 14, MUTE, 600))
    title = ("Дуплексний патчкорд A–B, зігнутий петлею: обидва торці дивляться на нас, "
             "волокна йдуть паралельно, але A одного кінця приходить у B іншого")
    return svg(W, H, "".join(b), title)


def main(out):
    files = {"polarnist-duplex-a-b.svg": duplex(True),
             "polarnist-duplex-a-a.svg": duplex(False),
             "polarnist-duplex-a-b-petlia.svg": duplex_loop()}
    for k in "ABC":
        files[f"polarnist-mpo-{k.lower()}.svg"] = mpo(k)
    for name, s in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(s)
        print(name)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "public/media/illustrations")
