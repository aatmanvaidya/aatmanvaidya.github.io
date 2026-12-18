"""
One drawing per paper for the research page (_pages/publications.md, _layouts/bib.html).

    python3 _sketches/paper_sketches.py          # writes assets/img/publication_preview/*.svg

Each drawing carries the paper's main finding, drawn in the manner of Diagram Chasing's
"Votes in a Name" (see ink.py). Standard library only.
"""

from __future__ import annotations

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ink import (  # noqa: E402
    INK, PAPER, SPOT, W, H, Sketch, arrow, book, bubble, bust, card, f, frame, frame_edges, g,
    hatch_fill, hatch_strip, head, path, robot, script_marks, scribble, spiky, stipple, stripes,
)

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img", "publication_preview")


def circle(cx, cy, r, fill=PAPER, sw=2.2, stroke=INK, extra=""):
    st = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ""
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"{st}{extra}/>'


def rect(x, y, w, h, fill=PAPER, sw=2.2, rx=0, stroke=INK, extra=""):
    st = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ""
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" fill="{fill}"{st}{extra}/>'


def lines(x, y, widths, gap=6, sw=2, color=INK):
    return path("".join(f"M{f(x)} {f(y + i * gap)}h{f(w)}" for i, w in enumerate(widths)), stroke=color, sw=sw)


def star(cx, cy, r, fill=INK, sw=1.4):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{f(cx + rr * math.cos(a))} {f(cy + rr * math.sin(a))}")
    return path("M" + "L".join(pts) + "Z", fill=fill, sw=sw)


def football(r=11):
    """A football: a black pentagon in the middle, seams out to the edge."""
    pent = []
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        pent.append((r * 0.38 * math.cos(a), r * 0.38 * math.sin(a)))
    d = "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pent) + "Z"
    seams = "".join(f"M{f(x)} {f(y)}L{f(x * 2.5)} {f(y * 2.5)}" for x, y in pent)
    return circle(0, 0, r, sw=2) + path(seams, sw=1.3) + path(d, fill=INK, stroke=None)


def seven(x, y, s=1.0, color=INK):
    return path(f"M{f(x - 4 * s)} {f(y - 6 * s)}H{f(x + 4 * s)}L{f(x - 1 * s)} {f(y + 6 * s)}", stroke=color, sw=2.4 * s)


def mini_head(sk, hair, x, y, s=0.62, flip=False, **kw):
    """A small head and shoulders, for crowds and network nodes."""
    sx = -s if flip else s
    return g(bust(sk, hair=hair, depth=16, **kw), f"translate({f(x)} {f(y)}) scale({f(sx)} {f(s)})")


# ------------------------------------------------------------------ 1. EU and UK gambling ads


