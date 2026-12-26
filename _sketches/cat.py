"""
A sleeping cat for the home page, beside the email address. NOT ON THE SITE: the owner took it off
for now (December 2026). To bring it back, only if they ask:

    python3 _sketches/cat.py        # writes assets/img/cat.svg

then print it after the address in _layouts/about.html, at 64px wide, in a flex row that wraps:

    <img src="{{ '/assets/img/cat.svg' | relative_url }}" alt="" width="134" height="71">

An Indian street cat: ginger and white, a ringed tail, curled up wherever it is warm. It started
from the cat in the owner's research portfolio (HomeArt.svelte). What keeps it a cat and not a
fox, which is what the first version looked like: a round face wider than it is tall, small ears
set far apart, eyes and nose low on the face, long whiskers, a thin ringed tail with a dark tip.

Drawn with the same brush as the rest (brush.py) and shown about 64px wide, so its lines are as
heavy as a press icon's. The tail moves the way a hand-drawn cartoon does: it is drawn again in
each of FRAMES poses, and a little CSS inside the SVG shows them one after another. It holds
still for anyone who has asked their system for less motion.
"""

from __future__ import annotations

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brush import INK, PAPER, SPOT, Sketch, f  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img", "cat.svg")
COAT = "ginger and white"  # or "ginger", all over
LW = 3.4
W, H = 134, 71
ORIGIN = (3, -20)  # trims the paper round it, so it sits close to the text
FRAMES = 20  # poses in one swish there and back
SECONDS = 2.6  # how long that takes; keep SECONDS / FRAMES a round number, so poses meet exactly

BODY = "M20 84 C10 64 24 33 56 29 C84 26 101 45 101 65 C101 78 95 85 84 85 Z"
FACE = "M9 59 C8 45 20 36.4 37 36.4 C54 36.4 66 45 65 59 C64 72.4 52 79 37 79 C22 79 10 72.4 9 59 Z"


def tail(sk: Sketch, phase: float) -> None:
    """One pose. The spine leaves the rump along the floor and curls up; the sway grows towards
    the tip and arrives there late, which is what makes it look soft."""
    x, y, n, length = 88.0, 76.0, 34, 54.0
    pts = [(x, y)]
    for i in range(n):
        t = (i + 0.5) / n
        up = max(0, (t - 0.22) / 0.78)
        turn = math.radians(40 - 45 * min(1, t * 3) - 100 * min(1, up * 1.5) + 38 * up * math.sin(phase - 1.5 * up))
        x += math.cos(turn) * length / n
        y += math.sin(turn) * length / n
        pts.append((x, y))

    def line(p):
        return "M" + " L".join(f"{f(a)} {f(b)}" for a, b in p)

    sk.stroke(line(pts), 7.4 + LW * 2, ends=(1, 1), press=0.03)
    sk.stroke(line(pts), 7.4, SPOT, ends=(1, 1), press=0.03)
    for k in (14, 20, 26):  # rings, square across the spine
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        a = math.atan2(y1 - y0, x1 - x0) + math.pi / 2
        dx, dy = 4.4 * math.cos(a), 4.4 * math.sin(a)
        sk.stroke(f"M{f(x0 - dx)} {f(y0 - dy)} L{f(x0 + dx)} {f(y0 + dy)}", 2.8, ends=(1, 1))
    sk.stroke(line(pts[-5:]), 8, ends=(1, 1), press=0.03)


def body(sk: Sketch, white: bool) -> None:
    sk.fill(BODY, SPOT)
    with sk.clip(BODY):  # tabby stripes over the back
        for d in ("M66 25 C71 33 71 41 67 48", "M81 29 C87 37 87 45 83 52", "M95 40 C99 47 98 54 94 60"):
            sk.stroke(d, 4.6, ends=(1, 0.25))
    sk.stroke(BODY, LW, light=0.2)
    sk.stroke("M66 83 C63 70 72 61 83 63 C88 64 91 67 92 70", 3, ends=(0.8, 0.3))  # the hind leg
    for x in (28, 47):  # front paws, under the chin
        sk.shape(f"M{x - 9} 85 C{x - 10} 76.6 {x + 9} 76.6 {x + 9} 85 Z", PAPER if white else SPOT, 3)


