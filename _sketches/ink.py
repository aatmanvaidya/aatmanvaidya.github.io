"""
Pen-and-ink parts for the research page's paper illustrations.

The drawings follow the illustrations Reechik Banerjee made for Diagram Chasing's
"Votes in a Name" (diagramchasing.fun/2024/votes-in-a-name, assets CC BY-SA 4.0):
a heavy black brush line, solid black hair and trousers, short "////" hatching along the
shadow edges of things, a few stipple dots, and one spot colour, the story's terracotta.
Faces are the story's: a head turned three-quarters with the ear on the far side, brows
that hook into a dot for each eye, one long nose line, a small mouth.

Everything here returns SVG text. Scenes live in paper_sketches.py.
"""

from __future__ import annotations

import math
import random

INK = "#111000"  # the story's --color-black, oklch(16.76% 0.04 106.83)
PAPER = "#ffffff"
SPOT = "#ba5b38"  # the story's --color-accent, oklch(58.02% 0.132 40.3)
SPOT_LIGHT = "#e9b59f"  # the accent mixed with paper, for a second tone (used sparingly)

W, H = 400, 300  # every panel


def f(v: float) -> str:
    """Compact number formatting for path data."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Sketch:
    """One SVG drawing: collects defs and layers, hands out unique ids, owns the RNG."""

    def __init__(self, seed: int, title: str):
        self.rng = random.Random(seed)
        self.title = title
        self.defs: list[str] = []
        self.body: list[str] = []
        self.n = 0
        self.edges = ""  # the frame's rule and hatching, drawn over the clipped scene

    def uid(self, prefix: str) -> str:
        self.n += 1
        return f"{prefix}{self.n}"

    def add(self, *parts: str) -> None:
        self.body.extend(parts)

    def svg(self) -> str:
        defs = "\n".join(
            [
                # The pen: strokes wander a little, as a brush line does.
                '<filter id="ink" x="-3%" y="-3%" width="106%" height="106%">'
                '<feTurbulence type="fractalNoise" baseFrequency="0.028" numOctaves="2" seed="7" result="w"/>'
                '<feDisplacementMap in="SourceGraphic" in2="w" scale="2.4" xChannelSelector="R" yChannelSelector="G" result="d"/>'
                '<feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="1" seed="2" result="g"/>'
                '<feDisplacementMap in="d" in2="g" scale="0.9" xChannelSelector="R" yChannelSelector="G"/>'
                "</filter>",
                *self.defs,
            ]
        )
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="{self.title}">\n'
            f"<title>{self.title}</title>\n<defs>\n{defs}\n</defs>\n"
            f'<clipPath id="panel"><rect x="5" y="5" width="{W - 10}" height="{H - 10}"/></clipPath>\n'
            f'<g filter="url(#ink)" stroke-linecap="round" stroke-linejoin="round">\n'
            '<g clip-path="url(#panel)">\n'
            + "\n".join(self.body)
            + "\n</g>\n"
            + self.edges
            + "\n</g>\n</svg>\n"
        )


# ---------------------------------------------------------------- marks


def path(d: str, fill: str = "none", stroke: str | None = INK, sw: float = 2.4, extra: str = "") -> str:
    st = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ' stroke="none"'
    return f'<path d="{d}" fill="{fill}"{st}{extra}/>'


def g(content: str | list[str], transform: str = "", extra: str = "") -> str:
    if isinstance(content, list):
        content = "\n".join(content)
    t = f' transform="{transform}"' if transform else ""
    return f"<g{t}{extra}>{content}</g>"


def hatch_strip(
    sk: Sketch,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    depth: float = 8,
    gap: float = 3.1,
    slant: float = 40,
    side: int = 1,
    sw: float = 1.25,
    color: str = INK,
) -> str:
    """Short parallel strokes standing on the segment P1-P2, the story's '////' edge shadow.
    `side` picks which side of the segment they fall on; `slant` tilts them (degrees)."""
    rng = sk.rng
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    if L == 0:
        return ""
    ux, uy = dx / L, dy / L
    nx, ny = -uy * side, ux * side
    a = math.radians(slant)
    vx = nx * math.cos(a) + ux * math.sin(a)
    vy = ny * math.cos(a) + uy * math.sin(a)
    segs = []
    t = gap * 0.5
    while t < L - 0.5:
        px, py = x1 + ux * t, y1 + uy * t
        d = depth * rng.uniform(0.72, 1.08)
        o = rng.uniform(-0.4, 0.6)
        segs.append(f"M{f(px + nx * o)} {f(py + ny * o)}l{f(vx * d)} {f(vy * d)}")
        t += gap * rng.uniform(0.85, 1.15)
    return path("".join(segs), stroke=color, sw=sw)


def hatch_fill(
    sk: Sketch,
    clip_d: str,
    bbox: tuple[float, float, float, float],
    gap: float = 3.4,
    angle: float = -40,
    sw: float = 1.1,
    color: str = INK,
    transform: str = "",
) -> str:
    """Parallel strokes clipped to a shape. `bbox` is x, y, w, h of the shape."""
    cid = sk.uid("c")
    sk.defs.append(f'<clipPath id="{cid}"><path d="{clip_d}"{f" transform={chr(34)}{transform}{chr(34)}" if transform else ""}/></clipPath>')
    x, y, w, h = bbox
    cx, cy = x + w / 2, y + h / 2
    r = math.hypot(w, h) / 2 + 2
    a = math.radians(angle)
    ux, uy = math.cos(a), math.sin(a)
    nx, ny = -uy, ux
    segs = []
    k = -r
    while k <= r:
        jitter = sk.rng.uniform(-0.35, 0.35)
        px, py = cx + nx * (k + jitter), cy + ny * (k + jitter)
        segs.append(f"M{f(px - ux * r)} {f(py - uy * r)}L{f(px + ux * r)} {f(py + uy * r)}")
        k += gap
    inner = path("".join(segs), stroke=color, sw=sw)
    if transform:
        return f'<g clip-path="url(#{cid})"><g>{inner}</g></g>'
    return f'<g clip-path="url(#{cid})">{inner}</g>'


def stripes(sk: Sketch, clip_d: str, bbox, gap: float = 4.2, sw: float = 1.6, color: str = INK) -> str:
    """Horizontal stripes inside a shape (a striped shirt, a striped disc)."""
    return hatch_fill(sk, clip_d, bbox, gap=gap, angle=0, sw=sw, color=color)


def stipple(sk: Sketch, x: float, y: float, w: float, h: float, n: int, avoid=None, r=(0.55, 1.0)) -> str:
    """A few dots and flecks scattered over a wall or floor."""
    rng = sk.rng
    out = []
    for _ in range(n):
        px, py = rng.uniform(x, x + w), rng.uniform(y, y + h)
        if avoid and any(ax <= px <= ax + aw and ay <= py <= ay + ah for ax, ay, aw, ah in avoid):
            continue
        if rng.random() < 0.7:
            out.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="{f(rng.uniform(*r))}" fill="{INK}"/>')
        else:
            ln = rng.uniform(1.2, 2.4)
            out.append(path(f"M{f(px)} {f(py)}h{f(ln)}", sw=1.1))
    return "\n".join(out)


def frame(sk: Sketch, x=5, y=5, w=W - 10, h=H - 10, hatch_left=True, hatch_bottom=True, dots=26, avoid=None) -> str:
    """The panel every illustration sits in: a ruled frame with hatched inner edges, like the
    story's election posters."""
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PAPER}" stroke="none"/>']
    if dots:
        parts.append(stipple(sk, x + 14, y + 12, w - 26, h - 24, dots, avoid=avoid))
    return "\n".join(parts)


