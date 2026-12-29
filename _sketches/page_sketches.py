"""
Drawings that sit beside a page's description (`illustration` in the page's front matter,
_layouts/page.html), not tied to one paper.

    python3 _sketches/page_sketches.py            # writes assets/img/pages/*.svg
    python3 _sketches/page_sketches.py research   # only this one

Same hand as the paper drawings (AGENTS.md, section 4), but with no panel round them: they stand
on the page beside the words, like the crowd in "Votes in a Name".
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brush import INK, PAPER, SPOT, Sketch, ellipse_d, rect_d  # noqa: E402
from people import fist, person  # noqa: E402
from props import bubble, card, cog, rules, tube  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img", "pages")


def research() -> Sketch:
    """What the research does: takes the screen off the everyday phone (the chat, the feed) to
    look at the machinery behind it. Someone who lives with it points at the part that does the
    harm, the terracotta cog; the researcher writes it down."""
    sk = Sketch(71, "A big phone with its screen taken off and leant against it, showing the cogs inside. A woman in a saree points at a terracotta cog, and a man beside her takes notes.", 366, 258)

    # the ground they all stand on
    sk.stroke("M6 251 C90 249 210 252.4 360 250", 2.4, ends=(0.4, 0.3))

    # the phone, open: black inside, the works in it
    with sk.at(100, 12):
        sk.mass(rect_d(0, 0, 112, 239, 13), flecks=1.4)
        sk.stroke(rect_d(7, 8, 98, 222, 7), 1.7, PAPER, ends=(1, 1))
        with sk.at(47, 45):
            cog(sk, 29)
        with sk.at(66, 101, rot=14):
            cog(sk, 31, color=SPOT)
        with sk.at(47, 158, rot=8):
            cog(sk, 29)
        with sk.at(78, 199, rot=4):
            cog(sk, 19)

    # its screen, leant against it: a chat and a post
    with sk.at(12, 43, rot=7, about=(0, 200)):
        card(sk, 92, 200, r=9, lw=2.9, hatch=7)
        with sk.at(30, 16):
            bubble(sk, 52, 26, tail=(0.66, 9, 8), fill=INK, r=10)
            rules(sk, 10, 13, [31], w=2.6, color=PAPER)
        with sk.at(11, 54):
            bubble(sk, 66, 40, tail=(0.18, -5, 9), r=11, lw=2.4)
            rules(sk, 11, 12.5, [44, 36, 22], gap=8, w=2.2)
        sk.dot(19, 119, 6)
        rules(sk, 31, 116, [44, 27], gap=7, w=2.1)
        sk.mass(rect_d(13, 132, 67, 42, 3), flecks=1.2)
        sk.fill("M39 143 L58 153 L39 163 Z", PAPER)
        rules(sk, 13, 183, [50], w=2.1)

    # the researcher, behind, writing it down
    with sk.at(320, 48, s=0.875, flip=True, lw=1.06):
        person(sk, "curly", "black", legs="white", arm="phone", full=True, mini=True, face="long", specs=True)
        with sk.at(15, 55, rot=10):
            card(sk, 0.1, 0.1, r=0, lw=0.1, hatch=0)
            sk.shape(rect_d(-15, -20, 32, 40, 2), PAPER, 2.4)
            rules(sk, -9, -11, [20, 15, 19], gap=7.4, w=2)
        with sk.at(10, 73, rot=62, s=0.8, lw=1):
            fist(sk, 2.1)

    # the woman who knows what it does, pointing at the cog
    with sk.at(260, 54.5, s=0.865, flip=True, lw=1.06):
        person(sk, "bun", "saree", arm=None, full=True, mini=True, face="soft", nose="long")
        tube(sk, "M-19 42 C-14 60 6 66 26 62 L54 57", 10.5, w=2.1)
        sk.shape("M-10 21.4 C-20 24 -29 29 -30 40 C-30 54 -20 66 -6 70 L2 53 C-6 50 -9 46 -9 40", PAPER, 2.2)
        sk.shape("M51 49 C56 45 62 44.4 67 46.4 L86 45.6 C90.6 46 90.6 52.6 86 53 L70 54 C71.4 59 69 65 62 65.6 C58 66 54 64.6 51 63 Z", PAPER, 2.1)
    return sk


def research_icon() -> Sketch:
    """The mark beside the page's title: a paper, with the finding in terracotta. Drawn like a press
    icon (AGENTS.md, 4.6): 100 x 100, one motif, heavy lines."""
    sk = Sketch(83, "A sheet of paper with a bar chart on it", 100, 100, wander=0.55, rough=0.12)
    with sk.at(0, 0, rot=-5, about=(50, 50)):
        page = "M19 7 L62 7 L82 27 L82 93 L19 93 Z"
        sk.shape(page, PAPER, 4)
        sk.mass("M61 7 L61 28 L82 28 Z", flecks=0)
        sk.stroke("M29 22 L51 22", 4, ends=(1, 0.8))
        sk.stroke("M29 34 L50 34", 3, ends=(1, 0.8))
        sk.mass(rect_d(29, 63, 11, 20), flecks=0)
        sk.mass(rect_d(45, 54, 11, 29), flecks=0)
        sk.mass(rect_d(61, 41, 11, 42), SPOT, flecks=0)
        sk.stroke("M26 84 L75 84", 3, ends=(1, 1))
    return sk


SCENES = {"research": research, "research-icon": research_icon}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[1:]
    unknown = [n for n in only if n not in SCENES]
    if unknown:
        sys.exit(f"no such drawing: {', '.join(unknown)}. Known: {', '.join(SCENES)}")
    for name, fn in SCENES.items():
        if only and name not in only:
            continue
        svg = fn().svg()
        with open(os.path.join(OUT, f"{name}.svg"), "w") as fh:
            fh.write(svg)
        print(f"wrote {name} ({len(svg) // 1024} KB)")
