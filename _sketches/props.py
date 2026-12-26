"""
The things in the drawings: the ruled panel, cards, bubbles, robots, phones, books. Each is a
function that draws onto a Sketch, with its origin noted. The look (see AGENTS.md, 4.1): heavy
brush outline, white paper, solid black masses, and fat "////" hatching standing on the *inner*
left and bottom edges of anything flat, as on the originals' posters and playing cards.
"""

from __future__ import annotations

import math
import random
from contextlib import contextmanager

from brush import INK, PAPER, SPOT, Sketch, ellipse_d, f, poly_d, rect_d

W, H = 400, 300  # every paper drawing


@contextmanager
def panel(sk: Sketch, specks: int = 22, avoid=()):
    """The poster every paper drawing sits in. Draw the scene inside the `with`: it is cut to
    the panel, and the ruled frame with its hatched edges goes on top at the end."""
    box = rect_d(5, 5, W - 10, H - 10)
    sk.fill(box, PAPER)
    with sk.clip(box):
        sk.specks(24, 16, W - 40, H - 44, specks, avoid)
        yield
    sk.hatch(f"M6 {H - 8} L6 8", depth=10, gap=3.5, w=2)
    sk.hatch(f"M10 {H - 6} L{W - 8} {H - 6}", depth=9.5, gap=3.7, w=2)
    sk.stroke(box, 3, light=0.2, press=0.12)
    sk.stroke(f"M4.6 {H - 4.4} L{W - 4.6} {H - 4.6}", 3.4, ends=(1, 1), press=0.15)


# ------------------------------------------------------------------ flat things


def card(sk: Sketch, w: float, h: float, r: float = 6, fill: str = PAPER, lw: float = 2.6, hatch: float = 6.5) -> None:
    """A sheet with rounded corners, hatched along its inner left and bottom edges (hatch=0 for
    none). Origin at its top left."""
    sk.fill(rect_d(0, 0, w, h, r), fill)
    if hatch and fill != INK:
        sk.hatch(f"M0.6 {f(h - r * 0.7)} L0.6 {f(r)}", depth=hatch, gap=3.3, w=1.7)
        sk.hatch(f"M{f(r * 0.5)} {f(h - 0.6)} L{f(w - r)} {f(h - 0.6)}", depth=hatch, gap=3.4, w=1.7)
    sk.stroke(rect_d(0, 0, w, h, r), lw, light=0.24)


def rules(sk: Sketch, x: float, y: float, widths, gap: float = 6, w: float = 1.8, color: str = INK) -> None:
    """Lines of writing, too small to read."""
    for i, n in enumerate(widths):
        sk.stroke(f"M{f(x)} {f(y + i * gap)} L{f(x + n)} {f(y + i * gap)}", w, color, ends=(0.9, 0.6), press=0.28)


def bubble(sk: Sketch, w: float, h: float, tail=(0.25, -8, 14), fill: str = PAPER, lw: float = 2.5, r: float = 13, hatch: float = 0) -> None:
    """A speech bubble, origin at its top left. tail = (where along the edge, 0-1; how far the
    tip leans; how far it hangs, negative for a tail on top)."""
    t, lean, drop = tail
    r = min(r, h / 2 - 1)
    k = r * 0.42
    x = w * t
    if drop >= 0:
        foot = f"H{f(x + 7)} C{f(x + 5)} {f(h + drop * 0.5)} {f(x + lean * 0.7)} {f(h + drop * 0.8)} {f(x + lean)} {f(h + drop)} C{f(x + lean * 0.5 - 1)} {f(h + drop * 0.6)} {f(x - 5)} {f(h + drop * 0.35)} {f(x - 6)} {f(h)}"
        head = ""
    else:
        foot = ""
        head = f"H{f(x - 7)} C{f(x - 5)} {f(drop * 0.5)} {f(x + lean * 0.7)} {f(drop * 0.8)} {f(x + lean)} {f(drop)} C{f(x + lean * 0.5 + 1)} {f(drop * 0.6)} {f(x + 5)} {f(drop * 0.35)} {f(x + 6)} 0"
    d = (
        f"M{f(r)} 0 {head} H{f(w - r)} C{f(w - k)} 0 {f(w)} {f(k)} {f(w)} {f(r)} V{f(h - r)} C{f(w)} {f(h - k)} {f(w - k)} {f(h)} {f(w - r)} {f(h)} "
        f"{foot} H{f(r)} C{f(k)} {f(h)} 0 {f(h - k)} 0 {f(h - r)} V{f(r)} C0 {f(k)} {f(k)} 0 {f(r)} 0 Z"
    )
    sk.fill(d, fill)
    if fill == INK:
        sk.mass(d)
        return
    if hatch:
        with sk.clip(d):
            sk.hatch(f"M0.6 {f(h - r * 0.8)} L0.6 {f(r)}", depth=hatch, gap=3.3, w=1.7)
            sk.hatch(f"M{f(r * 0.7)} {f(h - 0.8)} L{f(w - r)} {f(h - 0.8)}", depth=hatch, gap=3.4, w=1.7)
    sk.stroke(d, lw, light=0.24)