def frame_edges(sk: Sketch, x=5, y=5, w=W - 10, h=H - 10, hatch_left=True, hatch_bottom=True) -> str:
    """Drawn last, over the scene, so the hatching and rule sit on top."""
    parts = []
    if hatch_left:
        parts.append(hatch_strip(sk, x + 1.5, y + 2, x + 1.5, y + h - 2, depth=8, side=-1, slant=-38))
    if hatch_bottom:
        parts.append(hatch_strip(sk, x + 2, y + h - 1.5, x + w - 2, y + h - 1.5, depth=8, side=-1, slant=40))
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="3.2"/>')
    return "\n".join(parts)


def tube(d: str, w: float, fill: str = PAPER, sw: float = 2.2) -> str:
    """A limb: an inked outline around a filled stroke."""
    return path(d, stroke=INK, sw=w + sw * 2) + path(d, stroke=fill, sw=w)


# ---------------------------------------------------------------- people

HEAD = "M-10 -11 C-9 -18 6 -20 11 -12 C13.5 -7 13 1 12 5 C11 11 7 16.5 2 17 C-4 17.5 -9 13 -11 7 C-12.5 1 -12.5 -6 -10 -11 Z"
EAR = "M-10.5 -1.5 C-16 -3.5 -16.5 6 -10 6.5 Z"

