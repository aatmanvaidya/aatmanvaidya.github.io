"""
Icon-sized ink drawings, one per item on the press page (_pages/press.md, _data/press.yml).

    python3 _sketches/press_icons.py          # writes assets/img/press/*.svg

They are shown at about 52px, so each is one motif drawn with heavy lines on a 100x100
canvas, in the same black ink and terracotta as the paper drawings (see ink.py).
"""

from __future__ import annotations

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ink import INK, PAPER, SPOT, f, g, head, path, script_marks  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img", "press")
S = 100       # canvas
LW = 4.2      # the main line
LW2 = 3.0     # details


class Icon:
    def __init__(self, title: str):
        self.title = title
        self.body: list[str] = []
        self.defs: list[str] = []
        self.n = 0

    def uid(self, p: str) -> str:
        self.n += 1
        return f"{p}{self.n}"

    def add(self, *parts: str) -> None:
        self.body.extend(parts)

    def svg(self) -> str:
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}" role="img" aria-label="{self.title}">\n'
            f"<title>{self.title}</title>\n<defs>\n"
            '<filter id="ink" x="-5%" y="-5%" width="110%" height="110%">'
            '<feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="7" result="w"/>'
            '<feDisplacementMap in="SourceGraphic" in2="w" scale="1.6" xChannelSelector="R" yChannelSelector="G"/>'
            "</filter>\n" + "\n".join(self.defs) + "\n</defs>\n"
            '<g filter="url(#ink)" stroke-linecap="round" stroke-linejoin="round">\n'
            + "\n".join(self.body)
            + "\n</g>\n</svg>\n"
        )


def circle(cx, cy, r, fill=PAPER, sw=LW, stroke=INK):
    st = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ""
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"{st}/>'


def rect(x, y, w, h, fill=PAPER, sw=LW, rx=0, stroke=INK):
    st = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ""
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" fill="{fill}"{st}/>'


def shadow(ic: Icon, d: str, dx=4, dy=4):
    """A hatched drop shadow under a shape: the '////' the larger drawings use, kept coarse."""
    cid = ic.uid("s")
    ic.defs.append(f'<clipPath id="{cid}"><path d="{d}" transform="translate({dx} {dy})"/></clipPath>')
    lines = "".join(f"M{x} 0 L{x - 100} 100" for x in range(0, 210, 5))
    return f'<g clip-path="url(#{cid})">{path(lines, sw=1.6)}</g>'


def rrect_d(x, y, w, h, r):
    return (f"M{x + r} {y} H{x + w - r} Q{x + w} {y} {x + w} {y + r} V{y + h - r} Q{x + w} {y + h} {x + w - r} {y + h} "
            f"H{x + r} Q{x} {y + h} {x} {y + h - r} V{y + r} Q{x} {y} {x + r} {y} Z")


# ------------------------------------------------------------------ the icons


def pulitzer() -> Icon:
    """Decode and Tattle mapped the supply chain behind AI 'undressing' tools: a woman's
    photograph, taken and chained into a market she never agreed to."""
    ic = Icon("A woman's photograph with a chain hooked through it")
    d = rrect_d(18, 14, 50, 62, 4)
    ic.add(shadow(ic, d), path(d, fill=PAPER, sw=LW))
    face = g(head(hair="long", mouth="line"), "translate(42 50) scale(1.05)")
    cid = ic.uid("c")
    ic.defs.append(f'<clipPath id="{cid}"><rect x="22" y="18" width="42" height="54"/></clipPath>')
    ic.add(f'<g clip-path="url(#{cid})">{face}</g>')
    # a chain running from the photo's corner off the edge
    for i, (cx, cy, rot) in enumerate([(70, 72, 40), (79, 81, -50), (88, 90, 40)]):
        ic.add(g(f'<rect x="-7" y="-3.6" width="14" height="7.2" rx="3.6" fill="none" stroke="{SPOT if i != 1 else INK}" stroke-width="{LW2 + 0.4}"/>',
                 f"translate({cx} {cy}) rotate({rot})"))
    return ic