# ------------------------------------------------------------------ writing

# Shapes that belong to a script without spelling a word. Each glyph: (strokes, width). They
# sit in a box 8 high; for deva and bangla the head-line runs along y = 0.
_GLYPHS = {
    "deva": [
        ("M6 0 V8 M1 3.8 H6 M1.4 3.8 C-0.4 5 1.4 7 2.8 5.6", 7.4),
        ("M4.4 0 V8.2 M4.4 3.6 C2.4 1.6 0 3 0.7 4.8 C1.5 6.4 3.6 5.4 4.4 3.6 C6 2 8 3 7.2 5.4", 8.6),
        ("M6 0 V8 M6 3 C3 2.4 0.6 4 2.6 7.4", 7.2),
        ("M1 0 V3.4 C1 5.6 4 5.4 6 4.4 M6 0 V8", 7.2),
        ("M3 0 C5.4 1 5 4 1.8 4 L5.4 8.2", 6.4),
        ("M1 0 V4.6 H6 M1 4.6 C-0.6 5.6 1 7.2 2 5.6 M6 0 V8", 7.4),
        ("M1.6 0 V8", 3.2),
        ("M1.8 0 V8 M1.8 0 C1.4 -3.6 -3.4 -3.4 -4 -0.4", 3.6),
        ("M4 0 V2 C1 2 0.6 5 3 5.4 C6 5.8 5.4 9.2 1.8 8.4", 6.8),
    ],
    "bangla": [
        ("M6 0 V8 L0.8 4 L6 1.4", 7.6),
        ("M6 0 V8 M6 4 L1 2 C0 4 1 7 4 7.6", 7.4),
        ("M1 0 C1 3 5.6 3 5.6 5.6 C5.4 8.4 1.4 8.4 1 5.8 M7 0 V8", 8.4),
        ("M1.6 0 V8", 3.2),
        ("M4 0 V8 L0.4 4.4 L4 2 C6.4 1.6 8 3 7.4 5.4", 9),
        ("M5 0 C1 1 0 4 2.6 4.4 C6 5 5.6 8.4 1.6 8", 7),
    ],
    "tamil": [
        ("M1 0.6 V7.4 H7", 8.6),
        ("M1 1 V7.4 H6.6 V1", 8.6),
        ("M0 1.4 H7 M3.4 1.4 V8 M3.4 4 C0 2.6 -0.4 7 3 6.6 M3.4 4 C7 2 9 5.6 6.6 7.8", 10),
        ("M1 1 V7.4 H5 V4 C5 1.2 9 1.4 9 4.6 C9 7.4 7 8.6 5.4 7.6", 10.8),
        ("M1 6.6 C-0.8 4 1.2 1.6 3.2 3 C5 4.4 3 7.6 1.4 5.8 M3.4 3.2 C4 0.8 7.4 0.8 7.4 4 V8", 9.4),
        ("M1 3 C1 0.6 4.6 0.6 4.6 3.4 C4.6 6 1.2 6 1.4 3.6 M4.6 3 V7.6 H9 M9 1 V7.6", 10.8),
        ("M1.4 8 V1.4 H7 V7 L5 9.8", 8.6),
    ],
    "arabic": [
        ("M10 2 C10 5.4 8 5.4 7.4 3 C7.2 5.6 5.2 5.6 4.8 3 C4.6 5.6 2.4 5.8 0 5.4", 10),
        ("M1.4 -1.6 C1.8 1 1.2 3.4 1.4 5.8", 3.4),
        ("M0.6 1.8 C3 -0.4 6 1.6 9.4 1.2 C4 2 0.6 4.4 1.6 7.4 C2.6 10 7 10 9.4 8.4 M5.4 5.6 L5.6 5.8", 10.4),
        ("M5 2.6 C5.4 6 3 8.6 0 9.2", 5.6),
        ("M8.6 2 C9.6 8.4 1 9.4 1 3.4 M4.8 0.4 L5 0.6", 10),
        ("M6.4 4 C6.4 1.2 2.8 1.2 2.8 3.8 C2.8 5.8 6.4 5.8 6.4 4 C6.4 7.2 4 9.2 0.6 9.4", 7.4),
        ("M6 -2.4 C6.4 1 6 3.4 6 5.4 C5.4 9.4 1 9 1 5.2", 7.4),
    ],
    "latin": [
        ("M1 8 V3.2 M1 5 C2 2.8 5 2.8 5 5 V8", 6.8),
        ("M5 5.6 C5 2.4 0.8 2.6 0.8 5.6 C0.8 8.6 5 8.8 5 5.6 Z", 6.6),
        ("M1.2 0 V8", 3),
        ("M0.8 5.4 H5 C5 2 0.8 2.4 0.8 5.6 C0.8 8.6 4 8.6 5 7", 6.6),
        ("M1 8 V3.4 M1 5 C1.6 3.2 3 2.8 4 3.4", 5),
        ("M2.2 1 V6.8 C2.2 8.2 3.4 8.4 4.4 7.8 M0.4 3.2 H4.2", 5.6),
        ("M1 8 V3.4 M1 5 C1.8 2.8 4 2.8 4 5 V8 M4 5 C4.8 2.8 7.2 2.8 7.2 5 V8", 9),
        ("", 4),
        ("", 4),
    ],
}