HAIR = {
    # a man's short crop: a cap of black over the crown, down to a sideburn by the ear
    "short": [
        "M-12.2 1 C-14 -13 -6.5 -20.5 2 -20.5 C9.5 -20.5 14 -15 12.8 -6 C9.5 -10.5 3 -12 -3 -10.2 C-6.5 -9 -8.8 -6 -9.6 0 Z"
    ],
    # side-parted, a lock falling over the brow
    "parted": [
        "M-12.4 1 C-14.5 -12 -7 -21 2.5 -21 C10 -21 14.5 -15.5 13 -6.5 C12 -9 9.5 -10.5 7 -11.2 C4 -9.5 1 -7.5 -3 -8.5 C-6 -8 -8.8 -5.5 -9.7 0 Z"
    ],
    # bald on top, a band of hair round the back
    "bald": ["M-12.6 2 C-13.4 -4 -12.6 -8.5 -10.2 -11.5 C-9.2 -8 -9 -5 -9.3 -1.5 C-9.6 1 -11.3 3 -12.6 2 Z"],
    # long hair, parted, falling behind the shoulders (the back piece is drawn behind the head)
    "long": [
        "M12.5 -5 C11 -11 6 -13.5 3 -13 C-2 -12 -7 -9 -9 -4 C-10 -1 -10.5 3 -11.5 7 L-13.2 7 C-14.6 -6 -11 -19.5 1 -19.8 C9 -19.8 14 -13 12.5 -5 Z"
    ],
    "bun": [
        "M12.5 -5 C11 -11 6 -13.5 3 -13 C-2 -12 -7 -9 -9 -4 C-10 -1 -10.5 3 -11.5 7 L-13.2 7 C-14.6 -6 -11 -19.5 1 -19.8 C9 -19.8 14 -13 12.5 -5 Z"
    ],
    "bob": [
        "M12.5 -5 C11 -11 6 -13.5 3 -13 C-2 -12 -7 -9 -9 -4 C-10 -1 -10.5 3 -11.5 7 L-13.2 7 C-14.6 -6 -11 -19.5 1 -19.8 C9 -19.8 14 -13 12.5 -5 Z"
    ],
}

BACK_HAIR = {
    "long": "M-13 -6 C-15.5 -21 13 -24 14.5 -7 C15.5 4 15 14 17 25 Q13 28 9 26 Q4 29 -1 26 Q-6 29 -10.5 26 Q-14.5 28 -16.5 25 C-14.5 15 -15 4 -13 -6 Z",
    "bob": "M-13 -6 C-15.5 -21 13 -24 14.5 -7 C15.5 1 15.5 8 16.5 13 Q0 17 -15.5 13 C-14.5 7 -15 2 -13 -6 Z",
    "bun": "M-13.5 -12 C-21 -14 -23 -4 -16.5 -1.5 C-14 -0.5 -12.5 -4 -12.5 -7 Z",
}