def dfl() -> Icon:
    """Open source AI as policy: an open padlock, with code on it."""
    ic = Icon("An open padlock with code brackets on it")
    body = rrect_d(20, 44, 56, 42, 6)
    ic.add(shadow(ic, body))
    ic.add(path("M32 44 V30 A16 16 0 0 1 64 30 V34", sw=LW + 2.6))
    ic.add(path("M32 44 V30 A16 16 0 0 1 64 30 V34", stroke=PAPER, sw=2))
    ic.add(path(body, fill=SPOT, sw=LW))
    ic.add(path("M40 57 L33 65 L40 73 M56 57 L63 65 L56 73 M51 55 L45 75", stroke=PAPER, sw=LW2 + 0.4))
    return ic


def cdt() -> Icon:
    """How Tamil speech is moderated: a Tamil speech bubble, half of it greyed out by the platform."""
    ic = Icon("A speech bubble in Tamil script, half of it hatched over")
    d = "M14 18 H86 Q90 18 90 22 V62 Q90 66 86 66 H40 L26 80 L29 66 H14 Q10 66 10 62 V22 Q10 18 14 18 Z"
    ic.add(shadow(ic, d))
    ic.add(path(d, fill=PAPER, sw=LW))
    import random
    rng = random.Random(4)
    ic.add(g(script_marks("tamil", 0, 0, 58, sw=LW2, rng=rng), "translate(20 36)"))
    ic.add(g(script_marks("tamil", 0, 0, 46, sw=LW2, rng=rng), "translate(20 54)"))
    # the half the platform took down
    cid = ic.uid("c")
    ic.defs.append(f'<clipPath id="{cid}"><rect x="54" y="20" width="34" height="44"/></clipPath>')
    hatch = "".join(f"M{x} 10 L{x - 50} 70" for x in range(50, 150, 4.5 if False else 5))
    ic.add(f'<g clip-path="url(#{cid})"><rect x="54" y="20" width="34" height="44" fill="{PAPER}"/>{path(hatch, stroke=SPOT, sw=2)}</g>')
    ic.add(path("M54 20 V64", sw=LW2))
    ic.add(path(d, sw=LW))
    return ic


def forklore() -> Icon:
    """The maintainer of Feluda, Tattle's engine for multilingual, multimodal content
    (named for Satyajit Ray's detective): a magnifying glass over a branching commit graph."""
    ic = Icon("A magnifying glass over a branching line of commits")
    ic.add(path("M62 62 L82 82", sw=LW + 7))
    ic.add(path("M64 64 L81 81", stroke=SPOT, sw=LW + 1))
    ic.add(circle(42, 42, 28, fill=PAPER, sw=LW + 1.6))
    ic.add(path("M34 62 V22 M34 52 Q34 40 52 36 V30", sw=LW2))
    for (x, y, fill) in [(34, 26, PAPER), (34, 42, PAPER), (34, 58, PAPER), (52, 30, SPOT)]:
        ic.add(circle(x, y, 4.6, fill=fill, sw=LW2))
    ic.add(path("M22 30 Q24 20 33 17", sw=2.2))
    return ic


def wef() -> Icon:
    """Lessons from the Deepfakes Analysis Unit's WhatsApp tipline: a phone showing a face,
    split by the seam where the face was swapped."""
    ic = Icon("A phone showing a face with a glitch through it")
    d = rrect_d(26, 8, 46, 84, 8)
    ic.add(shadow(ic, d))
    ic.add(path(d, fill=INK, sw=LW))
    ic.add(rect(31, 18, 36, 62, fill=PAPER, sw=0, stroke=None, rx=2))
    cid = ic.uid("c")
    ic.defs.append(f'<clipPath id="{cid}"><rect x="31" y="18" width="36" height="62"/></clipPath>')
    top = g(head(hair="short", mouth="smile"), "translate(48 52) scale(0.95)")
    ic.add(f'<g clip-path="url(#{cid})">{top}</g>')
    # the glitch: a band of the face slid sideways and the seam marked in terracotta
    ic.add(path("M31 54 H67", stroke=SPOT, sw=3.6))
    ic.add(path("M33 59 H44 M52 59 H65", stroke=INK, sw=1.6))
    ic.add(path("M45 13 H53", stroke=PAPER, sw=2))
    return ic