def writing(sk: Sketch, script: str, x: float, y: float, width: float, size: float = 10, w: float = 1.7, color: str = INK, seed: int | None = None) -> None:
    """A line of writing-like marks, top left at (x, y), `size` tall. script: deva, bangla,
    tamil, latin, arabic. Not words, and not meant to be: check the result does not spell one."""
    rng = random.Random(seed) if seed is not None else sk.rng
    s = size / 8
    at, gap = x, 0.4
    words = []
    start = at
    left = rng.randint(2, 5)
    while True:
        g, gw = rng.choice(_GLYPHS[script])
        if at == start and gw < 4:
            continue  # a vowel sign, a bare stem or a space cannot begin a word
        if at + gw * s > x + width:
            break
        if g:
            with sk.at(at, y, s=s, lw=1):
                sk.stroke(g, w, color, ends=(0.9, 0.7), press=0.16)
        at += (gw + gap) * s
        left -= 1
        if left <= 0 and script != "latin":
            words.append((start, at))
            at += 3.4 * s
            start, left = at, rng.randint(2, 5)
    if start < at - 1:
        words.append((start, at))
    if script in ("deva", "bangla"):
        for a, b in words:
            if b - a > 3 * s:
                sk.stroke(f"M{f(a - 0.6 * s)} {f(y)} L{f(b)} {f(y)}", w * 1.05, color, ends=(0.9, 0.8), press=0.16)


# ------------------------------------------------------------------ anger


def burst(sk: Sketch, r: float, n: int = 11, inner: float = 0.66, fill: str = SPOT, lw: float = 2.4, squash: float = 0.86) -> None:
    """A shouted, spiked bubble centred on the origin: the toxic message."""
    pts, rng = [], sk.rng
    for i in range(n * 2):
        a = math.pi * i / n + rng.uniform(-0.07, 0.07) - 1.2
        rr = r * (rng.uniform(0.9, 1.14) if i % 2 == 0 else inner * rng.uniform(0.94, 1.06))
        pts.append((rr * math.cos(a), rr * math.sin(a) * squash))
    d = f"M{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(1, len(pts) + 1):
        x, y = pts[i % len(pts)]
        px, py = pts[i - 1]
        # sides bow inwards a little, as a pulled brush does
        d += f"Q{f((x + px) / 2 * 0.95)} {f((y + py) / 2 * 0.95)} {f(x)} {f(y)}"
    sk.shape(d + "Z", fill, lw, light=0.2)