def head(
    hair: str = "short",
    mouth: str = "smile",
    ear: bool = True,
    glasses: bool = False,
    moustache: bool = False,
    beard: bool = False,
    skin: str = PAPER,
) -> str:
    """A head in its own units (about 26 wide, 37 tall), centred on the eyes, turned
    three-quarters to the right. Mirror the group to turn it left."""
    out = []
    if hair in BACK_HAIR:
        out.append(path(BACK_HAIR[hair], fill=INK, stroke=None))
    if hair == "curly":
        # the head's outline goes on top of the curls behind it
        pass
    if ear and hair not in ("long", "bob"):
        out.append(path(EAR, fill=skin, sw=1.9))
        out.append(path("M-12.6 1.2 q-1.8 1.6 0 3.4", sw=1.1))
    out.append(path(HEAD, fill=skin, sw=2.1))
    if beard:
        out.append(
            path(
                "M-10.6 6 C-9 13 -4 17.6 2 17.2 C7.5 16.6 11 11.5 12.2 5.2 C10.5 9.4 8.5 10.6 6.8 10.2 "
                "C5 11.2 2 11.4 0 10.3 C-2.6 10.6 -5 8.8 -6.8 5.6 C-8 6.6 -9.4 6.8 -10.6 6 Z",
                fill=INK,
                stroke=None,
            )
        )
    if hair == "curly":
        blobs = [
            (-11.4, -5, 3.6), (-10.6, -11, 4.2), (-6, -16, 4.4), (0, -18, 4.4), (6, -17.4, 4.2),
            (10.6, -13.6, 3.8), (12.6, -8.6, 3), (8.4, -9.6, 2.4), (3.6, -10.6, 2.4), (-1.2, -10.2, 2.4),
            (-5.6, -8.2, 2.4), (-12.4, 1, 2.4),
        ]
        out.append(path("M-12 -1 C-13.5 -14 -6 -19.5 2 -19.5 C9 -19.5 13.5 -14 12.5 -6 C9 -9.5 3 -11 -3 -9 C-6 -8 -8.5 -5.5 -9.5 -1 Z", fill=INK, stroke=None))
        out += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/>' for x, y, r in blobs]
    elif hair in HAIR:
        for d in HAIR[hair]:
            out.append(path(d, fill=INK, stroke=None))
    # a few light scratches in the hair, as the story's brush leaves
    if hair in ("short", "parted", "long", "bun", "bob", "curly"):
        out.append(path("M-5 -15.6 l2.4 -0.9 M4 -16.8 l2 0.6 M-9.5 -9 l0.6 -2", stroke=PAPER, sw=0.6, extra=' opacity="0.8"'))
    if ear and hair in ("long", "bob"):
        pass
    # eyes: brows that hook down into a dot
    feats = []
    if glasses:
        feats.append("M-5.5 -6.8 Q-3 -8.8 -0.5 -7.3 M5 -7.5 Q7.5 -9.3 10 -7.7")
    else:
        feats.append("M-5.6 -1.4 Q-3 -5 -0.2 -2.5 M4.4 -2.5 Q7 -6 9.9 -3")
    # the nose: one line from the near brow, down, and hooked back
    feats.append("M4.6 -2.2 C3.6 2 8.6 5 7.6 7.6 C6.9 9.3 4.6 9.6 3.6 8.1")
    if mouth == "smile":
        feats.append("M1.5 12 Q4.6 14.2 7.6 11.6")
    elif mouth == "line":
        feats.append("M2 12.6 Q4.6 13.4 7.2 12.4")
    elif mouth == "open":
        pass
    out.append(path("".join(feats), sw=1.55))
    if mouth == "open":
        out.append(path("M1.8 11.2 Q4.8 10.4 7.6 11 Q6.8 15.6 4.4 15.6 Q2.2 15.4 1.8 11.2 Z", fill=INK, stroke=None))
    eyes = [(-0.4, -1, 1.2), (7.8, -1, 1.2)] if glasses else [(-0.5, -1.4, 1.4), (9.4, -1.9, 1.4)]
    out += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/>' for x, y, r in eyes]
    if moustache:
        out.append(path("M-1.2 12.9 Q4.4 9.4 10.8 12.6 L10.2 14 Q7.6 12.9 4.6 13.5 Q1.6 13.3 -0.8 14.3 Z", fill=INK, stroke=None))
    if glasses:
        out.append(path("M-11 -3.5 H11.5", sw=1.8))
        out.append(path("M-3.2 -3.5 C-3.4 2.2 2.6 2.4 2.4 -3.5 M5.4 -3.5 C5.3 1.8 10.6 2 11 -3.5", sw=1.5))
    return f'<g transform="scale(0.96 1.07)">' + "\n".join(out) + "</g>"


NECK = "M-7 9 L6 11 L6.5 25 L-7.5 25 Z"


