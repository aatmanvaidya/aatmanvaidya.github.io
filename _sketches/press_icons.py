"""
Icon-sized ink drawings, one per item on the press page (_pages/press.md, _data/press.yml).

    python3 _sketches/press_icons.py                       # writes assets/img/press/*.svg
    python3 _sketches/press_icons.py wef-deepfakes-elections   # only this one

They are shown at about 52px, so each is one motif in heavy lines on a 100x100 canvas, drawn
with the same brush as the paper drawings (brush.py). Faces are the small-size ones (mini).
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brush import INK, PAPER, SPOT, Sketch, ellipse_d, rect_d  # noqa: E402
from people import HAIR_BACK, head  # noqa: E402
from props import card, magnifier, tick, writing  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img", "press")
LW = 4.0  # the main line: about 2px at display size
LW2 = 3.0  # details


def icon(seed: int, title: str) -> Sketch:
    """A 100x100 sketch with a steadier hand than the big ones, so small shapes keep their form."""
    return Sketch(seed, title, 100, 100, wander=0.55, rough=0.12)


def pulitzer() -> Sketch:
    """Decode and Tattle mapped the supply chain behind AI 'undressing' tools: a woman's
    photograph, hooked and chained into a market she never agreed to."""
    sk = icon(3, "A woman's photograph with a chain hooked through its corner")
    with sk.at(11, 7, rot=-4, about=(30, 38)):
        card(sk, 60, 75, r=3, lw=LW, hatch=0)
        inner = rect_d(6, 6, 48, 55)
        with sk.clip(inner):
            sk.fill(inner, PAPER)
            with sk.at(29, 34, s=1.05, lw=1):
                sk.mass(HAIR_BACK["long"], flecks=0)
                sk.shape("M-10 21 C-24 25 -29 32 -31 60 L36 60 C36 34 30 25 14 22 Z", PAPER, 2.8)
                sk.fill("M-10 10 L-9 24 C-4 31 9 31 12 24 L12 10 Z", PAPER)
                sk.stroke("M-9.4 21 C-4 31 9 31 12.6 22", 2.6, ends=(0.9, 0.9))
                head(sk, "long", mini=True, face="soft", w=2.6)
        sk.stroke(inner, 2.6, light=0)
    # the chain: a dark link on edge between two open ones
    def link(x, y, rot, color):
        with sk.at(x, y, rot=rot):
            sk.stroke(rect_d(-9.5, -5.6, 19, 11.2, 5.6), 7.6, INK, light=0)
            sk.stroke(rect_d(-9.5, -5.6, 19, 11.2, 5.6), 3.4, color, light=0)

    link(64, 69, 40, SPOT)
    link(84, 86, 40, SPOT)
    with sk.at(74, 77.5, rot=40):
        sk.stroke("M-7 0 L7 0", 7.4, ends=(1, 1))
    return sk


def dfl() -> Sketch:
    """Open source AI as policy: an open padlock, with code on it."""
    sk = icon(5, "An open padlock with code brackets on it")
    shackle = "M31 46 L31 29 C31 7 65 7 65 27 L65 33"
    sk.stroke(shackle, 11.5, ends=(1, 1), press=0.06)
    sk.stroke(shackle, 4.2, PAPER, ends=(1, 1), press=0.06)
    body = rect_d(16, 44, 66, 47, 8)
    sk.fill(body, SPOT)
    sk.hatch("M17 84 L17 52", depth=8, gap=4.4, w=2.4)
    sk.hatch("M23 90 L74 90", depth=8, gap=4.6, w=2.4)
    sk.stroke(body, LW, light=0.2)
    sk.stroke("M40 57 L29 67 L40 77.5", 4.4, PAPER, ends=(0.9, 0.9))
    sk.stroke("M58 57 L69 67 L58 77.5", 4.4, PAPER, ends=(0.9, 0.9))
    sk.stroke("M53 54.6 L45 80", 4, PAPER, ends=(0.9, 0.8))
    return sk


def cdt() -> Sketch:
    """How Tamil speech is moderated: a Tamil speech bubble, half of it blotted out."""
    sk = icon(8, "A speech bubble in Tamil script, half of it scribbled over")
    d = "M20 14 L82 13 C90 13 94 18 94 25 L94 58 C94 66 89 70 82 70 L46 70 C41 80 33 87 24 91 C28 84 29 77 28 70 L18 70 C10 70 6 65 6 58 L6 26 C6 18 11 14 20 14 Z"
    sk.fill(d, PAPER)
    writing(sk, "tamil", 17, 24, 70, size=14, w=4, seed=6)
    writing(sk, "tamil", 17, 46, 70, size=14, w=4, seed=12)
    with sk.clip(d):
        sk.fill("M57 8 L98 8 L98 74 L52 74 Z", SPOT)
        sk.shade("M57 8 L98 8 L98 74 L52 74 Z", gap=6.4, angle=-52, w=3)
        sk.stroke("M57 10 L52 74", 3.4, ends=(1, 1))
    sk.stroke(d, LW, light=0.24)
    return sk


def forklore() -> Sketch:
    """The maintainer of Feluda, Tattle's engine for multilingual, multimodal content (named
    for Satyajit Ray's detective): a magnifying glass over a branching commit graph."""
    sk = icon(12, "A magnifying glass over a branching line of commits")
    with sk.at(41, 41):
        magnifier(sk, 32, 27, rot=45, lw=6.4, grip=SPOT, glint=False)
    sk.stroke("M34 60 L34 22", 4, ends=(1, 1))
    sk.stroke("M34 51 C35 41 53 45 53 34", 4, ends=(1, 1))
    for x, y, fill in [(34, 22, PAPER), (34, 60, PAPER), (53, 30, SPOT)]:
        sk.shape(ellipse_d(x, y, 6.4 if fill == SPOT else 5.4), fill, 3.4, light=0.1)
    return sk