def swear(sk: Sketch, width: float, marks: str = "@/!", color: str = INK, w: float = 2.2) -> None:
    """Comic-strip swearing centred on the origin, `width` across: @ a whorl, / a bolt, # a
    hash, ! a bang."""
    shapes = {
        "@": ("M1.4 0.8 C0 -0.8 -2 0.4 -1.4 2 C-0.6 4 3 3.4 3.4 0.8 C3.8 -2.8 -0.6 -4.6 -3 -2.4 C-5.4 0 -4.6 3.6 -2 4.8", 10),
        "/": ("M1.6 -5 L-2 0.6 L1.8 0 L-1.4 5.2", 7),
        "!": ("M0.2 -5 L-0.2 1.4 M-0.3 4.4 L-0.2 4.8", 4),
        "#": ("M-1 -4.6 L-2 4.6 M2.6 -4.6 L1.6 4.6 M-4 -1.6 L4.4 -1.8 M-4.6 1.8 L3.8 1.6", 11),
    }
    total = sum(shapes[m][1] for m in marks)
    s = width / total
    x = -total / 2
    for m in marks:
        d, mw = shapes[m]
        with sk.at((x + mw / 2) * s, 0, s=s, lw=1):
            sk.stroke(d, w, color, ends=(0.85, 0.7), press=0.18)
        x += mw


def bolt_arrow(sk: Sketch, x1, y1, x2, y2, w: float = 4.4, kinks: int = 2, amp: float = 6, fill: str = SPOT) -> None:
    """A jagged, inked arrow: toxicity passing from one person to the next."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    hx, hy = x2 - ux * 11, y2 - uy * 11
    pts = [(x1, y1)]
    m = kinks * 2
    for i in range(1, m + 1):
        t = i / (m + 1)
        s = amp * (1 if i % 2 else -1)
        pts.append((x1 + (hx - x1) * t + nx * s, y1 + (hy - y1) * t + ny * s))
    pts.append((hx, hy))
    line = poly_d(pts, closed=False)
    tip = poly_d([(x2, y2), (hx + nx * 8.6 - ux * 1.5, hy + ny * 8.6 - uy * 1.5), (hx - nx * 8.6 - ux * 1.5, hy - ny * 8.6 - uy * 1.5)])
    sk.stroke(line, w + 4.4, ends=(1, 1), press=0.08)
    sk.stroke(tip, 4.6, light=0)
    sk.stroke(line, w, fill, ends=(1, 1), press=0.08)
    sk.fill(tip, fill)


def arrow(sk: Sketch, d: str, w: float = 2.4, color: str = INK, head: float = 8, dash: float = 0) -> None:
    """An arrow along path data `d`, with a brushed open head. dash > 0 breaks the line."""
    from brush import _along, flatten

    pts = flatten(d)[0][0]
    L = sum(math.dist(pts[i - 1], pts[i]) for i in range(1, len(pts)))
    if dash:
        t = 0.0
        while t < L - 1:
            e = min(L, t + dash)
            seg = [_along(pts, t + (e - t) * k / 4) for k in range(5)]
            sk.stroke(poly_d(seg, closed=False), w, color, ends=(0.8, 0.7))
            t += dash * 1.75
    else:
        sk.stroke(d, w, color, ends=(0.5, 1))
    (x2, y2), (x1, y1) = pts[-1], _along(pts, L - head)
    a = math.atan2(y2 - y1, x2 - x1)
    for s in (2.55, -2.55):
        sk.stroke(f"M{f(x2 + math.cos(a) * 0.6)} {f(y2 + math.sin(a) * 0.6)} L{f(x2 + head * math.cos(a + s))} {f(y2 + head * math.sin(a + s))}", w * 1.05, color, ends=(1, 0.5))


# ------------------------------------------------------------------ machines


def robot_head(sk: Sketch, w: float = 2.4, mood: str = "calm") -> None:
    """The model: a box with a dark screen for a face, in the people's own manner (dash eyes
    looking right). Origin at the middle of the face, about 42 wide and 36 tall."""
    sk.stroke("M0 -17 C0.6 -21 -0.4 -24 0.4 -27", w, ends=(1, 1))
    sk.shape(ellipse_d(0.4, -30, 4), SPOT, w * 0.9)
    for x in (-23, 17.6):
        sk.mass(rect_d(x, -6, 5.4, 12, 2), flecks=0)
    sk.shape(rect_d(-18, -18, 36, 35, 8), PAPER, w)
    sk.mass(rect_d(-12.6, -12, 26.4, 22, 5), flecks=0.8)
    if mood == "calm":
        sk.stroke("M-4.4 -5.4 L-4 0.4 M7 -5.4 L7.4 0.4", w * 1.35, PAPER, ends=(1, 0.8))
        sk.stroke("M-3.4 4.6 C-0.6 7 4 7 6.8 4.4", w * 0.8, PAPER, ends=(0.6, 0.5))
    elif mood == "look":
        sk.stroke("M-1.4 -6 L-1 0.6 M9 -6 L9.2 0.6", w * 1.35, PAPER, ends=(1, 0.8))
        sk.stroke("M0 5 L6 4.8", w * 0.8, PAPER, ends=(0.8, 0.6))
    elif mood == "down":
        sk.stroke("M-7 -1.4 C-5.6 0.8 -2.6 0.8 -1.4 -1.2 M4.4 -1.2 C5.8 0.8 8.6 0.8 10 -1.4", w * 0.95, PAPER, ends=(0.6, 0.6))
        sk.stroke("M0 5.4 L4.6 5.2", w * 0.8, PAPER, ends=(0.8, 0.6))


def tube(sk: Sketch, d: str, width: float, fill: str = PAPER, w: float = 2.2) -> None:
    """A pipe or a bendy arm of even width along `d`, outlined on both sides."""
    sk.stroke(d, width + w * 2, INK, ends=(1, 1), press=0.04)
    sk.stroke(d, width, fill, ends=(1, 1), press=0.03)


def claw(sk: Sketch, w: float = 2.2) -> None:
    """A robot's hand: a two-finger grip opening upwards. Origin at the wrist."""
    sk.shape("M-4 2 L4 2 L5 -3 C9.6 -5 10 -11 6.4 -14.6 L3.6 -11.6 C5 -9 4 -6.6 0.4 -6.4 C-3.6 -6.6 -4.6 -9 -3 -11.6 L-6 -14.6 C-9.6 -11 -9.4 -5 -5 -3 Z", PAPER, w * 0.95)