def bust(
    sk: Sketch,
    hair="short",
    shirt="white",
    mouth="smile",
    glasses=False,
    moustache=False,
    beard=False,
    collar="v",
    depth: float = 70,
    ear=True,
) -> str:
    """Head and shoulders, centred on the eyes, the torso cut off `depth` below the neck.
    Shirts: white, black, stripe, spot, check, saree, kurta, dupatta."""
    out = []
    top = 24  # where the shoulders begin, below the eyes
    bot = top + depth
    torso = f"M-27 {top + 10} Q-27 {top + 1} -12 {top - 1} L12 {top - 1} Q27 {top + 1} 28 {top + 10} L30 {bot} L-29 {bot} Z"
    if hair in ("long", "bun", "bob"):
        # back hair falls behind the neck, before the body is drawn
        pass
    out.append(path(NECK, fill=PAPER, stroke=None))
    fill = {"black": INK, "spot": SPOT}.get(shirt, PAPER)
    out.append(path(torso, fill=fill, sw=2.3))
    bb = (-30, top - 2, 60, depth + 3)
    if shirt == "stripe":
        out.append(stripes(sk, torso, bb, gap=4.4, sw=1.9))
        out.append(path(torso, sw=2.3))
    elif shirt == "check":
        out.append(hatch_fill(sk, torso, bb, gap=5, angle=0, sw=0.9))
        out.append(hatch_fill(sk, torso, bb, gap=5, angle=90, sw=0.9))
        out.append(path(torso, sw=2.3))
    elif shirt == "saree":
        band = f"M-26 {top + 4} Q-10 {top + 12} 28 {top + 30} L29 {top + 42} Q-6 {top + 22} -27 {top + 17} Z"
        out.append(path(band, fill=SPOT, sw=1.9))
        out.append(hatch_fill(sk, band, (-30, top, 60, 45), gap=3, angle=60, sw=1.1))
        out.append(path(band, sw=1.9))
    elif shirt == "dupatta":
        sc = f"M-24 {top + 2} Q0 {top + 30} 25 {top + 2} L27 {top + 12} Q0 {top + 44} -25 {top + 12} Z"
        out.append(path(sc, fill=SPOT, sw=1.9))
        out.append(path(f"M-21 {top + 9} Q0 {top + 33} 22 {top + 9}", sw=1.1))
    # the neck's sides, then the collar over the torso line
    out.append(path("M-7 9 L-7.5 23.5 M6 11 L6.5 23.5", sw=1.9))
    if shirt == "black":
        out.append(path(f"M-7 {top - 1} Q0 {top + 7} 7 {top - 1}", stroke=PAPER, sw=1.6))
    elif collar == "v":
        out.append(path(f"M-8 {top - 1.5} L-1 {top + 9} L0 {top + 4} M8 {top - 1.5} L1 {top + 9}", fill="none", sw=1.7))
        out.append(path(f"M-8 {top - 1.5} L-4 {top + 8} L-1 {top + 3} Z M8 {top - 1.5} L4 {top + 8} L1 {top + 3} Z", fill=PAPER, sw=1.6))
    elif collar == "round":
        out.append(path(f"M-7 {top - 1} Q0 {top + 7} 7 {top - 1}", sw=1.7))
    out.append(g(head(hair, mouth, ear, glasses, moustache, beard)))
    return "\n".join(out)