def ads_eu_uk() -> Sketch:
    """Advertisers leave targeting open (a wide-mouthed funnel: anyone is eligible); Meta's
    delivery decides who sees the ad, by what it shows. The football tipster slip comes out to
    a crowd of young men, the slot reels to a few women."""
    sk = Sketch(11, "Two gambling ads fall into one wide funnel. The football betting slip comes out to a crowd of men; the slot machine to a few women.")
    sk.add(frame(sk, dots=22, avoid=[(110, 100, 180, 110)]))

    # the sports ad: a football and a betting slip on terracotta
    a = [card(sk, 96, 74)]
    a.append(circle(11, 11, 5, fill=INK, stroke=None))
    a.append(lines(20, 9, [34, 20], gap=5, sw=1.8))
    a.append(rect(7, 22, 82, 44, fill=SPOT, sw=1.8, rx=2))
    a.append(g(football(12), "translate(30 44)"))
    slip = [rect(0, 0, 30, 36, sw=1.6, rx=1), lines(5, 7, [20, 14, 18, 10], gap=6, sw=1.4)]
    slip.append(path("M18 27 l3 3 6 -7", stroke=SPOT, sw=2))
    a.append(g(slip, "translate(52 26) rotate(8 15 18)"))
    sk.add(g(a, "translate(22 18) rotate(-5 48 37)"))

    # the casino ad: three slot reels of sevens and a lever
    b = [card(sk, 96, 74)]
    b.append(circle(11, 11, 5, fill=INK, stroke=None))
    b.append(lines(20, 9, [30, 22], gap=5, sw=1.8))
    b.append(rect(7, 22, 82, 44, fill=INK, sw=1.8, rx=2))
    for i in range(3):
        b.append(rect(14 + i * 23, 30, 19, 28, fill=PAPER, sw=1.4, rx=2))
        b.append(seven(23.5 + i * 23, 44, 1.0, color=SPOT if i == 1 else INK))
    b.append(path("M89 36 h6 v-14", sw=2.2))
    b.append(circle(95, 19, 3.6, fill=SPOT, sw=1.6))
    sk.add(g(b, "translate(282 18) rotate(5 48 37)"))

    # both drop into the funnel
    sk.add(arrow(98, 100, 118, 118, 150, 124, sw=2, dash="4 4"))
    sk.add(arrow(306, 100, 284, 118, 252, 124, sw=2, dash="4 4"))

    # the funnel: wide open at the top, a black body with a cog on it (the delivery system)
    body = "M112 132 Q200 150 288 132 L222 196 L222 210 L178 210 L178 196 Z"
    sk.add(path(body, fill=INK, sw=2.6))
    sk.add(hatch_fill(sk, "M112 132 Q200 150 288 132 L280 140 Q200 158 120 140 Z", (110, 130, 180, 30), gap=3, angle=0, sw=1, color=PAPER))
    sk.add(f'<ellipse cx="200" cy="130" rx="89" ry="12" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>')
    sk.add(f'<ellipse cx="200" cy="131" rx="74" ry="7" fill="{INK}"/>')
    teeth = []
    for i in range(8):
        a_ = i * math.pi / 4
        teeth.append(f"M{f(200 + 10 * math.cos(a_))} {f(168 + 10 * math.sin(a_))}L{f(200 + 15 * math.cos(a_))} {f(168 + 15 * math.sin(a_))}")
    sk.add(path("".join(teeth), stroke=PAPER, sw=4.2, extra=' stroke-linecap="butt"'))
    sk.add(circle(200, 168, 10.5, fill=INK, stroke=PAPER, sw=2.2))
    sk.add(circle(200, 168, 3.6, fill=PAPER, stroke=None))

    # two chutes out of the neck, a wide one to the left and a narrow one to the right
    sk.add(path("M186 210 Q170 236 128 240", stroke=INK, sw=17))
    sk.add(path("M186 210 Q170 236 128 240", stroke=PAPER, sw=12.5))
    sk.add(path("M214 210 Q226 234 264 240", stroke=INK, sw=11))
    sk.add(path("M214 210 Q226 234 264 240", stroke=PAPER, sw=6.5))
    sk.add(g(football(5.5), "translate(160 232)"))
    sk.add(seven(238, 231, 0.55, color=SPOT))

    # who it reaches: many men on the left, a few women on the right
    men = [("short", 30, 238), ("parted", 58, 246), ("curly", 86, 238), ("short", 112, 266), ("parted", 44, 274), ("short", 78, 280), ("curly", 20, 280)]
    for i, (hair, x, y) in enumerate(men):
        sk.add(mini_head(sk, hair, x, y, s=0.6, shirt=["white", "black", "stripe"][i % 3], moustache=(i == 4)))
    women = [("long", 292, 248), ("bun", 322, 258)]
    for i, (hair, x, y) in enumerate(women):
        sk.add(mini_head(sk, hair, x, y, s=0.6, shirt="white", flip=True, glasses=(i == 1)))
    sk.edges = frame_edges(sk)
    return sk


# ------------------------------------------------------------------ 2. information seeking