def phone(sk: Sketch, w: float, h: float, lw: float = 2.4) -> None:
    """A phone's black body with a paper screen, origin at its top left."""
    sk.mass(rect_d(0, 0, w, h, w * 0.12), flecks=0.8)
    sk.fill(rect_d(w * 0.065, h * 0.06, w * 0.87, h * 0.87, w * 0.05), PAPER)
    sk.stroke(f"M{f(w * 0.42)} {f(h * 0.032)} L{f(w * 0.58)} {f(h * 0.032)}", lw * 0.7, PAPER, ends=(1, 1))


# ------------------------------------------------------------------ books and small things


def book(sk: Sketch, w: float, h: float, fill: str = PAPER, script: str | None = None, lw: float = 1.9, bands: bool = True) -> None:
    """A book standing on a shelf, origin at the bottom left of its spine."""
    d = f"M0 0 L0.4 {f(-h + 1)} C{f(w * 0.3)} {f(-h - 1)} {f(w * 0.7)} {f(-h - 1)} {f(w - 0.3)} {f(-h + 1)} L{f(w)} 0 Z"
    if fill == INK:
        sk.mass(d, flecks=0.8)
        sk.stroke(d, 0.9, PAPER, light=0)  # a sliver of light between black neighbours
        sk.stroke(f"M0.4 {f(-h + 1)} L0 0", lw * 0.7)
    else:
        sk.shape(d, fill, lw, light=0.16)
    ink = PAPER if fill == INK else INK if fill == PAPER else PAPER
    if bands and w > 6.5:
        for y in (-h + 7, -h + 10.6, -8):
            sk.stroke(f"M1.8 {f(y)} L{f(w - 1.8)} {f(y)}", 1.3, ink, ends=(1, 0.9))
    if script and w >= 10:
        with sk.at(w / 2 + min(8, w * 0.55) / 2, -14, rot=-90, lw=1):
            writing(sk, script, 0, -min(8, w * 0.55), h * 0.5, size=min(8, w * 0.55), w=1.3, color=ink)