def standing(
    sk: Sketch,
    hair="short",
    shirt="white",
    trousers="black",
    mouth="smile",
    glasses=False,
    moustache=False,
    beard=False,
    arms="down",
    dress=None,
) -> str:
    """A whole figure in the story's crowd manner: long legs, arms down, little forked hands,
    black wedge shoes. Local origin at the eyes; feet at about y = 185."""
    out = []
    top = 24
    hip = top + 64
    foot = 182
    # legs
    if dress == "saree" or dress == "kurta-long":
        pass
    else:
        legs = f"M-21 {hip - 4} L-22 {foot} L-5 {foot} L-1 {hip + 14} L1 {hip + 14} L5 {foot} L22 {foot} L21 {hip - 4} Z"
        out.append(path(legs, fill=INK if trousers == "black" else PAPER, sw=2.2))
        if trousers != "black":
            out.append(path(f"M0 {hip + 14} L0 {hip + 6}", sw=1.6))
            out.append(path(f"M-13 {hip + 22} L-12.5 {foot - 4}", sw=1.6))
    # shoes
    out.append(path(f"M-22 {foot - 1} L-5 {foot - 1} L-4 {foot + 5} Q-14 {foot + 6} -25 {foot + 5} Q-25 {foot + 1} -22 {foot - 1} Z", fill=INK, stroke=None))
    out.append(path(f"M5 {foot - 1} L22 {foot - 1} Q26 {foot + 1} 27 {foot + 5} Q15 {foot + 6} 4 {foot + 5} Z", fill=INK, stroke=None))
    # arms hang beside the body
    if arms == "down":
        out.append(tube(f"M-25 {top + 6} L-28 {top + 74}", 7))
        out.append(tube(f"M25 {top + 6} L28 {top + 74}", 7))
        out.append(hand(-28.4, top + 77, -1))
        out.append(hand(28.4, top + 77, 1))
    # torso (drawn over the tops of the arms)
    if dress == "saree":
        body = f"M-24 {top + 6} Q-25 {top} -12 {top - 1} L12 {top - 1} Q25 {top} 25 {top + 6} L27 {foot} L-27 {foot} Z"
        out.append(path(body, fill=PAPER, sw=2.2))
        out.append(path(f"M-24 {top + 40} Q4 {top + 60} 18 {foot}", sw=1.9))
        band = f"M-24 {top + 4} Q-8 {top + 12} 26 {top + 32} L27 {top + 44} Q-6 {top + 24} -25 {top + 17} Z"
        out.append(path(band, fill=SPOT, sw=1.9))
        out.append(hatch_fill(sk, band, (-30, top, 60, 48), gap=3, angle=60, sw=1.1))
        out.append(path(band, sw=1.9))
    else:
        long_ = dress == "kurta"
        b = top + (82 if long_ else 64)
        body = f"M-26 {top + 8} Q-26 {top} -12 {top - 1} L12 {top - 1} Q26 {top} 26 {top + 8} L{25 + (3 if long_ else 0)} {b} L{-25 - (3 if long_ else 0)} {b} Z"
        fill = {"black": INK, "spot": SPOT}.get(shirt, PAPER)
        out.append(path(body, fill=fill, sw=2.2))
        bb = (-30, top - 2, 60, b - top + 4)
        if shirt == "stripe":
            out.append(stripes(sk, body, bb, gap=4.6, sw=2))
            out.append(path(body, sw=2.2))
        if shirt == "check":
            out.append(hatch_fill(sk, body, bb, gap=5.5, angle=0, sw=0.9))
            out.append(hatch_fill(sk, body, bb, gap=5.5, angle=90, sw=0.9))
            out.append(path(body, sw=2.2))
        if shirt == "white" and not long_:
            out.append(path(f"M0 {top + 9} L0 {b - 2}", sw=1.4))
            out.append(path(f"M9 {top + 16} h8 v9 h-8 Z", sw=1.4))
        if shirt == "black":
            out.append(path(f"M-7 {top - 1} Q0 {top + 7} 7 {top - 1}", stroke=PAPER, sw=1.6))
        elif shirt != "spot":
            out.append(path(f"M-8 {top - 1.5} L-4 {top + 8} L-1 {top + 3} Z M8 {top - 1.5} L4 {top + 8} L1 {top + 3} Z", fill=PAPER, sw=1.6))
        if dress == "dupatta":
            sc = f"M-22 {top + 1} Q0 {top + 30} 23 {top + 1} L25 {top + 11} Q0 {top + 42} -23 {top + 11} Z"
            out.append(path(sc, fill=SPOT, sw=1.9))
            out.append(path(f"M-19 {top + 8} Q0 {top + 32} 20 {top + 8}", sw=1.1))
        # sleeve edges
        if arms == "down":
            out.append(path(f"M-26 {top + 30} L-20 {top + 31} M26 {top + 30} L20 {top + 31}", sw=1.6))
    out.append(path(NECK, fill=PAPER, stroke=None))
    out.append(path("M-7 9 L-7.5 23 M6 11 L6.5 23", sw=1.9))
    out.append(g(head(hair, mouth, True, glasses, moustache, beard)))
    return "\n".join(out)


def hand(x: float, y: float, side: int = 1) -> str:
    """A hanging hand: a mitten with three short finger lines, the story's little fork."""
    s = side
    d = (
        f"M{f(x - 3.6 * s)} {f(y - 3)} C{f(x - 4.4 * s)} {f(y + 2)} {f(x - 3 * s)} {f(y + 6)} {f(x)} {f(y + 6.5)} "
        f"C{f(x + 3 * s)} {f(y + 6)} {f(x + 4.2 * s)} {f(y + 2)} {f(x + 3.6 * s)} {f(y - 3)} Z"
    )
    fingers = f"M{f(x - 1.6 * s)} {f(y + 2)}l{f(-0.3 * s)} 4 M{f(x + 0.4 * s)} {f(y + 2.4)}l0 4 M{f(x + 2.2 * s)} {f(y + 2)}l{f(0.3 * s)} 3.4"
    return path(d, fill=PAPER, sw=1.8) + path(fingers, sw=1.1)


# ---------------------------------------------------------------- objects