def wef() -> Sketch:
    """Lessons from the Deepfakes Analysis Unit's WhatsApp tipline: on a phone, a face made of
    two people, the seam between them showing."""
    sk = icon(15, "A phone showing a face made of two halves that do not match, with a terracotta seam between them")
    sk.mass(rect_d(21, 4, 58, 92, 10), flecks=1)
    screen = rect_d(26.5, 13, 47, 70, 3)
    sk.fill(screen, PAPER)
    sk.stroke("M44 8.6 L56 8.6", 2.2, PAPER, ends=(1, 1))
    top, low = rect_d(26, 12, 48, 34.5), rect_d(26, 46.5, 48, 37)
    with sk.clip(top):  # someone's eyes and hair ...
        with sk.at(45, 41, s=1.02, lw=1):
            head(sk, "bun", mini=True, w=2.8)
    with sk.clip(low):  # ... on someone else's jaw, slid sideways
        with sk.at(54, 41, s=1.02, lw=1):
            sk.shape("M-10 23 C-24 27 -29 34 -31 60 L36 60 C36 36 30 27 14 24 Z", PAPER, 2.8)
            head(sk, "crop", mini=True, beard=True, w=2.8)
    sk.stroke("M20 47 L80 46.4", 5.4, SPOT, ends=(1, 1), press=0.1)
    sk.stroke("M44 89.6 L56 89.6", 2.6, PAPER, ends=(1, 1))
    return sk


def nyt() -> Sketch:
    """A small army against a flood of deepfakes: a wave about to break, video in its crest."""
    sk = icon(19, "A big black wave about to break, carrying video frames")
    wave = (
        "M2 92 C4 60 18 24 50 14 C72 7 94 18 95 36 C96 48 86 56 77 51 C84 48 85 40 79 36 C70 31 59 38 58 52 "
        "C57 68 74 80 97 82 L97 95 L2 95 Z"
    )
    sk.mass(wave, flecks=2.4)
    # the light on its back, in long strokes
    sk.stroke("M13 82 C16 56 28 34 52 25", 2.8, PAPER, ends=(0.4, 0.4))
    sk.stroke("M43 72 C41 52 48 36 62 28", 2.4, PAPER, ends=(0.4, 0.4))
    sk.stroke("M50 86 C62 88 78 90 90 89", 2.2, PAPER, ends=(0.4, 0.4))
    for x, y, rot, s in [(31, 66, -28, 1), (72, 22, 14, 0.92)]:
        with sk.at(x, y, rot=rot, s=s, lw=1):
            sk.shape(rect_d(-14, -10.5, 28, 21, 3), SPOT if s == 1 else PAPER, 3.2)
            sk.fill("M-4.6 -6 L6.4 0 L-4.6 6.2 Z", PAPER if s == 1 else INK)
    return sk