def flat_book(sk: Sketch, w: float, h: float, fill: str = PAPER, script: str | None = None, lw: float = 2.3) -> None:
    """A book lying on a pile, spine towards us. Origin at its bottom left."""
    d = f"M4 0 C-1 {f(-h * 0.25)} -1 {f(-h * 0.75)} 4 {f(-h)} L{f(w)} {f(-h)} L{f(w)} 0 Z"
    sk.shape(d, fill, lw)
    ink = PAPER if fill != PAPER else INK
    for x in (12, 16, w - 9):
        sk.stroke(f"M{f(x)} {f(-h + 1.6)} L{f(x)} -1.6", 1.4, ink, ends=(1, 1))
    if fill == INK:
        sk.stroke(f"M4 {f(-h)} L{f(w)} {f(-h)}", 1.1, PAPER, ends=(1, 1))
    if script:
        writing(sk, script, w * 0.28, -h * 0.72, w * 0.46, size=h * 0.44, w=1.5, color=ink)


def star(sk: Sketch, x: float, y: float, r: float, fill: str = PAPER, lw: float = 1.6) -> None:
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.46
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    if fill != PAPER:
        sk.fill(poly_d(pts), fill)
        sk.stroke(poly_d(pts), lw, light=0)
    else:
        sk.shape(poly_d(pts), fill, lw, light=0.1)


def football(sk: Sketch, r: float, lw: float = 2.2) -> None:
    """Origin at its centre."""
    sk.shape(ellipse_d(0, 0, r), PAPER, lw)
    pent = [(r * 0.4 * math.cos(-math.pi / 2 + i * 2 * math.pi / 5), r * 0.4 * math.sin(-math.pi / 2 + i * 2 * math.pi / 5)) for i in range(5)]
    sk.mass(poly_d(pent), flecks=0)
    for x, y in pent:
        sk.stroke(f"M{f(x)} {f(y)} L{f(x * 1.9)} {f(y * 1.9)}", lw * 0.75, ends=(1, 1))
    with sk.clip(ellipse_d(0, 0, r)):
        for i in range(5):
            a = -math.pi / 2 + i * 2 * math.pi / 5
            q = [(r * k * math.cos(a + b), r * k * math.sin(a + b)) for k, b in ((0.76, 0), (0.95, 0.36), (1.3, 0.3), (1.3, -0.3), (0.95, -0.36))]
            sk.mass(poly_d(q), flecks=0)


def seven(sk: Sketch, s: float, color: str = INK, w: float = 3) -> None:
    """The slot machine's 7, origin at its centre, `s` tall."""
    sk.stroke(f"M{f(-s * 0.34)} {f(-s * 0.44)} C{f(-s * 0.1)} {f(-s * 0.38)} {f(s * 0.12)} {f(-s * 0.52)} {f(s * 0.34)} {f(-s * 0.46)} C{f(s * 0.1)} {f(-s * 0.1)} {f(-s * 0.08)} {f(s * 0.14)} {f(-s * 0.08)} {f(s * 0.5)}", w, color, ends=(1, 1), press=0.1)


def cog(sk: Sketch, r: float, color: str = PAPER, hub: str = INK, teeth: int = 8) -> None:
    pts = []
    for i in range(teeth):
        a = i * 2 * math.pi / teeth
        t = math.pi / teeth
        for k, b in ((0.76, -t * 0.98), (0.8, -t * 0.55), (1.0, -t * 0.42), (1.0, t * 0.42), (0.8, t * 0.55)):
            pts.append((r * k * math.cos(a + b), r * k * math.sin(a + b)))
    sk.fill(poly_d(pts), color)
    sk.fill(ellipse_d(0, 0, r * 0.34), hub)