def phone(w: float = 16, h: float = 28, screen: str = INK) -> str:
    """A phone held up, origin at its centre."""
    return (
        f'<rect x="{f(-w / 2)}" y="{f(-h / 2)}" width="{f(w)}" height="{f(h)}" rx="2.6" fill="{INK}" stroke="{INK}" stroke-width="1.6"/>'
        + (f'<rect x="{f(-w / 2 + 2)}" y="{f(-h / 2 + 3)}" width="{f(w - 4)}" height="{f(h - 6)}" rx="1" fill="{screen}"/>' if screen != INK else "")
    )


def card(sk: Sketch, w: float, h: float, fill: str = PAPER, sw: float = 2.6, shadow: bool = True, rx: float = 5) -> str:
    """A floating card with a hatched drop shadow below and to the left, as the story's posters."""
    out = []
    if shadow:
        out.append(hatch_strip(sk, 1, h + 2.5, w - 3, h + 2.5, depth=6.5, side=1, slant=-40, sw=1.15))
        out.append(hatch_strip(sk, -2.5, 4, -2.5, h, depth=6, side=1, slant=40, sw=1.15))
    out.append(f'<rect width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{f(sw)}"/>')
    return "\n".join(out)


def bubble(sk: Sketch, w: float, h: float, tail: str = "bl", fill: str = PAPER, sw: float = 2.4) -> str:
    """A speech bubble with a tail, origin at its top-left."""
    r = min(10, h / 2)
    tx = {"bl": 0.22, "br": 0.78, "bc": 0.5}[tail]
    t0 = w * tx
    tip_dx = -9 if tail == "bl" else (9 if tail == "br" else 0)
    d = (
        f"M{f(r)} 0 H{f(w - r)} Q{f(w)} 0 {f(w)} {f(r)} V{f(h - r)} Q{f(w)} {f(h)} {f(w - r)} {f(h)} "
        f"H{f(t0 + 7)} L{f(t0 + tip_dx)} {f(h + 11)} L{f(t0 - 2)} {f(h)} H{f(r)} Q0 {f(h)} 0 {f(h - r)} V{f(r)} Q0 0 {f(r)} 0 Z"
    )
    return path(d, fill=fill, sw=sw)


def script_marks(kind: str, x: float, y: float, w: float, color: str = INK, sw: float = 1.6, rng=None) -> str:
    """Lines that read as writing in a script, without being words: 'latin' (x-height bumps),
    'deva' (a head-line with hanging strokes), 'tamil' (loops on a line), 'arabic' (a flowing
    line with dots). For speech bubbles about languages."""
    rng = rng or random.Random(1)
    d = ""
    if kind == "latin":
        cx = x
        while cx < x + w - 4:
            k = rng.choice(["n", "o", "l", "sp"])
            if k == "n":
                d += f"M{f(cx)} {f(y)} v-4 q2.5 -2 4 0 v4 "
                cx += 5.5
            elif k == "o":
                d += f"M{f(cx + 2)} {f(y)} a2 2 0 1 1 0.01 0 "
                cx += 5.5
            elif k == "l":
                d += f"M{f(cx)} {f(y)} v-7 "
                cx += 3
            else:
                cx += 3.5
    elif kind == "deva":
        d += f"M{f(x)} {f(y - 6)} H{f(x + w)} "
        cx = x + 2
        while cx < x + w - 3:
            k = rng.choice(["a", "b", "c"])
            if k == "a":
                d += f"M{f(cx)} {f(y - 6)} v6 M{f(cx - 3)} {f(y - 3)} q1.5 -2 3 0 "
            elif k == "b":
                d += f"M{f(cx)} {f(y - 6)} q-3 2 0 4 q3 1 0 3 "
            else:
                d += f"M{f(cx)} {f(y - 6)} v7 "
            cx += rng.uniform(4.5, 6)
    elif kind == "tamil":
        cx = x
        while cx < x + w - 6:
            d += f"M{f(cx)} {f(y)} q0 -5 3 -5 q3 0 3 3 q0 2 -2 2 "
            cx += rng.uniform(6.5, 8)
    elif kind == "arabic":
        d += f"M{f(x + w)} {f(y - 2)} "
        cx = x + w
        while cx > x + 6:
            d += f"q-2 3 -4 0 q-1.5 -4 -3 0 "
            cx -= 7
        d += f"l-2 0 "
    out = path(d, stroke=color, sw=sw)
    if kind == "arabic":
        out += "".join(
            f'<circle cx="{f(x + w * t)}" cy="{f(y + 3.5)}" r="0.9" fill="{color}"/>' for t in (0.3, 0.62)
        )
    return out


