"""
One drawing per paper for the research page (_pages/publications.md, _layouts/bib.html).

    python3 _sketches/paper_sketches.py              # writes assets/img/publication_preview/*.svg
    python3 _sketches/paper_sketches.py uli-dataset  # only this one

Each drawing carries the paper's main finding, in the manner of Reechik Banerjee's drawings for
Diagram Chasing's "Votes in a Name" (AGENTS.md, section 4). brush.py is the pen, people.py the
figures, props.py the objects. Standard library only.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brush import INK, PAPER, SPOT, Sketch, ellipse_d, rect_d  # noqa: E402
from people import person, portrait  # noqa: E402
from props import (  # noqa: E402
    arrow, bolt_arrow, book, bubble, bulb, burst, card, claw, cog, cross, flat_book, football, magnifier, padlock, panel,
    phone, robot_head, rules, seven, star, swear, tick, tube, writing,
)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img", "publication_preview")


# ------------------------------------------------------------------ 1. EU and UK gambling ads


def ads_eu_uk() -> Sketch:
    """Advertisers leave targeting open (a wide-mouthed funnel: anyone is eligible); Meta's
    delivery, the cog in the black machine, decides who sees the ad by what it shows. The
    football slip comes out to a crowd of men, the slot reels to a couple of women."""
    sk = Sketch(11, "Two gambling ads drop into one wide black funnel with a cog on it. The football betting slip comes out to a crowd of men; the slot machine to two women.")
    with panel(sk, 18, avoid=[(10, 10, 130, 100), (260, 10, 130, 100), (120, 40, 160, 150), (10, 150, 270, 150), (270, 180, 130, 120)]):
        # the sports ad: a football and a slip
        with sk.at(24, 20, rot=-5):
            card(sk, 104, 78)
            sk.dot(15, 13, 4.6)
            rules(sk, 25, 10.5, [40, 24], gap=5.6)
            sk.shape(rect_d(11, 23, 85, 46, 2), SPOT, 2)
            with sk.at(34, 46):
                football(sk, 15)
            with sk.at(60, 28, rot=7):
                sk.shape(rect_d(0, 0, 28, 36, 1), PAPER, 1.8)
                rules(sk, 5, 8, [18, 12, 16], gap=6.4, w=1.6)
                with sk.at(17, 29):
                    tick(sk, 9, w=2.2)
        # the casino ad: three reels and a lever
        with sk.at(272, 11, rot=5):
            sk.stroke("M101 48 L112 47 L112 24", 3.6, ends=(1, 1))
            card(sk, 104, 78)
            sk.dot(15, 13, 4.6)
            rules(sk, 25, 10.5, [36, 26], gap=5.6)
            sk.mass(rect_d(11, 23, 85, 46, 3))
            for i in range(3):
                sk.fill(rect_d(16.5 + i * 25.4, 29, 22, 34, 2), PAPER)
                with sk.at(27.6 + i * 25.4, 46):
                    seven(sk, 21, SPOT if i == 1 else INK, 4)
            sk.shape(ellipse_d(112, 21, 5), SPOT, 2)

        arrow(sk, "M126 58 C146 56 164 66 172 88", 2.4, dash=5.5)
        arrow(sk, "M274 58 C254 56 238 66 230 88", 2.4, dash=5.5)

        # the machine: open wide at the top, the cog inside deciding
        sk.mass("M138 106 C152 116 250 116 264 106 L223 158 L223 174 L179 174 L179 158 Z", flecks=1.6)
        sk.shape(ellipse_d(201, 105, 63, 10.5), PAPER, 2.8)
        sk.mass(ellipse_d(201.6, 107, 51, 6), flecks=0)
        with sk.at(201, 140):
            cog(sk, 16.5)
        sk.stroke("M180 164.6 L222 164.4", 1.6, PAPER, ends=(1, 1))
        # out of it, a run of footballs one way, a couple of sevens the other
        for x, y, r in [(189, 186, 6.6), (174, 197, 7), (158, 208, 7.4)]:
            with sk.at(x, y):
                football(sk, r, 1.7)
        for x, y, rot in [(218, 187, 8), (238, 203, 16), (256, 222, 24)]:
            with sk.at(x, y, rot=rot):
                sk.mass(rect_d(-7.4, -8.4, 14.8, 16.8, 2.6), SPOT, flecks=0)
                seven(sk, 10.6, PAPER, 2.6)

        # who it reaches. Men, packed in; they look up at the machine
        back = [("side", "shirt", 46, 192), ("crop", "black", 84, 186), ("curly", "tee", 118, 197)]
        front = [("balding", "tee", 36, 238), ("crop", "stripe", 90, 240), ("side", "black", 142, 243), ("curly", "shirt", 186, 249)]
        for i, (hair, top, x, y) in enumerate(back + front):
            with sk.at(x, y, s=0.84, lw=1.0):
                person(sk, hair, top, mini=True, face="square" if i % 2 else "long", moustache="thick" if i == 3 else None, beard=i == 1)
        # and two women, turned towards it
        for hair, top, x, y in [("long", "dupatta", 300, 226), ("bun", "stripe", 349, 236)]:
            with sk.at(x, y, s=0.84, flip=True, lw=1.0):
                person(sk, hair, top, mini=True, face="soft")
    return sk


# ------------------------------------------------------------------ 2. information seeking


def info_seeking() -> Sketch:
    """Platforms specialise by intent, not topic: advice and explanation go to the chatbot,
    quick facts to search, how-to to video. And people carry a task across them by hand."""
    sk = Sketch(23, "Three windows, a chatbot, a search engine and a video, with dashed arrows from one to the next. Below, a woman in glasses holds up the note she carries between them.")
    with panel(sk, 16, avoid=[(10, 10, 380, 130), (90, 150, 220, 130)]):
        def window(w=112, h=94):
            card(sk, w, h)
            sk.stroke(f"M2 15 L{w - 1} 15", 2, ends=(1, 1))
            for i in range(3):
                sk.dot(11 + i * 7, 8, 1.9)

        # the chatbot: a question in black, a long answer with an idea in it
        with sk.at(16, 25, rot=-4):
            window()
            with sk.at(50, 21):
                bubble(sk, 54, 17, tail=(0.8, 6, 6), fill=INK, r=8)
                rules(sk, 9, 8.6, [34], w=2.2, color=PAPER)
            with sk.at(12, 46):
                bubble(sk, 80, 34, tail=(0.16, -5, 8), r=9, lw=2.1)
                with sk.at(18, 17):
                    bulb(sk, 0.92)
                rules(sk, 37, 11, [34, 28, 18], gap=6.6, w=1.9)
        # search: a bar, then ranked links
        with sk.at(146, 13, rot=1):
            window()
            sk.shape(rect_d(12, 22, 88, 16, 8), PAPER, 2.1)
            with sk.at(22, 29.4):
                sk.stroke(ellipse_d(0, 0, 3.6), 1.9)
                sk.stroke("M2.6 2.8 L6 6", 2.2, ends=(1, 1))
            sk.stroke("M34 30.4 L74 30", 1.9)
            for i, (a, b) in enumerate([(48, 76), (34, 68), (54, 80)]):
                sk.stroke(f"M14 {49 + i * 15} L{14 + a} {49 + i * 15}", 3.2, SPOT, ends=(1, 0.8))
                sk.stroke(f"M14 {55.4 + i * 15} L{14 + b} {55.4 + i * 15}", 1.6, ends=(1, 0.6))
        # video: a black screen, someone's hands-on how-to
        with sk.at(275, 23, rot=4):
            window()
            sk.mass(rect_d(10, 21, 92, 53, 2), flecks=1.3)
            sk.fill("M47 35 L68 47.6 L47 60 Z", PAPER)
            sk.stroke("M12 83 L100 83", 2, ends=(1, 1))
            sk.stroke("M12 83 L52 83", 4.6, SPOT, ends=(1, 1))
            sk.shape(ellipse_d(53, 83, 4.4), PAPER, 1.9)

        # the hand-offs
        arrow(sk, "M92 134 C108 152 138 150 152 122", 2.8, SPOT, dash=7, head=9)
        arrow(sk, "M250 122 C266 148 292 150 308 134", 2.8, SPOT, dash=7, head=9)

        # her desk, and what she carries
        with sk.at(214, 206, s=1.42, lw=1.12):
            with sk.at(-56, 12, rot=-8):
                sk.shape("M-17 -20 L17 -21 L17.6 10 L-16.6 11 Z", PAPER, 2)
                rules(sk, -11, -13.4, [22, 17, 21], gap=6.4, w=1.7)
                sk.stroke("M-11 5.6 L-2 5.4", 3, SPOT, ends=(1, 1))
            person(sk, "bun", "stripe", arm="hold", specs=True, nose="long")
        sk.fill(rect_d(0, 272, 400, 40), PAPER)
        sk.stroke("M2 272 L398 271", 2.8, ends=(1, 1))
        # tea, and a stack of notes
        with sk.at(318, 272):
            sk.shape("M-11 -30 L-8 0 L8 0 L11 -30 Z", PAPER, 2.2)
            sk.fill("M-9 -21 L-7 -2 L7 -2 L9 -21 Z", SPOT)
            sk.stroke("M-10 -21.4 L10 -21.4", 1.6, ends=(1, 1))
            sk.stroke("M-3 -37 C-6 -41 0 -43 -2.4 -48 M4 -37 C1 -41 7 -43 4.4 -48", 1.7, ends=(0.5, 0.4))
        with sk.at(36, 272):
            flat_book(sk, 64, 11, INK)
            with sk.at(5, -11, rot=-2):
                flat_book(sk, 54, 9, PAPER, lw=2)
    return sk


# ------------------------------------------------------------------ 3. betting apps in India


def betting_india() -> Sketch:
    """Recruitment and harm, side by side: the ad promises easy money (a crash game's plane
    climbing over a pile of coins); the reviews, one star each, are about withdrawals that
    never come."""
    sk = Sketch(34, "A hand holds up a phone with a betting ad on it: a little plane climbing a curve over a pile of coins. Beside it, a stack of one-star reviews and a padlocked button.")
    with panel(sk, 20, avoid=[(20, 14, 160, 280), (190, 40, 200, 230)]):
        # the hand behind the phone, and its sleeve
        sk.fill("M50 300 C50 268 38 250 34 226 L150 206 C164 232 150 262 146 300 Z", PAPER)
        sk.stroke("M54 300 C54 270 40 252 36 222", 2.8, ends=(1, 1))
        sk.stroke("M146 300 C146 268 162 250 158 206", 3, ends=(1, 1))
        sk.mass("M40 280 L160 276 L164 302 L36 302 Z", flecks=1.2)
        with sk.at(42, 22, rot=-4):
            phone(sk, 112, 214)
            # the ad: a post with a promise in it
            sk.dot(19, 27, 5)
            rules(sk, 29, 24, [42, 26], gap=6, w=2)
            ad = rect_d(13, 39, 86, 92, 2)
            sk.fill(ad, SPOT)
            with sk.clip(ad):
                sk.shade("M13 131 L13 122 C44 122 64 108 74 88 C80 76 84 66 87 57 L87 131 Z", gap=4.6, angle=-48, w=1.7)
                sk.stroke("M12 122 C44 122 64 108 74 88 C80 76 84 66 87 57", 5, PAPER, ends=(0.8, 0.9))
            sk.stroke(ad, 2.2)
            with sk.at(86, 53, rot=-58, s=1.3):  # the plane
                sk.shape("M15 0 C11 -3 5 -3 1 -2.6 L-5 -13 L-9 -13 L-6 -2.4 L-12 -2 L-15 -6 L-18 -6 L-16 1 L-18 7 L-15 7 L-12 3 L-6 3.4 L-9 13 L-5 13 L1 3.6 C5 4 11 3 15 0 Z", PAPER, 1.7, light=0.1)
            for k in range(6):  # coins, with one more dropping
                y = 123 - k * 6
                x = 31 + [0, 1.4, -0.8, 1, -1.2, 0.4][k]
                sk.shape(f"M{x - 13} {y - 3} C{x - 13} {y + 5} {x + 13} {y + 5} {x + 13} {y - 3} C{x + 13} {y - 8.6} {x - 13} {y - 8.6} {x - 13} {y - 3} Z", PAPER, 1.8, light=0.1)
                sk.stroke(f"M{x - 13} {y - 3} C{x - 12} {y + 1.4} {x + 12} {y + 1.4} {x + 13} {y - 3}", 1.4, ends=(1, 1))
            sk.shape(ellipse_d(33, 72, 6.4, 7), PAPER, 1.8)
            rules(sk, 14, 143, [74, 56, 68], gap=8, w=2.2)
            sk.mass(rect_d(14, 170, 84, 21, 10), flecks=0.6)
            sk.stroke("M38 180.6 L74 180", 3, PAPER, ends=(1, 1))
        # the fingers come round the far edge, the thumb over the near one
        for i, (x, y, rot) in enumerate([(160, 138, -7), (163, 158, -4), (163.6, 178, -1), (161, 197, 4)]):
            with sk.at(x, y, rot=rot):
                sk.shape("M4 -9.6 C-4 -10 -10 -10 -14 -6.6 C-18 -2 -17 5 -12 8 C-6 10.4 0 9.8 5 9.4 C14 8.4 13 -8.4 4 -9.6 Z", PAPER, 2.4)
                sk.stroke("M-15 -3 C-11.4 -4.6 -10 1 -13.6 4.4", 1.4, ends=(0.6, 0.6))
        sk.fill("M28 224 C24 204 26 190 34 176 C40 166 45 154 50 146 C57 140 65 146 63 154 C59 168 55 180 56 194 C58 212 50 230 44 236 Z", PAPER)
        sk.stroke("M33 232 C25 206 26 190 34 176 C40 166 45 154 50 146 C57 140 65 146 63 154 C59 168 55 180 56 194 C57 204 54 214 50 222", 2.8, ends=(0.8, 0.5))
        sk.stroke("M50 151 C54.6 147.6 59 151 57 157", 1.5, ends=(0.6, 0.6))

        # what the reviews say
        def review(front=False):
            card(sk, 158, 82)
            if not front:
                return
            sk.shape(ellipse_d(21, 19, 8.6), PAPER, 2)
            sk.shade(ellipse_d(21, 19, 8), gap=3.4, w=1.3)
            rules(sk, 36, 15.4, [52, 34], gap=7, w=2.1)
            for i in range(5):
                star(sk, 21 + i * 18.6, 42, 8.2, INK if i == 0 else PAPER, 1.8)
            rules(sk, 14, 60, [128, 96], gap=9, w=2)

        with sk.at(224, 76, rot=9, about=(79, 41)):
            review()
        with sk.at(217, 64, rot=-5, about=(79, 41)):
            review()
        with sk.at(211, 50, rot=2, about=(79, 41)):
            review(True)

        # the withdraw button, locked
        with sk.at(214, 206, rot=-2):
            sk.shape(rect_d(0, 0, 156, 44, 22), PAPER, 3)
            sk.hatch("M20 43.4 L136 43.4", depth=7, gap=3.6, w=1.8)
            sk.stroke("M24 21 L84 20.6", 4.4, ends=(1, 0.8))
            with sk.at(122, 25):
                padlock(sk, 1.45)
    return sk


# ------------------------------------------------------------------ 4. polarization


def polarization() -> Sketch:
    """Is this text polarized? One yes/no question, asked in 22 languages. The model that did
    best had first read its way through related tasks (hate, toxicity, abuse, gender-based
    violence): the pile of books it stands on to reach the quarrel."""
    sk = Sketch(47, "A black speech bubble and a white one, in different scripts, clash in mid-air. A small robot standing on a pile of books holds a magnifying glass up to the spark between them.")
    with panel(sk, 16, avoid=[(10, 10, 380, 130), (110, 130, 180, 170)]):
        # the two sides
        with sk.at(16, 34, rot=-3):
            bubble(sk, 164, 92, tail=(0.24, -12, 22), fill=INK, r=16)
            for i, wd in enumerate([122, 104, 74]):
                writing(sk, "deva", 20, 19 + i * 23, wd, size=12.6, w=2.3, color=PAPER, seed=7 + i)
        with sk.at(221, 30, rot=3):
            bubble(sk, 164, 92, tail=(0.78, 12, 22), r=16, lw=2.9, hatch=7)
            for i, (kind, wd) in enumerate([("tamil", 118), ("tamil", 124), ("tamil", 70)]):
                writing(sk, kind, 26, 18 + i * 22, wd, size=11.6, w=2.2, seed=21 + i)
        # smaller voices, further off
        for x, y, w_, kind, tail, sd in [(24, 172, 62, "latin", (0.7, 8, 10), 30), (58, 222, 56, "bangla", (0.75, 9, 9), 5), (318, 170, 60, "arabic", (0.3, -8, 10), 14), (288, 222, 58, "latin", (0.25, -9, 9), 13)]:
            with sk.at(x, y):
                bubble(sk, w_, 28, tail=tail, r=10, lw=2.1)
                writing(sk, kind, 9, 9.6, w_ - 17, size=9, w=1.6, seed=sd)

        # the books it read first
        y = 293
        for i, (w_, h, fill, script) in enumerate([(122, 18, INK, "latin"), (108, 16, PAPER, "deva"), (116, 17, INK, "tamil"), (98, 15, PAPER, "latin")]):
            with sk.at(200 - w_ / 2 + [2, -4, 5, -1][i], y):
                flat_book(sk, w_, h, fill, script)
            y -= h
        # the robot on top
        with sk.at(196, 187, lw=1):
            tube(sk, "M-8 28 L-8.6 39", 5)
            tube(sk, "M8 28 L8.6 39", 5)
            sk.mass("M-17 42 C-16 36 -4 36 -3 42 Z", flecks=0)
            sk.mass("M3 42 C4 36 18 36 20 42 Z", flecks=0)
            tube(sk, "M-17 14 C-29 18 -29 28 -23 33", 4.6)
            tube(sk, "M16 13 C31 13 36 2 32 -12", 4.8)
            sk.shape(rect_d(-17, 6, 34, 25, 6), PAPER, 2.5)
            sk.mass(rect_d(-9, 12, 18, 11, 2), flecks=0)
            with sk.at(-1, -13, s=0.84, lw=0.95):
                robot_head(sk, mood="look")
        # its glass, held up to the clash
        with sk.at(200, 84):
            magnifier(sk, 34, 40, rot=71, lw=6.4)
            burst(sk, 22, n=9, inner=0.52, lw=2.6, squash=1)
        with sk.at(227.4, 172, rot=-20, s=0.92):
            claw(sk)
    return sk


# ------------------------------------------------------------------ 5. modelling toxicity, peace-bots


def toxicity_model() -> Sketch:
    """Users transform the toxicity they receive and pass it on. Peace-bots placed in the
    network take it in and send on something calmer: jagged on one side of them, quiet on the
    other."""
    sk = Sketch(58, "A network of people in circles. On the left, jagged terracotta arrows of toxicity pass between them and run into two robots, the peace-bots. On the right, the links are calm dotted lines.")
    with panel(sk, 18):
        P = {
            "a": (48, 58), "b": (148, 48), "c": (48, 160), "d": (84, 250), "e": (142, 148),
            "g": (346, 52), "h": (354, 150), "i": (326, 248),
        }
        bots = {"x": (240, 116, 38), "y": (200, 240, 33)}
        R = 28

        def cut(p, q, rp, rq):
            (x1, y1), (x2, y2) = p, q
            L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
            ux, uy = (x2 - x1) / L, (y2 - y1) / L
            return x1 + ux * rp, y1 + uy * rp, x2 - ux * rq, y2 - uy * rq

        def dotted(p, q, rp, rq):
            x1, y1, x2, y2 = cut(p, q, rp + 5, rq + 5)
            n = max(3, round((((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5) / 8.4))
            for i in range(n + 1):
                sk.dot(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n, 1.7)

        X, Y = bots["x"][:2], bots["y"][:2]
        for q, r in ((P["g"], R), (P["h"], R), (P["i"], R)):
            dotted(X, q, 41, r)
        dotted(Y, P["i"], 36, R)
        dotted(X, Y, 41, 36)
        dotted(P["g"], P["h"], R, R)
        dotted(P["h"], P["i"], R, R)
        for a, b in [("a", "b"), ("a", "c"), ("c", "e"), ("b", "e"), ("c", "d")]:
            bolt_arrow(sk, *cut(P[a], P[b], R + 2, R + 4), kinks=1, amp=5.4, w=4.2)
        for a, to, r in (("b", X, 46), ("e", X, 46), ("d", Y, 41)):
            bolt_arrow(sk, *cut(P[a], to, R + 2, r), kinks=1, amp=5.4, w=4.2)

        faces = {
            "a": dict(hair="crop", top="black", brow="cross", mouth="shout"),
            "b": dict(hair="long", top="white", face="soft", brow="cross"),
            "c": dict(hair="balding", top="collar", moustache="thick", brow="cross"),
            "d": dict(hair="curly", top="spot", face="soft", brow="cross", mouth="shout"),
            "e": dict(hair="side", top="collar", face="square", brow="cross"),
            "g": dict(hair="bun", top="saree", flip=True, mouth="smile"),
            "h": dict(hair="turban", top="collar", flip=True, face="square", mouth="smile"),
            "i": dict(hair="scarf", top="white", flip=True, face="soft", mouth="smile"),
        }
        for k, kw in faces.items():
            portrait(sk, *P[k], R, **kw)
        for x, y, r in bots.values():
            ring = ellipse_d(x, y, r)
            sk.shape(ellipse_d(x, y, r + 4.6), INK, flecks=1)
            sk.fill(ring, PAPER)
            with sk.clip(ring):
                with sk.at(x, y + r * 0.04, s=r / 35, lw=1):
                    tube(sk, "M0 16 L0 26", 9)
                    sk.shape(rect_d(-24, 25, 48, 40, 9), PAPER, 2.4)
                    sk.mass(rect_d(-9, 32, 18, 12, 2), flecks=0)
                    robot_head(sk)
    return sk


# ------------------------------------------------------------------ 6. Indic LLMs


def indic_llms() -> Sketch:
    """What the models learn from: shelves of English, a few books in Hindi and the other large
    Indian languages, then almost nothing. Models do about as well as each language's shelf."""
    sk = Sketch(68, "A bookcase. The top shelf is packed with books; on the lower shelf a few terracotta books in Indian scripts thin out to an empty corner. A robot stands beside it, reading one of them.")
    with panel(sk, 12, avoid=[(10, 10, 270, 280), (280, 90, 110, 180)]):
        rng = sk.rng
        # the case
        sk.fill("M20 24 L262 21 L263 284 L19 285 Z", PAPER)
        sk.mass("M33 34 L250 32 L251 140 L33 141 Z", flecks=0)
        sk.fill("M33 160 L251 159 L251 268 L33 269 Z", PAPER)
        # top shelf: packed tight
        x = 34.5
        while x < 249:
            w_ = min(rng.choice([9, 11, 13, 15, 17, 19]), 249.5 - x)
            if w_ < 6:
                break
            h = rng.choice([84, 90, 94, 99, 78])
            fill = rng.choice([INK, PAPER, PAPER])
            with sk.at(x, 140):
                book(sk, w_, h, fill, "latin" if w_ > 12 and rng.random() < 0.8 else None)
            x += w_
        # lower shelf: Hindi first, then thinning out
        sk.hatch("M250 266 L250 164", depth=11, gap=4, w=1.7, vec=(-1, 0.82))
        x = 35
        for w_, h, script in [(27, 92, "deva"), (22, 84, "deva"), (18, 88, "bangla"), (17, 80, "tamil"), (11, 84, None), (7, 74, None)]:
            with sk.at(x, 268):
                book(sk, w_, h, SPOT, script)
            x += w_
        with sk.at(x + 24, 268, rot=-15):
            book(sk, 6.6, 74, PAPER, bands=False)
        # a cobweb where the rest should be
        sk.stroke("M250 161 L212 172 M250 161 L222 192 M250 161 L240 204", 1.3, ends=(1, 0.4))
        sk.stroke("M229 167.4 C230 175 233 178 236 178 C240 184 243 186 245.4 184", 1.2, ends=(0.8, 0.8))
        sk.stroke("M217 171 C219 182 224 187 228 186 C233 195 238 198 241.6 196", 1.2, ends=(0.8, 0.8))
        # rails and uprights
        for y in (141, 269):
            sk.shape(f"M20 {y} L262 {y - 1} L262 {y + 15} L20 {y + 16} Z", PAPER, 2.6)
            sk.hatch(f"M24 {y + 15.4} L258 {y + 14.6}", depth=8, gap=3.6, w=1.7)
        for x0 in (20, 249):
            sk.shape(f"M{x0} 24 L{x0 + 13} 23.8 L{x0 + 13} 285 L{x0} 285 Z", PAPER, 2.6)
            sk.stroke(f"M{x0 + 4.6} 34 C{x0 + 6} 80 {x0 + 3.6} 120 {x0 + 5} 156 M{x0 + 8.6} 120 C{x0 + 7.6} 170 {x0 + 9.6} 220 {x0 + 8} 274", 1.3, ends=(0.5, 0.4))
        sk.shape("M14 16 L269 13 L269 25 L14 27 Z", PAPER, 2.8)

        # the robot, with the one book it was given
        with sk.at(327, 176):
            sk.mass(ellipse_d(4, 106, 46, 4.6), flecks=0)
            for sx in (-12, 14):
                tube(sk, f"M{sx} 72 L{sx} 94", 7)
                sk.mass(f"M{sx - 10} 105 C{sx - 10} 94 {sx + 14} 94 {sx + 18} 105 Z", flecks=0.6)
            sk.shape(rect_d(-29, 6, 60, 68, 12), PAPER, 2.8)
            sk.hatch("M-28 62 L-28 20", depth=7, gap=3.6, w=1.8)
            sk.hatch("M-18 73 L18 73", depth=7, gap=3.6, w=1.8)
            tube(sk, "M-3 -10 L-3 4", 11)
            with sk.at(0, -36, s=1.3, lw=1.08):
                robot_head(sk, mood="down")
            tube(sk, "M30 22 C50 28 46 50 28 50", 6.6, w=2.5)
            # the open book
            with sk.at(2, 40, rot=-4):
                sk.shape("M0 -20 C-9 -26 -22 -26 -31 -22 L-31 15 C-22 11 -9 11 0 17 C9 11 22 11 31 15 L31 -22 C22 -26 9 -26 0 -20 Z", SPOT, 2.6)
                sk.stroke("M0 -20 L0 16.4", 2.2, ends=(1, 1))
                writing(sk, "deva", -25, -14.6, 20, size=8.6, w=1.9, color=PAPER, seed=2)
                writing(sk, "deva", -25, 0, 20, size=8.6, w=1.9, color=PAPER, seed=8)
                rules(sk, 6, -11.6, [18, 15, 18, 10], gap=6, w=1.8, color=PAPER)
            tube(sk, "M-29 22 C-52 28 -52 52 -32 52", 6.6, w=2.5)
            for hx, r_ in ((-30, 78), (31, -78)):
                with sk.at(hx, 51, rot=r_, s=0.86):
                    claw(sk)
    return sk