def nieman() -> Sketch:
    """Journalists on the frontline: a reporter's notebook with a voice clip's waveform in it,
    the doubtful stretch marked."""
    sk = icon(22, "A reporter's notebook with an audio waveform drawn in it, part of it circled")
    with sk.at(14, 15, rot=-3, about=(36, 38)):
        card(sk, 70, 77, r=5, lw=LW, hatch=0)
        sk.hatch("M0.6 71 L0.6 12", depth=8, gap=4.6, w=2.3)
        sk.hatch("M5 76.4 L64 76.4", depth=8, gap=4.8, w=2.3)
        for i in range(6):
            x = 10 + i * 10
            sk.stroke(f"M{x} 7 C{x - 3} 0 {x - 1} -8 {x + 2} -6 C{x + 4} -4 {x + 3} 2 {x + 1.6} 5", 3, ends=(1, 0.8))
        # the clip: quiet, loud, quiet; the loud part is the one that was made up
        mark = ellipse_d(35, 42, 20, 29)
        sk.fill(mark, SPOT)
        sk.stroke(mark, LW2, light=0.1)
        for x, h, color in [(8.5, 11, INK), (24, 17, PAPER), (31.4, 38, PAPER), (38.8, 28, PAPER), (46.2, 14, PAPER), (61.5, 11, INK)]:
            sk.stroke(f"M{x} {42 - h / 2} L{x} {42 + h / 2}", 4.2, color, ends=(0.95, 0.95), press=0.1)
    return sk


def dpga() -> Sketch:
    """Digital public goods guarding elections: a ticked ballot going into a box with a shield."""
    sk = icon(26, "A black ballot box with a shield on it and a ticked ballot going in")
    with sk.at(31, 5, rot=5, about=(18, 20)):
        sk.shape(rect_d(0, 0, 38, 50, 2), PAPER, LW * 0.9)
        sk.shape(rect_d(6.4, 8, 13, 13, 2), SPOT, 2.6)
        with sk.at(13.2, 13.6):
            tick(sk, 10, PAPER, 3)
        sk.stroke("M24 11 L32 11 M24 18 L30 18 M7 28 L31 28", 2.8, ends=(1, 0.8))
    sk.mass("M13 47 L87 46 L85 94 L15 95 Z", flecks=1.6)
    sk.stroke("M8 47 L92 46", 7, ends=(1, 1), press=0.08)
    sk.stroke("M30 46.8 L70 46.4", 2.4, PAPER, ends=(1, 1))
    sk.fill("M50 53 C55 57 61 58.6 67 58.6 L66.4 71 C65 81 58 87 50 91 C42 87 35 81 33.6 71 L33 58.6 C39 58.6 45 57 50 53 Z", PAPER)
    sk.fill("M50 57.4 C54.6 60.4 59 61.8 63.6 62 L63 71 C61.8 78.6 56 83.4 50 86.8 C44 83.4 38.2 78.6 37 71 L36.4 62 C41 61.8 45.4 60.4 50 57.4 Z", SPOT)
    with sk.at(50, 71):
        tick(sk, 18, PAPER, 4.4)
    return sk


ICONS = {
    "pulitzer-undressing-economy": pulitzer,
    "dfl-open-source-ai": dfl,
    "cdt-tamil-moderation": cdt,
    "forklore-maintainer": forklore,
    "wef-deepfakes-elections": wef,
    "nyt-deepfakes-army": nyt,
    "nieman-journalists-deepfakes": nieman,
    "dpga-information-integrity": dpga,
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[1:]
    unknown = [n for n in only if n not in ICONS]
    if unknown:
        sys.exit(f"no such icon: {', '.join(unknown)}. Known: {', '.join(ICONS)}")
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        svg = fn().svg()
        with open(os.path.join(OUT, f"{name}.svg"), "w") as fh:
            fh.write(svg)
        print(f"wrote {name} ({len(svg) // 1024} KB)")