def arrow(x1, y1, cx, cy, x2, y2, color=INK, sw=2.2, dash: str | None = None, head=7) -> str:
    """A curved arrow (quadratic, through control point cx, cy) with an open head at the end."""
    ang = math.atan2(y2 - cy, x2 - cx)
    a1, a2 = ang + math.radians(150), ang - math.radians(150)
    h = f"M{f(x2 + head * math.cos(a1))} {f(y2 + head * math.sin(a1))}L{f(x2)} {f(y2)}L{f(x2 + head * math.cos(a2))} {f(y2 + head * math.sin(a2))}"
    d_extra = f' stroke-dasharray="{dash}"' if dash else ""
    return path(f"M{f(x1)} {f(y1)}Q{f(cx)} {f(cy)} {f(x2)} {f(y2)}", stroke=color, sw=sw, extra=d_extra) + path(h, stroke=color, sw=sw)


def spiky(sk: Sketch, r: float, n: int = 14, inner: float = 0.72, fill=SPOT, sw=2.2) -> str:
    """An angry, spiked bubble centred on the origin: the toxic message."""
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n + sk.rng.uniform(-0.06, 0.06)
        rr = r * (1 if i % 2 == 0 else inner) * sk.rng.uniform(0.92, 1.06)
        pts.append(f"{f(rr * math.cos(a))} {f(rr * math.sin(a))}")
    return path("M" + "L".join(pts) + "Z", fill=fill, sw=sw)


def scribble(sk: Sketch, w: float, h: float, color=INK, sw=1.6) -> str:
    """A zigzag scrawl centred on the origin, for an angry message's contents."""
    rng = sk.rng
    pts = []
    x = -w / 2
    up = True
    while x < w / 2:
        pts.append(f"{f(x)} {f((-h / 2 if up else h / 2) * rng.uniform(0.6, 1))}")
        x += rng.uniform(2.6, 4)
        up = not up
    return path("M" + "L".join(pts), stroke=color, sw=sw)


def robot(face: str = PAPER, chest: bool = True) -> str:
    """A small chatbot robot's head, Votes-style eyes on a screen. Origin at the face centre."""
    out = [
        path("M0 -17 V-25", sw=2),
        f'<circle cy="-27" r="3.2" fill="{SPOT}" stroke="{INK}" stroke-width="1.8"/>',
        f'<rect x="-19" y="-6" width="4" height="10" rx="1.5" fill="{INK}"/>',
        f'<rect x="15" y="-6" width="4" height="10" rx="1.5" fill="{INK}"/>',
        f'<rect x="-16" y="-17" width="32" height="30" rx="7" fill="{face}" stroke="{INK}" stroke-width="2.4"/>',
        f'<rect x="-11" y="-11" width="22" height="18" rx="4" fill="{INK}"/>',
        path("M-8 -3.5 Q-5.5 -7 -3 -4.5 M3 -4.5 Q5.5 -7.5 8 -3.8", stroke=PAPER, sw=1.4),
        f'<circle cx="-3.4" cy="-2.2" r="1.3" fill="{PAPER}"/><circle cx="7.8" cy="-1.9" r="1.3" fill="{PAPER}"/>',
        path("M-3 3 Q0.5 5 4 3", stroke=PAPER, sw=1.4),
    ]
    return "\n".join(out)


def book(w: float, h: float, fill=PAPER, marks: str | None = None, bands=True, rng=None) -> str:
    """A book standing on a shelf, origin at the bottom-left of its spine."""
    out = [f'<rect x="0" y="{f(-h)}" width="{f(w)}" height="{f(h)}" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>']
    band = PAPER if fill in (INK, SPOT) else INK
    if bands and h > 30:
        out.append(path(f"M1.5 {f(-h + 6)}H{f(w - 1.5)}M1.5 {f(-8)}H{f(w - 1.5)}", stroke=band, sw=1.2))
    if marks and w >= 9:
        # a short word in the book's script, written down the spine
        out.append(g(script_marks(marks, 0, 0, min(h * 0.45, 22), color=band, sw=1.1, rng=rng), f"translate({f(w / 2 + 3)} {f(-h * 0.3)}) rotate(-90)"))
    return "\n".join(out)