def info_seeking() -> Sketch:
    """Platforms specialise by intent, not topic: advice and explanation go to the chatbot,
    quick facts to search, how-to to video. People carry a task across them by hand."""
    sk = Sketch(22, "Three windows, a chatbot, a search engine and a video, each with its own kind of question; a note is carried from one to the next.")
    sk.add(frame(sk, dots=20, avoid=[(14, 30, 372, 150)]))

    def window(x, y, rot, content):
        w = [card(sk, 104, 92), path("M0 14 H104", sw=2), circle(8, 7, 2, fill=INK, stroke=None), circle(15, 7, 2, fill=INK, stroke=None), circle(22, 7, 2, fill=INK, stroke=None)]
        w += content
        return g(w, f"translate({x} {y}) rotate({rot} 52 46)")

    chat = [
        rect(38, 22, 58, 18, fill=INK, rx=9, stroke=None),
        lines(46, 29, [40, 26], gap=5, sw=1.8, color=PAPER),
        rect(8, 46, 70, 34, rx=10, sw=1.8),
        lines(16, 55, [52, 46, 30], gap=7, sw=1.8),
        path("M12 84 l2 4 4 1.6 -4 1.6 -2 4 -2 -4 -4 -1.6 4 -1.6 z", fill=SPOT, sw=1),
    ]
    search = [
        rect(10, 22, 84, 14, rx=7, sw=1.8),
        circle(20, 29, 3.6, sw=1.6), path("M22.6 31.6 l3 3", sw=1.8),
        path("M31 29 h40", sw=1.6),
    ]
    for i in range(3):
        search.append(path(f"M12 {48 + i * 14}h{[44, 36, 50][i]}", stroke=SPOT, sw=2.4))
        search.append(path(f"M12 {54 + i * 14}h{[70, 64, 58][i]}", sw=1.2))
    video = [
        rect(8, 21, 88, 46, fill=INK, rx=2, sw=1.8),
        path("M44 34 L60 44 L44 54 Z", fill=PAPER, stroke=None),
        path("M10 74 H94", sw=2.4),
        path("M10 74 H46", stroke=SPOT, sw=4.2),
        circle(46, 74, 3.6, fill=PAPER, sw=1.6),
        lines(10, 83, [60], sw=1.4),
    ]
    sk.add(window(18, 38, -4, chat))
    sk.add(window(148, 30, 1, search))
    sk.add(window(278, 40, 4, video))

    # what each is asked: a light bulb (explain, advise), a pin (look up, go to), a spanner (how to)
    bulb = [path("M0 6 C-9 1 -8 -12 0 -12 C8 -12 9 1 0 6 Z", fill=PAPER, sw=2), path("M-3 7 h6 M-2.5 10 h5", sw=1.8), path("M-2 0 q2 -4 4 0", sw=1.2)]
    pin = [path("M0 10 C-3 4 -8 0 -8 -5 A8 8 0 1 1 8 -5 C8 0 3 4 0 10 Z", fill=SPOT, sw=2), circle(0, -5, 2.8, fill=PAPER, sw=1.4)]
    spanner = [path("M-6 9 L4 -3", sw=5.4), path("M-6 9 L4 -3", stroke=SPOT, sw=2.2),
               g(rect(-7, -4, 14, 8, fill=INK, rx=1.5, stroke=None), "translate(4 -4) rotate(-50)")]
    for (x, y, icon) in [(70, 20, bulb), (200, 16, pin), (330, 24, spanner)]:
        sk.add(circle(x, y, 13, sw=2))
        sk.add(g(icon, f"translate({x} {y + 1})"))

    # the hand-off: a note carried from the chatbot's answer to search, then on to a video
    note = [rect(-11, -8, 22, 16, sw=1.6, rx=1), lines(-7, -3, [14, 9], gap=5, sw=1.2)]
    sk.add(arrow(96, 150, 126, 176, 158, 152, color=SPOT, sw=2.4, dash="5 4"))
    sk.add(arrow(240, 150, 268, 178, 300, 156, color=SPOT, sw=2.4, dash="5 4"))
    sk.add(g(note, "translate(126 168) rotate(-8)"))
    sk.add(g(note, "translate(270 170) rotate(7)"))

    # a desk, and the person seeking: looking up at the screens
    sk.add(g(bust(sk, hair="bun", shirt="stripe", glasses=True, depth=60), "translate(200 194) scale(1.75)"))
    sk.add(rect(5, 262, 390, 34, fill=PAPER, sw=2.6))
    sk.add(hatch_strip(sk, 8, 266, 392, 266, depth=7, side=1, slant=40))
    # a tea glass and a notebook on the desk
    sk.add(path("M330 238 L333 262 H349 L352 238 Z", fill=PAPER, sw=2))
    sk.add(path("M331 246 H351", sw=1.2))
    sk.add(path("M335 247 L337 260 H345 L347 247 Z", fill=SPOT, stroke=None))
    sk.add(g([rect(0, 0, 58, 12, sw=2, rx=1), path("M6 4 H40 M6 8 H30", sw=1.1)], "translate(40 250) rotate(-3)"))
    sk.edges = frame_edges(sk)
    return sk