def head(sk: Sketch, white: bool) -> None:
    with sk.at(0, 0, rot=-4, about=(37, 58)):
        for d in ("M13 48 C10.6 40 11 32.6 13.4 28.4 C14.6 26.6 16.4 26.6 18 27.6 C23.6 30.6 28 34.6 31 39 Z",
                  "M61 48 C63.4 40 63 32.6 60.6 28.4 C59.4 26.6 57.6 26.6 56 27.6 C50.4 30.6 46 34.6 43 39 Z"):
            sk.shape(d, SPOT, LW, light=0.1)
        for d in ("M17.4 38 C17 34.6 17.4 33 18 32 C20.6 33.6 22.6 35.4 24 37.4", "M56.6 38 C57 34.6 56.6 33 56 32 C53.4 33.6 51.4 35.4 50 37.4"):
            sk.stroke(d, 2, ends=(0.4, 0.4))
        sk.fill(FACE, SPOT)
        with sk.clip(FACE):
            if white:  # a blaze between the eyes, opening out over the cheeks
                sk.fill("M37 41 C39 49 43 54 51 55.4 C59 56.6 64 60 72 62 L72 90 L2 90 L2 62 C10 60 15 56.6 23 55.4 C31 54 35 49 37 41 Z", PAPER)
            for d in ("M27 35 L28.6 44", "M47 35 L45.4 44") + (() if white else ("M37 35 L37 45",)):
                sk.stroke(d, 3.4, ends=(1, 0.3))
        sk.stroke(FACE, LW, light=0.2)
        for d in ("M18 60 C20.6 65.2 27.4 65.2 30 60.8", "M56 60 C53.4 65.2 46.6 65.2 44 60.8"):  # asleep
            sk.stroke(d, 3.2, ends=(0.7, 0.7))
        sk.fill("M34.2 65.4 C35.6 64.4 38.4 64.4 39.8 65.4 C39.8 66.8 38 68.6 37 69 C36 68.6 34.2 66.8 34.2 65.4 Z", INK)
        sk.stroke("M37 68.4 C36.8 71.8 33.4 72.4 31.8 70.6 M37 68.4 C37.2 71.8 40.6 72.4 42.2 70.6", 2, ends=(0.9, 0.7))
        for d in ("M15 67.8 L-1 65.4", "M15.6 71 L1 73.8", "M59 67.8 L75 65.4", "M58.4 71 L73 73.8"):  # whiskers
            sk.stroke(d, 1.8, ends=(0.9, 0.5))


def cat(coat: str = COAT, pose: int | None = None) -> str:
    """The animated drawing, or a single pose of it."""
    white = coat == "ginger and white"
    sk = Sketch(41, "A small ginger cat, curled up asleep, swishing its tail", W, H, wander=0.5, rough=0.1)
    if pose is None:
        sk.out.append(
            "<style>"
            f".t{{visibility:hidden;animation:t {SECONDS}s step-end infinite}}"
            f"@keyframes t{{0%{{visibility:visible}}{f(100 / FRAMES)}%,100%{{visibility:hidden}}}}"
            "@media (prefers-reduced-motion:reduce){.t{animation:none}.still{visibility:visible}}"
            "</style>"
        )
    for i in range(FRAMES) if pose is None else [pose]:
        still = " still" if i == 4 else ""  # the pose to hold when there is no motion
        if pose is None:
            sk.out.append(f'<g class="t{still}" style="animation-delay:{(i / FRAMES - 1) * SECONDS:.2f}s">')
        with sk.at(*ORIGIN):
            tail(sk, 2 * math.pi * i / FRAMES)
        if pose is None:
            sk.out.append("</g>")
    with sk.at(*ORIGIN):
        body(sk, white)
        head(sk, white)
    return sk.svg()


if __name__ == "__main__":
    svg = cat()
    with open(OUT, "w") as fh:
        fh.write(svg)
    print(f"wrote cat ({len(svg) // 1024} KB)")