def nyt() -> Icon:
    """A small army against a flood of deepfakes: a wave of video frames."""
    ic = Icon("A wave carrying video frames")
    wave = "M6 80 C14 52 34 30 58 30 C80 30 90 46 82 58 C76 66 64 62 66 54 C68 48 76 50 74 54"
    ic.add(path("M6 80 C14 52 34 30 58 30 C80 30 90 46 82 58 C76 66 64 62 66 54 L66 54 C56 60 40 70 30 88 Z", fill=SPOT, stroke=None))
    ic.add(path(wave, sw=LW))
    ic.add(path("M6 88 C30 84 60 90 94 86", sw=LW))
    for (x, y, r) in [(22, 64, -24), (42, 50, -12), (40, 74, -6)]:
        frame = [rect(-9, -7, 18, 14, fill=PAPER, sw=LW2, rx=1.5), path("M-2.4 -3.6 L3.6 0 L-2.4 3.6 Z", fill=INK, stroke=None)]
        ic.add(g(frame, f"translate({x} {y}) rotate({r})"))
    return ic


def nieman() -> Icon:
    """Journalists on the frontline: a reporter's notebook with a voice clip's waveform,
    the doubtful stretch marked."""
    ic = Icon("A reporter's notebook with an audio waveform, part of it marked")
    d = rrect_d(18, 16, 62, 72, 4)
    ic.add(shadow(ic, d))
    ic.add(path(d, fill=PAPER, sw=LW))
    for x in range(26, 76, 9):
        ic.add(path(f"M{x} 10 V22", sw=LW2))
    heights = [6, 14, 22, 10, 26, 30, 18, 8, 16, 12]
    for i, hgt in enumerate(heights):
        x = 25 + i * 5.2
        ic.add(path(f"M{f(x)} {f(54 - hgt / 2)} V{f(54 + hgt / 2)}", stroke=SPOT if 4 <= i <= 6 else INK, sw=3))
    ic.add(path("M44 32 H62 V76 H44 Z", stroke=SPOT, sw=1.8, extra=' stroke-dasharray="3 3"'))
    ic.add(path("M26 82 H54", sw=2))
    return ic


def dpga() -> Icon:
    """Digital public goods guarding elections: a ballot going into a box, ticked."""
    ic = Icon("A ballot box with a ticked ballot going in")
    box = "M16 48 H84 V88 H16 Z"
    ic.add(shadow(ic, box))
    ic.add(g([rect(0, 0, 32, 40, fill=PAPER, sw=LW2 + 0.4, rx=1.5),
              rect(6, 8, 8, 8, fill=SPOT, sw=2.2), path("M7.5 12 l2 2.4 4 -5", stroke=PAPER, sw=2),
              path("M18 12 H27 M6 24 H26 M6 31 H20", sw=2.2)], "translate(32 10) rotate(6 16 20)"))
    ic.add(path(box, fill=INK, sw=LW))
    ic.add(path("M10 48 H90", sw=LW + 1))
    ic.add(path("M34 48 H66", stroke=PAPER, sw=2.4))
    # a shield on the front: guarding the count
    ic.add(path("M50 56 L62 60 V69 Q62 78 50 83 Q38 78 38 69 V60 Z", fill=SPOT, stroke=PAPER, sw=2.4))
    ic.add(path("M44 69 l4 4 7 -8", stroke=PAPER, sw=2.6))
    return ic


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
    for name, fn in ICONS.items():
        with open(os.path.join(OUT, f"{name}.svg"), "w") as fh:
            fh.write(fn().svg())
        print("wrote", name)