# ------------------------------------------------------------------ 7. the Uli dataset


def uli() -> Sketch:
    """Gendered abuse, judged by the people it is aimed at: a post with the slur in it struck
    out, and three annotators holding up what each of them says. They do not always agree."""
    sk = Sketch(79, "A social media post with one word blacked out. Below it, three annotators, one in a saree, one in a headscarf, one with short curly hair, hold up cards: two ticks and a cross.")
    with panel(sk, 16, avoid=[(30, 10, 340, 130), (20, 140, 370, 150)]):
        with sk.at(46, 18, rot=-1.6, about=(154, 52)):
            card(sk, 308, 104, r=8, lw=2.9)
            sk.shape(ellipse_d(29, 26, 12), PAPER, 2.2)
            with sk.clip(ellipse_d(29, 26, 11)):
                sk.mass("M16 42 C16 28 42 28 42 42 Z", flecks=0)
                sk.dot(29, 23, 5)
            rules(sk, 49, 21, [74, 46], gap=9, w=2.6)
            writing(sk, "deva", 22, 51, 104, size=12, w=2.3, seed=4)
            sk.mass("M134 47 L213 45 L214 65 L133 66 Z", flecks=1.6)
            writing(sk, "deva", 226, 51, 60, size=12, w=2.3, seed=17)
            writing(sk, "deva", 22, 78, 170, size=12, w=2.3, seed=31)
            for i, x in enumerate((232, 252, 272)):
                sk.dot(x, 26, 2.4)

        def judge(x, y, s, mark, **kw):
            with sk.at(x, y, s=s, lw=1.0):
                with sk.at(-55, 4, rot=[-9, 5, -5][len(kw) % 3]):  # the card and its stick
                    sk.stroke("M0 14 L0 50", 4.6, ends=(1, 1))
                    sk.shape(rect_d(-19, -24, 38, 38, 4), SPOT if mark else PAPER, 2.6)
                    with sk.at(0, -5):
                        (tick(sk, 24, PAPER, 6) if mark else cross(sk, 23, INK, 5.4))
                person(sk, arm="hold", hem=104, **kw)

        judge(98, 196, 1.04, True, hair="bun", top="saree", nose="long")
        judge(224, 200, 1.04, True, hair="scarf", top="tee", face="soft")
        judge(349, 194, 1.04, False, hair="curly", top="black", face="soft", nose="round", specs=True)
    return sk