# ------------------------------------------------------------------ 3. betting apps in India


def betting_india() -> Sketch:
    """Recruitment and harm, side by side: ads promise easy money (a crash game's plane
    climbing, coins); the apps' one-star reviews describe withdrawals that never arrive."""
    sk = Sketch(33, "A phone shows a betting ad, a little plane climbing a rising line over a pile of coins; beside it, a stack of one-star reviews and a locked withdrawal button.")
    sk.add(frame(sk, dots=24, avoid=[(30, 20, 340, 260)]))

    # the phone with the ad
    p = [path("M6 2 Q0 3 0 12 L0 222 Q0 232 10 232 L104 232 Q114 232 114 222 L114 12 Q114 2 104 2 Z", fill=INK, sw=2.4)]
    p.append(rect(7, 16, 100, 200, fill=PAPER, sw=1.4, rx=3))
    p.append(circle(19, 30, 6, fill=INK, stroke=None))
    p.append(lines(30, 27, [44, 28], gap=6, sw=1.8))
    p.append(rect(13, 44, 88, 96, fill=SPOT, sw=1.8, rx=2))
    p.append(hatch_fill(sk, "M14 139 L14 132 Q50 132 70 112 T100 62 L100 139 Z", (13, 60, 88, 80), gap=3.2, angle=-40, sw=1.1))
    p.append(path("M16 132 Q50 132 70 112 T98 64", stroke=PAPER, sw=3.2))
    # the plane, at the tip of the curve
    plane = "M9 0 L-7 -2.5 L-10 -8 L-13 -7 L-10 -1 L-13 3 L-6 2.5 L-2 9 L1.5 9 L0 2 Z"
    p.append(g(path(plane, fill=PAPER, sw=1.3), "translate(96 60) rotate(-48) scale(1.25)"))
    # coins
    for k in range(5):
        cy = 128 - k * 5
        p.append(f'<path d="M20 {cy} v4 a10 4 0 0 0 20 0 v-4" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
        p.append(f'<ellipse cx="30" cy="{cy}" rx="10" ry="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
    p.append(f'<ellipse cx="30" cy="108" rx="5" ry="1.8" fill="none" stroke="{SPOT}" stroke-width="1.4"/>')
    p.append(lines(16, 154, [70, 56, 76], gap=8, sw=2))
    p.append(rect(16, 184, 82, 20, fill=INK, rx=10, stroke=None))
    p.append(path("M40 194 H74", stroke=PAPER, sw=2.6))
    sk.add(g(p, "translate(34 30) rotate(-5 57 117)"))

    # from install to complaint
    sk.add(arrow(150, 58, 186, 22, 222, 52, color=SPOT, sw=2.6, dash="5 4"))

    # one-star reviews, a stack of them
    def review(stars_filled=1):
        r = [card(sk, 150, 74)]
        r.append(circle(14, 14, 7, fill="none", sw=1.6))
        r.append(hatch_fill(sk, "M7 14 A7 7 0 1 1 21 14 A7 7 0 1 1 7 14 Z", (6, 6, 16, 16), gap=2.6, angle=-40, sw=1))
        r.append(lines(27, 11, [46, 30], gap=6, sw=1.8))
        for i in range(5):
            r.append(star(14 + i * 15, 34, 6, fill=INK if i < stars_filled else PAPER, sw=1.3))
        r.append(lines(9, 50, [126, 110, 72], gap=8, sw=1.5))
        return r

    sk.add(g(review(), "translate(222 98) rotate(6 75 37)"))
    sk.add(g(review(), "translate(214 84) rotate(-3 75 37)"))
    sk.add(g(review(), "translate(206 66) rotate(2 75 37)"))

    # the withdrawal: an hourglass and a padlocked button
    # the withdrawal button, locked, and still waiting
    sk.add(g([rect(0, 0, 134, 34, fill=PAPER, rx=17, sw=2.6), path("M18 17 H66", sw=2.8)], "translate(226 206)"))
    lock = [rect(-10, -3, 20, 16, fill=SPOT, sw=2, rx=2), path("M-6 -3 V-9 A6 6 0 0 1 6 -9 V-3", sw=2.4), circle(0, 4, 2, fill=PAPER, stroke=None)]
    sk.add(g(lock, "translate(328 222)"))
    sk.edges = frame_edges(sk)
    return sk


# ------------------------------------------------------------------ 4. polarization


def polarization() -> Sketch:
    """Binary polarization detection across 22 languages. The model that did best first
    learned related tasks (hate, toxicity, abuse, gender-based violence): the books it
    stands on."""
    sk = Sketch(44, "Two speech bubbles in different scripts clash in the middle, under a magnifying glass that stands on a stack of books.")
    sk.add(frame(sk, dots=24, avoid=[(14, 50, 372, 240)]))
    rng = sk.rng

    # small bubbles in other scripts, along the top
    for (x, y, w, kind, tail) in [(20, 16, 58, "tamil", "bl"), (96, 22, 46, "latin", "bl"), (258, 22, 50, "arabic", "br"), (324, 14, 56, "deva", "br")]:
        sk.add(g([bubble(sk, w, 22, tail=tail, sw=2), script_marks(kind, 8, 15, w - 16, sw=1.4, rng=rng)], f"translate({x} {y})"))

    # the two sides, pushing against each other
    left = [bubble(sk, 162, 74, tail="bl", fill=SPOT, sw=2.6)]
    for i in range(3):
        left.append(script_marks("deva", 16, 24 + i * 18, [128, 112, 74][i], color=PAPER, sw=1.8, rng=rng))
    sk.add(g(left, "translate(16 64) rotate(-4 81 37)"))
    right = [bubble(sk, 162, 74, tail="br", fill=PAPER, sw=2.6)]
    for i, k in enumerate(["latin", "arabic", "latin"]):
        right.append(script_marks(k, 22, 26 + i * 18, [120, 100, 84][i], sw=1.8, rng=rng))
    sk.add(g(right, "translate(222 78) rotate(4 81 37)"))

    # the books it read first, stacked in the middle
    books = [(160, 20, INK, "latin"), (146, 18, SPOT, "deva"), (156, 19, PAPER, "latin"), (138, 17, INK, "deva")]
    y = 290
    for i, (w, h, fill, marks) in enumerate(books):
        x = 200 - w / 2 + [0, -6, 4, -2][i]
        sk.add(rect(x, y - h, w, h, fill=fill, sw=2.2, rx=2))
        band = PAPER if fill in (INK, SPOT) else INK
        sk.add(path(f"M{f(x + 9)} {y - h} V{y} M{f(x + w - 9)} {y - h} V{y}", stroke=band, sw=1.2))
        sk.add(g(script_marks(marks, 0, 0, 44, color=band, sw=1.3, rng=rng), f"translate({f(x + w / 2 - 22)} {f(y - h / 2 + 4)})"))
        y -= h
    top = y

    # a reading glass on a stand, its lens over the clash
    sk.add(f'<ellipse cx="200" cy="{top - 3}" rx="22" ry="5" fill="{INK}"/>')
    sk.add(path(f"M200 {top - 4} V158", sw=10))
    sk.add(path(f"M200 {top - 4} V158", stroke=SPOT, sw=5))
    cx, cy, r = 200, 116, 38
    sk.add(circle(cx, cy, r, fill=PAPER, sw=0, stroke=None, extra=' fill-opacity="0.55"'))
    # inside the lens, the clash, enlarged: the edges of both bubbles and a spark
    sk.add(g(spiky(sk, 13, n=8, inner=0.5, fill=SPOT, sw=2), f"translate({cx} {cy})"))
    sk.add(circle(cx, cy, r, fill="none", sw=7))
    sk.add(path(f"M{cx - 24} {cy - 14} Q{cx - 20} {cy - 26} {cx - 6} {cy - 30}", stroke=INK, sw=2))
    sk.edges = frame_edges(sk)
    return sk


# ------------------------------------------------------------------ 5. modelling toxicity, peace-bots


def toxicity_model() -> Sketch:
    """Users transform the toxicity they receive and pass it on; peace-bots placed in the
    network lower what their neighbours are exposed to, depending on where they sit."""
    sk = Sketch(55, "A network of people in circles. Spiky terracotta toxicity travels along some links; two small robots, peace-bots, sit at hubs and the links past them are calm.")
    sk.add(frame(sk, dots=30))

    nodes = {
        "a": (58, 62, "short"), "b": (150, 42, "long"), "c": (250, 64, "curly"), "d": (346, 48, "parted"),
        "e": (96, 150, "bun"), "f": (196, 150, "BOT"), "g": (306, 140, "short"),
        "h": (50, 238, "parted"), "i": (150, 244, "long"), "j": (258, 236, "BOT"), "k": (350, 232, "bun"),
    }
    toxic = [("a", "b"), ("b", "e"), ("a", "e"), ("c", "d"), ("d", "g"), ("c", "f")]
    calm = [("f", "e"), ("f", "g"), ("f", "i"), ("f", "j"), ("j", "i"), ("j", "k"), ("g", "k"), ("e", "h"), ("h", "i"), ("b", "c")]
    R = 21

    def ends(p, q):
        (x1, y1, _), (x2, y2, _) = nodes[p], nodes[q]
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        return x1 + ux * (R + 3), y1 + uy * (R + 3), x2 - ux * (R + 6), y2 - uy * (R + 6)

    for p, q in calm:
        x1, y1, x2, y2 = ends(p, q)
        sk.add(path(f"M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}", sw=1.6, extra=' stroke-dasharray="1 5"'))
    for p, q in toxic:
        x1, y1, x2, y2 = ends(p, q)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        sk.add(path(f"M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}", sw=7.5))
        sk.add(path(f"M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}", stroke=SPOT, sw=3.6))
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        sk.add(g(path("M-5 -6 L4 0 L-5 6", sw=2.4), f"translate({f(x2 - 1)} {f(y2)}) rotate({f(ang)})"))
        sk.add(g(spiky(sk, 7, n=7, inner=0.6, sw=1.6), f"translate({f(mx)} {f(my)})"))

    for key, (x, y, kind) in nodes.items():
        cid = sk.uid("n")
        sk.defs.append(f'<clipPath id="{cid}"><circle cx="{x}" cy="{y}" r="{R}"/></clipPath>')
        sk.add(circle(x, y, R, fill=PAPER, sw=0))
        if kind == "BOT":
            inner = g(robot(), f"translate({x} {y + 6}) scale(0.72)")
            sk.add(f'<g clip-path="url(#{cid})">{inner}</g>')
            sk.add(circle(x, y, R, fill="none", sw=2.6))
            sk.add(circle(x, y, R + 4.5, fill="none", sw=1.4))
        else:
            person = g(bust(sk, hair=kind, depth=30, shirt={"a": "black", "d": "stripe", "c": "spot"}.get(key, "white"), moustache=key == "h"),
                       f"translate({x - 2} {y - 2}) scale(0.62)")
            sk.add(f'<g clip-path="url(#{cid})">{person}</g>')
            sk.add(circle(x, y, R, fill="none", sw=2.6))
    sk.edges = frame_edges(sk)
    return sk


# ------------------------------------------------------------------ 6. Indic LLMs


def indic_llms() -> Sketch:
    """What the models learn from: the web holds shelves of English and very little in
    Indian languages (Hindi, the third most spoken language in the world, is about 0.2% of
    Common Crawl). Models do well in the five biggest languages; past them, it is a guess."""
    sk = Sketch(66, "A bookshelf: the top shelf packed with books; on the lower shelf a few books in Indian scripts, thinning out to almost nothing. A robot reads one of them.")
    sk.add(frame(sk, dots=26, avoid=[(18, 20, 280, 250)]))
    rng = sk.rng

    # the case
    sk.add(rect(18, 18, 276, 250, fill=PAPER, sw=3))
    sk.add(hatch_fill(sk, "M18 18 H32 V268 H18 Z M280 18 H294 V268 H280 Z", (18, 18, 276, 250), gap=3, angle=90, sw=1))
    sk.add(path("M32 18 V268 M280 18 V268", sw=2.4))
    for y in (130, 252):
        sk.add(rect(32, y, 248, 10, fill=PAPER, sw=2.4))
        sk.add(hatch_strip(sk, 34, y + 11, 278, y + 11, depth=6, side=1, slant=40))
    sk.add(rect(18, 268, 276, 8, fill=INK, stroke=None))

    # top shelf: packed tight, English
    x = 34
    while x < 276:
        w = rng.choice([7, 8, 9, 10, 12, 14])
        if x + w > 278:
            w = 278 - x
        if w < 5:
            break
        h = rng.choice([86, 92, 96, 100, 104])
        fill = rng.choice([INK, INK, PAPER, PAPER, PAPER])
        sk.add(g(book(w, h, fill=fill, marks="latin" if w >= 10 else None, rng=rng), f"translate({x} 130)"))
        x += w
    # lower shelf: the Indian languages, thinning out
    x = 34
    langs = [(20, 96, "deva"), (17, 90, "deva"), (15, 94, "tamil"), (14, 86, "deva"), (13, 88, "tamil"),
             (9, 80, None), (7, 84, None), (6, 76, None)]
    for i, (w, h, marks) in enumerate(langs):
        sk.add(g(book(w, h, fill=SPOT if i < 5 else PAPER, marks=marks, rng=rng), f"translate({x} 252)"))
        x += w
    # two thin books leaning in the empty space
    sk.add(g(book(5, 78, fill=PAPER, bands=False), f"translate({x + 2} 252) rotate(18)"))
    sk.add(g(book(4, 70, fill=SPOT, bands=False), f"translate({x + 44} 252) rotate(-6)"))
    sk.add(stipple(sk, x + 56, 168, 270 - x - 56, 80, 10))
    sk.add(path(f"M{x + 70} 150 q6 -5 12 0 M{x + 120} 176 q6 -5 12 0", sw=1.2))  # cobwebby nothing

    # the robot, reading a thin book
    rb = [
        rect(-26, 30, 52, 70, fill=PAPER, sw=2.6, rx=8),
        rect(-14, 44, 28, 22, fill=SPOT, sw=2, rx=3),
        circle(-5, 55, 3.4, fill=PAPER, sw=1.4), circle(6, 55, 3.4, fill=PAPER, sw=1.4),
        path("M-6 22 V30 M6 22 V30", sw=2.2),
        g(robot(), "translate(0 4) scale(1.25)"),
    ]
    # arms holding up a book
    rb.append(path("M-24 44 Q-40 38 -34 18", sw=6.2))
    rb.append(path("M-24 44 Q-40 38 -34 18", stroke=PAPER, sw=2.6))
    rb.append(g([rect(-4, -26, 30, 40, fill=SPOT, sw=2.2, rx=1.5), path("M11 -26 V14", sw=1.2), script_marks("deva", 2, -8, 20, color=PAPER, sw=1.3, rng=rng)], "translate(-58 24) rotate(-12)"))
    sk.add(g(rb, "translate(338 150)"))
    sk.add(f'<ellipse cx="338" cy="254" rx="36" ry="4" fill="{INK}"/>')
    sk.edges = frame_edges(sk)
    return sk


# ------------------------------------------------------------------ 7. the Uli dataset


def uli() -> Sketch:
    """Experts who have faced or responded to online gendered abuse define and annotate it:
    a post with the slur struck out, three questions, and the annotators who answer them."""
    sk = Sketch(77, "A social media post with one word blacked out. Below it, three questions with tick boxes and a pencil, and four annotators in circles.")
    sk.add(frame(sk, dots=22, avoid=[(36, 16, 330, 270)]))

    # the post
    post = [card(sk, 300, 116)]
    post.append(circle(20, 20, 10, fill="none", sw=1.8))
    post.append(hatch_fill(sk, "M10 20 A10 10 0 1 1 30 20 A10 10 0 1 1 10 20 Z", (9, 9, 22, 22), gap=2.6, angle=45, sw=1.1))
    post.append(lines(38, 15, [70, 44], gap=8, sw=2.2))
    post.append(path("M14 50 H134 M14 66 H60 M134 66 H196 M14 82 H262 M14 98 H176", sw=2.6))
    post.append(rect(68, 58, 58, 15, fill=INK, rx=2, stroke=None))   # the slur, struck out
    post.append(path("M142 50 H276 M204 66 H282", sw=2.6))
    post.append(path("M206 72 H280", stroke=SPOT, sw=3))
    sk.add(g(post, "translate(48 18) rotate(-2 150 58)"))

    # three questions to answer, and the pencil
    q = [card(sk, 178, 82, rx=3)]
    for i, ticked in enumerate([True, False, True]):
        y = 16 + i * 25
        q.append(rect(12, y - 8, 16, 16, fill=SPOT if ticked else PAPER, sw=2, rx=2))
        if ticked:
            q.append(path(f"M15.5 {y} l4 4 7 -9", stroke=PAPER, sw=2.4))
        q.append(path(f"M38 {y}h{[118, 96, 128][i]}", sw=2.2))
    sk.add(g(q, "translate(40 170) rotate(-2 89 41)"))
    pencil = [rect(0, -4.5, 70, 9, fill=SPOT, sw=2), path("M70 -4.5 L82 0 L70 4.5 Z", fill=PAPER, sw=2),
              path("M78 -1.4 L82 0 L78 1.4 Z", fill=INK, stroke=None), rect(-8, -4.5, 8, 9, fill=INK, stroke=None), path("M4 0 H64", stroke=PAPER, sw=1)]
    sk.add(g(pencil, "translate(150 268) rotate(-38)"))

    # the annotators, in circles like the story's poster portraits
    people = [(268, 194, "long", "white", False), (330, 178, "bun", "spot", True), (300, 250, "bob", "black", False), (362, 240, "short", "stripe", False)]
    for x, y, hair, shirt, glasses in people:
        cid = sk.uid("n")
        sk.defs.append(f'<clipPath id="{cid}"><circle cx="{x}" cy="{y}" r="25"/></clipPath>')
        sk.add(circle(x, y, 25, fill=PAPER, sw=0, stroke=None))
        inner = g(bust(sk, hair=hair, shirt=shirt, glasses=glasses, depth=30), f"translate({x - 2} {y - 3}) scale(0.74)")
        sk.add(f'<g clip-path="url(#{cid})">{inner}</g>')
        sk.add(circle(x, y, 25, fill="none", sw=2.6))
    sk.edges = frame_edges(sk)
    return sk


# ------------------------------------------------------------------ 8. toxicity on Twitter


def toxicity_twitter() -> Sketch:
    """Users as transformers of toxicity: amplifiers send out more than they receive,
    attenuators less, copycats about the same (93% of users)."""
    sk = Sketch(88, "Three people, each receiving an angry message and passing it on: the first sends on a much bigger one, the second a smaller one, the third the same.")
    sk.add(frame(sk, dots=24, avoid=[(14, 20, 372, 160)]))

    cols = [
        # x, incoming size, outgoing size, hair, shirt
        (70, 10, 27, "short", "black"),
        (200, 24, 10, "bun", "white"),
        (330, 17, 17, "curly", "stripe"),
    ]
    for i, (x, rin, rout, hair, shirt) in enumerate(cols):
        # the message coming in, from the top left, and going out, to the top right
        sk.add(g([spiky(sk, rin, n=9 if rin < 15 else 12, inner=0.7, fill=PAPER, sw=2), scribble(sk, rin * 1.0, rin * 0.5, sw=1.5)], f"translate({x - 32} {40 + (24 - rin) * 0.6})"))
        sk.add(g([spiky(sk, rout, n=9 if rout < 15 else 13, inner=0.7, fill=SPOT, sw=2.2), scribble(sk, rout * 1.0, rout * 0.5, color=PAPER, sw=1.6)], f"translate({x + 32} {92 - rout * 0.4})"))
        sk.add(arrow(x - 32, 46 + rin, x - 26, 108, x - 12, 136, sw=2))
        sk.add(arrow(x + 8, 136, x + 22, 118, x + 28, 94 + rout * 0.6, sw=2, color=INK))
        sk.add(g(bust(sk, hair=hair, shirt=shirt, depth=80, glasses=(i == 1), moustache=False, mouth="line" if i == 1 else "smile"), f"translate({x} 196) scale(1.3)"))
    # the ground they stand on, a ruled table edge
    sk.add(rect(5, 262, 390, 34, fill=PAPER, sw=2.6))
    sk.add(hatch_strip(sk, 8, 266, 392, 266, depth=7, side=1, slant=40))
    sk.edges = frame_edges(sk)
    return sk


SCENES = {
    "gambling-ads-eu-uk": ads_eu_uk,
    "information-seeking": info_seeking,
    "betting-apps-india": betting_india,
    "polarization-detection": polarization,
    "toxicity-mitigation": toxicity_model,
    "indic-llms": indic_llms,
    "uli-dataset": uli,
    "toxicity-twitter": toxicity_twitter,
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[1:]
    for name, fn in SCENES.items():
        if only and name not in only:
            continue
        with open(os.path.join(OUT, f"{name}.svg"), "w") as fh:
            fh.write(fn().svg())
        print("wrote", name)