def padlock(sk: Sketch, s: float = 1, fill: str = SPOT, lw: float = 2.4) -> None:
    """A shut padlock, origin at the middle of its body, about 24 wide at s=1."""
    with sk.at(s=s, lw=1):
        sk.stroke("M-7 -7 L-7 -13 C-7 -22 7 -22 7 -13 L7 -7", lw + 2.6, ends=(1, 1), press=0.06)
        sk.stroke("M-7 -7 L-7 -13 C-7 -22 7 -22 7 -13 L7 -7", 1.5, PAPER, ends=(1, 1), press=0.06)
        sk.shape(rect_d(-12, -8, 24, 19, 3), fill, lw)
        sk.fill(ellipse_d(0, -0.6, 2.6), INK)
        sk.stroke("M0 0 L0 5.4", 2.4, ends=(1, 0.8))


def magnifier(sk: Sketch, r: float, handle: float, rot: float = 45, lw: float = 5, fill: str | None = PAPER, grip: str = INK, glint: bool = True) -> None:
    """A reading glass centred on its lens; `rot` is the way the handle points, in degrees."""
    with sk.at(rot=rot, lw=1):
        sk.stroke(f"M{f(r)} 0 L{f(r + 7)} 0", lw * 1.1, ends=(1, 1))
        sk.shape(rect_d(r + 6, -lw * 0.95, handle, lw * 1.9, lw * 0.9), grip, 2.4)
    if fill:
        sk.fill(ellipse_d(0, 0, r), fill)
    sk.stroke(ellipse_d(0, 0, r), lw, press=0.14)
    if not glint:
        return
    k = r * 0.74
    sk.stroke(f"M{f(-k)} {f(-k * 0.2)} C{f(-k * 0.9)} {f(-k * 0.7)} {f(-k * 0.5)} {f(-k * 0.95)} {f(-k * 0.1)} {f(-k)}", 2, ends=(0.4, 0.4))


def bulb(sk: Sketch, s: float = 1, fill: str = SPOT, lw: float = 2) -> None:
    """A light bulb with rays, origin at the middle of the glass, about 20 tall at s=1."""
    with sk.at(s=s, lw=1):
        sk.shape("M-3 7 C-3 3.6 -7 2 -7 -3 C-7 -12.4 7 -12.4 7 -3 C7 2 3 3.6 3 7 Z", fill, lw)
        sk.stroke("M-3 9.6 L3 9.4 M-1.8 12.4 L1.8 12.4", lw, ends=(1, 1))
        sk.stroke("M0 -14 L0 -17.6 M-9 -10 L-11.6 -12.4 M9 -10 L11.6 -12.4 M-10.6 -2 L-14 -1.6 M10.6 -2 L14 -1.6", lw * 0.85, ends=(0.9, 0.7))


def pencil(sk: Sketch, L: float, fill: str = SPOT, lw: float = 2.2, t: float = 5) -> None:
    """A pencil lying along +x, its point at the origin's far end (L, 0)."""
    sk.shape(rect_d(0, -t, L - 14, t * 2), fill, lw)
    sk.stroke(f"M2 {f(-t * 0.25)} L{f(L - 15)} {f(-t * 0.25)}", 1.3, ends=(1, 1))
    sk.shape(f"M{f(L - 14)} {f(-t)} L{f(L)} 0 L{f(L - 14)} {f(t)} C{f(L - 11.6)} {f(t * 0.4)} {f(L - 11.6)} {f(-t * 0.4)} {f(L - 14)} {f(-t)} Z", PAPER, lw * 0.9)
    sk.mass(f"M{f(L - 5)} {f(-t * 0.42)} L{f(L + 1)} 0 L{f(L - 5)} {f(t * 0.42)} Z", flecks=0)
    sk.mass(rect_d(-8, -t, 8, t * 2, 2), flecks=0)


def tick(sk: Sketch, s: float, color: str = INK, w: float = 3) -> None:
    sk.stroke(f"M{f(-s * 0.42)} {f(s * 0.02)} L{f(-s * 0.1)} {f(s * 0.36)} L{f(s * 0.46)} {f(-s * 0.42)}", w, color, ends=(0.8, 0.6), press=0.12)


def cross(sk: Sketch, s: float, color: str = INK, w: float = 3) -> None:
    sk.stroke(f"M{f(-s * 0.36)} {f(-s * 0.36)} L{f(s * 0.36)} {f(s * 0.38)} M{f(s * 0.36)} {f(-s * 0.38)} L{f(-s * 0.38)} {f(s * 0.36)}", w, color, ends=(0.9, 0.7), press=0.12)