# ------------------------------------------------------------------ 8. toxicity on Twitter


def toxicity_twitter() -> Sketch:
    """Users as transformers of toxicity: amplifiers send out more than they receive,
    attenuators less, copycats the same."""
    sk = Sketch(90, "Three people pass on an angry message. The first gets a small one and shouts out a huge one; the second gets a big one and lets out a small one; the third repeats it at the same size.")
    with panel(sk, 14, avoid=[(10, 10, 380, 280)]):
        cols = [
            # x, received (x, y, r, marks), sent (x, y, r, marks), who
            (66, (30, 128, 14, "@"), (88, 60, 43, "@/#!"), dict(hair="crop", top="black", brow="cross", mouth="shout", face="square")),
            (198, (172, 68, 32, "@/!"), (238, 122, 14, "@"), dict(hair="bun", top="saree", nose="long", mouth="smile")),
            (330, (290, 82, 23, "@/"), (357, 82, 23, "@/"), dict(hair="curly", top="stripe", face="soft", nose="round", mouth="flat")),
        ]
        for x, (rx, ry, rr, rm), (ox, oy, r, m), who in cols:
            with sk.at(rx, ry):
                burst(sk, rr, n=8 if rr < 16 else 11, fill=PAPER, lw=2.4, squash=0.92, inner=0.72)
                swear(sk, rr * (0.8 if len(rm) == 1 else 1.02), rm, w=1.7 + rr * 0.026)
            with sk.at(ox, oy):
                burst(sk, r, n=8 if r < 16 else 13 if r > 40 else 11, lw=2.8, squash=0.92, inner=0.72)
                swear(sk, r * (0.8 if len(m) == 1 else 1.02 if len(m) < 4 else 1.2), m, PAPER, w=1.9 + r * 0.035)
            with sk.at(x, 206, s=1.24, lw=1.1):
                person(sk, arm="down", hem=100, **who)
        # in at the ear, out at the mouth
        arrow(sk, "M22 146 C18 164 22 180 34 192", 2.6)
        arrow(sk, "M160 102 C150 130 152 166 167 192", 2.6)
        arrow(sk, "M282 110 C274 136 281 172 298 194", 2.6)
        arrow(sk, "M98 204 C116 190 120 146 108 108", 2.6)
        arrow(sk, "M230 206 C247 190 250 162 243 141", 2.6)
        arrow(sk, "M362 208 C380 190 380 142 367 111", 2.6)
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
