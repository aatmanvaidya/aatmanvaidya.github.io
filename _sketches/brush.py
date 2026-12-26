"""
The brush: turns plain SVG path data into inked, hand-drawn-looking shapes.

Why this exists. The drawings follow Reechik Banerjee's illustrations for Diagram Chasing's
"Votes in a Name" (links in AGENTS.md, section 4.1). Those are drawn with a real brush: a line
swells and thins, tapers where it is lifted, has a slightly ragged edge, and black areas show
flecks of paper. A plain SVG stroke does none of that. So nothing here emits an SVG stroke:
every line is worked out as a filled outline whose width changes along its length.

How to use it: make a Sketch, call its methods, write sk.svg().

    sk.stroke(d, w)      a brush line along path data `d`
    sk.shape(d, fill, w) a filled shape with an outline (heavier on its right and lower sides)
    sk.mass(d)           solid brush black, with flecks of paper left in it
    sk.fill(d, color)    colour only
    sk.hatch(d, ...)     fat "////" wedges standing on an edge
    sk.shade(d, ...)     parallel lines filling a shape
    with sk.at(x, y, rot, s, flip):   move, turn, scale or mirror what is drawn inside
    with sk.clip(d):                  cut what is drawn inside to a shape

`d` is ordinary path data (M L H V C S Q T A Z, absolute or relative). Coordinates are canvas
units; line widths are canvas units too, and grow with the square root of the scale in `at`,
so small figures keep a heavy line. Standard library only.
"""

from __future__ import annotations

import math
import random
import re
from contextlib import contextmanager

INK = "#111000"  # the story's --color-black, oklch(16.76% 0.04 106.83)
PAPER = "#ffffff"
SPOT = "#ba5b38"  # the story's --color-accent, oklch(58.02% 0.132 40.3)

Pt = tuple[float, float]


# ------------------------------------------------------------------ path data -> points

_TOK = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
_ARGS = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7}


def _arc(p0: Pt, rx, ry, phi, large, sweep, p1: Pt) -> list[Pt]:
    """Points along an SVG elliptical arc, end included, start left out."""
    if rx == 0 or ry == 0 or p0 == p1:
        return [p1]
    ph = math.radians(phi)
    c, s = math.cos(ph), math.sin(ph)
    dx, dy = (p0[0] - p1[0]) / 2, (p0[1] - p1[1]) / 2
    x_, y_ = c * dx + s * dy, -s * dx + c * dy
    rx, ry = abs(rx), abs(ry)
    lam = (x_ / rx) ** 2 + (y_ / ry) ** 2
    if lam > 1:
        rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
    num = max(0.0, (rx * ry) ** 2 - (rx * y_) ** 2 - (ry * x_) ** 2)
    k = math.sqrt(num / ((rx * y_) ** 2 + (ry * x_) ** 2)) * (-1 if large == sweep else 1)
    cx_, cy_ = k * rx * y_ / ry, -k * ry * x_ / rx
    cx = c * cx_ - s * cy_ + (p0[0] + p1[0]) / 2
    cy = s * cx_ + c * cy_ + (p0[1] + p1[1]) / 2
    a0 = math.atan2((y_ - cy_) / ry, (x_ - cx_) / rx)
    a1 = math.atan2((-y_ - cy_) / ry, (-x_ - cx_) / rx)
    da = a1 - a0
    if sweep and da < 0:
        da += 2 * math.pi
    elif not sweep and da > 0:
        da -= 2 * math.pi
    n = max(6, int(abs(da) * 10))
    out = []
    for i in range(1, n + 1):
        a = a0 + da * i / n
        ex, ey = rx * math.cos(a), ry * math.sin(a)
        out.append((c * ex - s * ey + cx, s * ex + c * ey + cy))
    out[-1] = p1
    return out


def flatten(d: str) -> list[tuple[list[Pt], list[int], bool]]:
    """Path data as polylines: (points, indexes of the path's own nodes, closed?) per subpath."""
    toks = _TOK.findall(d)
    subs: list[tuple[list[Pt], list[int], bool]] = []
    pts: list[Pt] = []
    nodes: list[int] = []
    i, cmd = 0, ""
    cur, start, ctrl, last = (0.0, 0.0), (0.0, 0.0), None, ""

    def flush(closed: bool):
        nonlocal pts, nodes
        if len(pts) > 1:
            subs.append((pts, nodes, closed))
        pts, nodes = [], []

    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]
            i += 1
            if cmd in "Zz":
                if pts and math.dist(pts[-1], start) > 0.01:
                    pts.append(start)
                    nodes.append(len(pts) - 1)
                flush(True)
                cur, last = start, "Z"
                continue
        up, rel = cmd.upper(), cmd.islower()
        a = [float(t) for t in toks[i : i + _ARGS[up]]]
        i += _ARGS[up]
        ox, oy = cur if rel else (0.0, 0.0)
        if up == "M":
            flush(False)
            cur = start = (a[0] + ox, a[1] + oy)
            pts, nodes = [cur], [0]
            cmd = "l" if rel else "L"  # further pairs are lines
            last = "M"
            continue
        if not pts:
            pts, nodes = [cur], [0]
        if up == "L":
            new = [(a[0] + ox, a[1] + oy)]
        elif up == "H":
            new = [(a[0] + ox, cur[1])]
        elif up == "V":
            new = [(cur[0], a[0] + oy)]
        elif up in "CS":
            if up == "S":
                c1 = (2 * cur[0] - ctrl[0], 2 * cur[1] - ctrl[1]) if last in "CS" and ctrl else cur
                a = [c1[0] - ox, c1[1] - oy, *a]
            p1, p2, p3 = ((a[k] + ox, a[k + 1] + oy) for k in (0, 2, 4))
            n = max(8, int((math.dist(cur, p1) + math.dist(p1, p2) + math.dist(p2, p3)) / 1.2))
            n = min(n, 60)
            new = []
            for k in range(1, n + 1):
                t = k / n
                u = 1 - t
                new.append(tuple(u**3 * cur[j] + 3 * u * u * t * p1[j] + 3 * u * t * t * p2[j] + t**3 * p3[j] for j in (0, 1)))
            ctrl = p2
        elif up in "QT":
            if up == "T":
                c1 = (2 * cur[0] - ctrl[0], 2 * cur[1] - ctrl[1]) if last in "QT" and ctrl else cur
                a = [c1[0] - ox, c1[1] - oy, *a]
            p1, p2 = ((a[k] + ox, a[k + 1] + oy) for k in (0, 2))
            n = min(60, max(8, int((math.dist(cur, p1) + math.dist(p1, p2)) / 1.2)))
            new = []
            for k in range(1, n + 1):
                t = k / n
                u = 1 - t
                new.append(tuple(u * u * cur[j] + 2 * u * t * p1[j] + t * t * p2[j] for j in (0, 1)))
            ctrl = p1
        else:  # A
            new = _arc(cur, a[0], a[1], a[2], bool(a[3]), bool(a[4]), (a[5] + ox, a[6] + oy))
        pts.extend(new)
        nodes.append(len(pts) - 1)
        cur, last = pts[-1], up
    flush(False)
    return subs


# ------------------------------------------------------------------ path data for common shapes


def f(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def rect_d(x, y, w, h, r=0.0) -> str:
    if r <= 0:
        return f"M{f(x)} {f(y)}H{f(x + w)}V{f(y + h)}H{f(x)}Z"
    r = min(r, w / 2, h / 2)
    k = r * 0.45
    return (
        f"M{f(x + r)} {f(y)}H{f(x + w - r)}C{f(x + w - k)} {f(y)} {f(x + w)} {f(y + k)} {f(x + w)} {f(y + r)}"
        f"V{f(y + h - r)}C{f(x + w)} {f(y + h - k)} {f(x + w - k)} {f(y + h)} {f(x + w - r)} {f(y + h)}"
        f"H{f(x + r)}C{f(x + k)} {f(y + h)} {f(x)} {f(y + h - k)} {f(x)} {f(y + h - r)}"
        f"V{f(y + r)}C{f(x)} {f(y + k)} {f(x + k)} {f(y)} {f(x + r)} {f(y)}Z"
    )


def ellipse_d(cx, cy, rx, ry=None, start=-2.2) -> str:
    """An ellipse, begun at the upper left where a hand would begin it."""
    ry = rx if ry is None else ry
    x0, y0 = cx + rx * math.cos(start), cy + ry * math.sin(start)
    x1, y1 = cx - rx * math.cos(start), cy - ry * math.sin(start)
    return f"M{f(x0)} {f(y0)}A{f(rx)} {f(ry)} 0 0 1 {f(x1)} {f(y1)}A{f(rx)} {f(ry)} 0 0 1 {f(x0)} {f(y0)}Z"


def poly_d(pts, closed=True) -> str:
    return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts) + ("Z" if closed else "")


# ------------------------------------------------------------------ geometry helpers


def _area(p: list[Pt]) -> float:
    return sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p))) / 2


def _inside(p: Pt, poly: list[Pt]) -> bool:
    x, y = p
    hit = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i - 1], poly[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def _resample(p: list[Pt], step: float) -> list[Pt]:
    """Evenly spaced points along a polyline, both ends kept."""
    L = [0.0]
    for i in range(1, len(p)):
        L.append(L[-1] + math.dist(p[i - 1], p[i]))
    total = L[-1]
    if total < 1e-6:
        return [p[0], p[-1]]
    n = max(2, round(total / step))
    out, j = [], 0
    for k in range(n + 1):
        t = total * k / n
        while j < len(L) - 2 and L[j + 1] < t:
            j += 1
        seg = L[j + 1] - L[j] or 1
        u = (t - L[j]) / seg
        out.append((p[j][0] + (p[j + 1][0] - p[j][0]) * u, p[j][1] + (p[j + 1][1] - p[j][1]) * u))
    return out


class _Noise:
    """Smooth random values: 2-D, for the wander of the hand; 1-D, for its pressure."""

    def __init__(self, seed: int):
        r = random.Random(seed * 7919 + 13)
        self.v = [r.uniform(-1, 1) for _ in range(4096)]

    def at(self, x: float, y: float = 0.0, k: int = 0) -> float:
        xi, yi = math.floor(x), math.floor(y)
        u, v = x - xi, y - yi
        u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
        h = lambda a, b: self.v[(a * 157 + b * 2713 + k * 619) % 4096]  # noqa: E731
        top = h(xi, yi) * (1 - u) + h(xi + 1, yi) * u
        bot = h(xi, yi + 1) * (1 - u) + h(xi + 1, yi + 1) * u
        return top * (1 - v) + bot * v


# ------------------------------------------------------------------ the sketch


class Sketch:
    """One drawing. `seed` fixes everything random in it."""

    def __init__(self, seed: int, title: str, w: float = 400, h: float = 300, wander: float = 1.0, rough: float = 0.16):
        self.rng = random.Random(seed)
        self.title, self.w, self.h = title, w, h
        self.wander, self.rough = wander, rough
        self.noise = _Noise(seed)
        self.defs: list[str] = []
        self.out: list[str] = []
        self.n = 0
        self.m = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)  # current transform
        self.k = 1.0  # line-width factor that goes with it

    # ---- placing things

    @contextmanager
    def at(self, x=0.0, y=0.0, rot=0.0, s=1.0, flip=False, lw: float | None = None, about: Pt = (0, 0)):
        """Draw inside a moved, turned (degrees, about `about`), scaled, mirrored space."""
        old = self.m, self.k
        a = math.radians(rot)
        c, sn = math.cos(a) * s, math.sin(a) * s
        fx = -1 if flip else 1
        t = (c * fx, sn * fx, -sn, c)
        ax, ay = about
        e = x + (ax if about != (0, 0) else 0) - t[0] * ax - t[2] * ay
        g = y + (ay if about != (0, 0) else 0) - t[1] * ax - t[3] * ay
        A, B, C, D, E, F = self.m
        self.m = (
            A * t[0] + C * t[1], B * t[0] + D * t[1], A * t[2] + C * t[3], B * t[2] + D * t[3],
            A * e + C * g + E, B * e + D * g + F,
        )
        self.k = self.k * (math.sqrt(s) if lw is None else lw)
        yield self
        self.m, self.k = old

    def _runs(self, d: str):
        """Subpaths in canvas space, each cut into runs at its sharp corners."""
        for pts, nodes, closed in flatten(d):
            A, B, C, D, E, F = self.m
            q = [(A * x + C * y + E, B * x + D * y + F) for x, y in pts]
            cuts = [0]
            for n in nodes[1:]:
                if 0 < n < len(q) - 1 and _turn(q, n) > 26:
                    cuts.append(n)
            cuts.append(len(q) - 1)
            smooth_close = closed and len(q) > 3 and _turn_close(q) <= 26
            runs = []
            for a, b in zip(cuts, cuts[1:]):
                seg = q[a : b + 1]
                L = sum(math.dist(seg[i - 1], seg[i]) for i in range(1, len(seg)))
                if L < 1e-3:
                    continue
                step = 1.2 if L < 16 else 1.7 if L < 60 else 2.2
                seg = _thin(_resample(seg, step), step * 1.9)
                runs.append([self._wob(p) for p in seg])
            yield runs, closed, smooth_close

    def _wob(self, p: Pt) -> Pt:
        """Move a canvas point a little, by the wander of the hand. The move depends only on
        where the point is, so lines that touch keep touching."""
        x, y = p
        w, n = self.wander, self.noise.at
        return (
            x + w * (0.95 * n(x / 46, y / 46, 1) + 0.38 * n(x / 13, y / 13, 2)),
            y + w * (0.95 * n(x / 46, y / 46, 3) + 0.38 * n(x / 13, y / 13, 4)),
        )

    # ---- writing

    @staticmethod
    def _enc(p: list[Pt], corners: frozenset[int] = frozenset()) -> str:
        """A closed outline as compact relative path data, in tenths of a unit. The points are
        joined with curves; only those listed in `corners` stay sharp."""
        n = len(p)
        mid = lambda i, j: ((p[i][0] + p[j][0]) / 2, (p[i][1] + p[j][1]) / 2)  # noqa: E731
        at = p[0] if 0 in corners else mid(-1, 0)
        ax, ay = round(at[0] * 10), round(at[1] * 10)
        out, last = [f"M{ax} {ay}"], ""

        def put(cmd: str, *pts: Pt):
            nonlocal ax, ay, last
            nums = []
            for x, y in pts:
                nums += [round(x * 10) - ax, round(y * 10) - ay]
            if not any(nums):
                return
            txt = "" if cmd == last else cmd
            for v in nums:
                txt += str(v) if v < 0 or txt == cmd else f" {v}"
            out.append(txt)
            ax, ay, last = round(pts[-1][0] * 10), round(pts[-1][1] * 10), cmd

        i = 1 if 0 in corners else 0
        while i < n:
            if i in corners:
                put("l", p[i])
            else:
                j = (i + 1) % n
                put("q", p[i], p[j] if j in corners else mid(i, j))
            i += 1
        return "".join(out) + "z"

    def _emit(self, polys: list, color: str) -> None:
        """Write outlines, each a list of points or (points, corners), as one path."""
        d = ""
        for p in polys:
            p, c = p if isinstance(p, tuple) else (p, frozenset())
            if len(p) < 3:
                continue
            if _area(p) < 0:  # all one way round, so overlaps never cancel out
                p, c = p[::-1], frozenset(len(p) - 1 - i for i in c)
            d += self._enc(p, c)
        if d:
            fill = "" if color == INK else f' fill="{color}"'
            self.out.append(f'<path{fill} d="{d}"/>')

    @staticmethod
    def _join(runs: list[list[Pt]], smooth: bool) -> tuple[list[Pt], frozenset[int]]:
        """Runs end to end as one outline, remembering where its corners are."""
        p: list[Pt] = []
        c = set()
        for r in runs:
            if p and math.dist(p[-1], r[0]) < 1e-6:
                r = r[1:]
            else:
                c.add(len(p))
            p += r
            c.add(len(p) - 1)
        if len(p) > 3 and math.dist(p[0], p[-1]) < 1e-6:
            c.discard(len(p) - 1)
            p.pop()
            if smooth:
                c.discard(0)
        return p, frozenset(c)

    # ---- the brush

    def _ribbon(self, p: list[Pt], w: float, ends: tuple[float, float], press: float, light: float, orient: int) -> list[Pt]:
        """The outline of one brush stroke along `p`. `ends`: width at each end as a share of
        the full width. `light`: how much heavier the right and lower sides of a closed shape are."""
        n = len(p)
        rng, off = self.rng, self.rng.uniform(0, 900)
        S = [0.0]
        for i in range(1, n):
            S.append(S[-1] + math.dist(p[i - 1], p[i]))
        L = S[-1] or 1
        ta = min(L * 0.42, 7 + w * 3.2)
        left, right = [], []
        rough = min(self.rough * (0.6 + w * 0.2), w * 0.16)
        for i in range(n):
            a, b = p[max(0, i - 1)], p[min(n - 1, i + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            m = math.hypot(dx, dy) or 1
            nx, ny = -dy / m, dx / m
            wi = w * (1 + press * self.noise.at(off + S[i] / 19) + press * 0.5 * self.noise.at(off + S[i] / 5.5, 7))
            if light:
                wi *= 1 + light * (nx * orient * 0.78 + ny * orient * 0.62)
            if ends[0] < 1 and S[i] < ta:
                wi *= ends[0] + (1 - ends[0]) * math.sin(S[i] / ta * math.pi / 2)
            if ends[1] < 1 and L - S[i] < ta:
                wi *= ends[1] + (1 - ends[1]) * math.sin((L - S[i]) / ta * math.pi / 2)
            h = max(wi, 0.25) / 2
            left.append((p[i][0] + nx * (h + rng.uniform(-rough, rough)), p[i][1] + ny * (h + rng.uniform(-rough, rough))))
            right.append((p[i][0] - nx * (h + rng.uniform(-rough, rough)), p[i][1] - ny * (h + rng.uniform(-rough, rough))))
        return left + self._cap(p[-1], p[-2], left[-1]) + right[::-1] + self._cap(p[0], p[1], right[0])

    @staticmethod
    def _cap(end: Pt, prev: Pt, frm: Pt) -> list[Pt]:
        """Half a circle round a stroke's end, starting from the side `frm`."""
        r = math.dist(end, frm)
        if r < 0.35:
            return [end]
        a0 = math.atan2(frm[1] - end[1], frm[0] - end[0])
        out = math.atan2(end[1] - prev[1], end[0] - prev[0])
        turn = 1 if math.sin(out - a0) > 0 else -1
        return [(end[0] + r * math.cos(a0 + turn * math.pi * t), end[1] + r * math.sin(a0 + turn * math.pi * t)) for t in (0.25, 0.5, 0.75)]

    def stroke(self, d: str, w: float = 2.2, color: str = INK, ends: tuple[float, float] = (0.7, 0.35), press: float = 0.2, light: float = 0.0) -> None:
        """A brush line. It tapers at its free ends: `ends` gives the width there, 1 = blunt."""
        w = w * self.k
        polys = []
        for runs, closed, smooth in self._runs(d):
            if closed and smooth and len(runs) == 1:
                # a ring: drawn round and a little past where it began
                r = runs[0]
                k = max(2, min(len(r) // 8, 4))
                r = r + [(x + 0.35, y + 0.25) for x, y in r[1 : k + 1]]
                o = 1 if _area(runs[0]) > 0 else -1
                polys.append(self._ribbon(r, w, (0.6, 0.45), press, light, -o))
                continue
            whole = [p for r in runs for p in r]
            o = -1 if _area(whole) > 0 else 1
            for i, r in enumerate(runs):
                e0 = ends[0] if (i == 0 and not closed) else 1
                e1 = ends[1] if (i == len(runs) - 1 and not closed) else 1
                polys.append(self._ribbon(r, w, (e0, e1), press, light if closed else 0, o))
        self._emit(polys, color)

    def fill(self, d: str, color: str = PAPER, rough: float = 0.0) -> None:
        polys = []
        for runs, _, smooth in self._runs(d):
            if not runs:
                continue
            p, c = self._join(runs, smooth)
            if rough:
                r = self.rng.uniform
                p = [(x + r(-rough, rough), y + r(-rough, rough)) for x, y in p]
            polys.append((p, c))
        self._emit(polys, color)

    def shape(self, d: str, fill: str = PAPER, w: float = 2.2, light: float = 0.26, flecks: float = 1.0) -> None:
        """A filled, outlined shape. Black fills get their flecks of paper."""
        if fill == INK:
            self.mass(d, flecks=flecks)
            return
        self.fill(d, fill)
        self.stroke(d, w, light=light)

    def mass(self, d: str, color: str = INK, flecks: float = 1.0) -> None:
        """Solid black, brushed on: a ragged edge, and a few flecks where the paper shows."""
        self.fill(d, color, rough=0.2)
        if flecks <= 0:
            return
        rng = self.rng
        for runs, _, _ in self._runs(d):
            p = [q for r in runs for q in r]
            area = abs(_area(p))
            if area < 60:
                continue
            xs, ys = [q[0] for q in p], [q[1] for q in p]
            lean = rng.uniform(1.1, 1.75)  # the way the brush went
            want = flecks * min(26, area / 150)
            marks, tries = [], 0
            while len(marks) < want and tries < want * 9:
                tries += 1
                x, y = rng.uniform(min(xs), max(xs)), rng.uniform(min(ys), max(ys))
                ln = rng.choice([0.5, 0.7, 0.9, 1.6, 2.8]) * rng.uniform(0.7, 1.3)
                a = lean + rng.uniform(-0.2, 0.2)
                dx, dy = math.cos(a) * ln, math.sin(a) * ln
                if all(_inside((x + dx * t + ox, y + dy * t + oy), p) for t in (0, 1) for ox, oy in ((1.6, 0), (-1.6, 0), (0, 1.6), (0, -1.6))):
                    h = rng.uniform(0.18, 0.34)
                    marks.append([(x, y - h), (x + dx, y + dy - h * 0.4), (x + dx, y + dy + h * 0.4), (x - 0.1, y + h)])
            self._emit(marks, PAPER if color == INK else INK)

    # ---- tone

    def hatch(self, d: str, depth: float = 8, gap: float = 3.3, vec: Pt = (1.0, -0.82), w: float = 1.9, color: str = INK, trim: float = 0.0) -> None:
        """The '////' shadow: fat wedges that stand on an edge and lean away along `vec` (in
        local space). Always the same lean, whichever edge they stand on, as in the originals."""
        rng = self.rng
        A, B, C, D, _, _ = self.m
        vx, vy = A * vec[0] + C * vec[1], B * vec[0] + D * vec[1]
        m = math.hypot(vx, vy)
        vx, vy = vx / m, vy / m
        k = self.k
        polys = []
        for runs, _, _ in self._runs(d):
            p = [q for i, r in enumerate(runs) for q in (r if i == 0 else r[1:])]
            L = sum(math.dist(p[i - 1], p[i]) for i in range(1, len(p)))
            t = trim + rng.uniform(0.2, 1) * gap
            while t < L - trim:
                x, y = _along(p, t)
                ln = depth * k * rng.choice([1, 0.9, 1.05, 0.75, 0.6]) * rng.uniform(0.85, 1.12)
                a = rng.uniform(-0.09, 0.09)
                ux, uy = vx * math.cos(a) - vy * math.sin(a), vx * math.sin(a) + vy * math.cos(a)
                nx, ny = -uy, ux
                h = w * k * rng.uniform(0.75, 1.15) / 2
                x, y = x - ux * 0.8, y - uy * 0.8
                bow = rng.uniform(-0.25, 0.35)
                q = lambda s, o: (x + ux * ln * s + nx * o, y + uy * ln * s + ny * o)  # noqa: E731
                polys.append([q(0, h * 0.85), q(0.35, h + bow), q(0.75, h * 0.8 + bow), q(1, h * 0.3), q(1, -h * 0.3), q(0.7, -h * 0.75 + bow), q(0.3, -h + bow), q(0, -h * 0.85)])
                t += gap * k * rng.choice([0.8, 1, 1, 1.15, 1.35])
        self._emit(polys, color)

    def shade(self, d: str, gap: float = 3.6, angle: float = -42, w: float = 1.3, color: str = INK) -> None:
        """Parallel brush lines filling a shape."""
        for runs, _, _ in self._runs(d):
            p = [q for r in runs for q in r]
            xs, ys = [q[0] for q in p], [q[1] for q in p]
            cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
            R = math.hypot(max(xs) - min(xs), max(ys) - min(ys)) / 2 + 2
            a = math.radians(angle)
            ux, uy, nx, ny = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
            polys, o = [], -R
            while o < R:
                line = [(cx + nx * o + ux * s, cy + ny * o + uy * s) for s in _frange(-R, R, 2.4)]
                run: list[Pt] = []
                for q in [*line, (1e9, 1e9)]:
                    if _inside(q, p):
                        run.append(q)
                    else:
                        if len(run) > 2:
                            polys.append(self._ribbon(run, w * self.k, (0.8, 0.45), 0.2, 0, 1))
                        run = []
                o += gap * self.k * self.rng.uniform(0.86, 1.14)
            self._emit(polys, color)

    def specks(self, x, y, w, h, n: int, avoid=()) -> None:
        """Ink flicked on the paper: short upright ticks and dots."""
        rng, marks, tries = self.rng, [], 0
        while len(marks) < n and tries < n * 12:
            tries += 1
            px, py = rng.uniform(x, x + w), rng.uniform(y, y + h)
            if any(ax <= px <= ax + aw and ay <= py <= ay + ah for ax, ay, aw, ah in avoid):
                continue
            a, b = rng.uniform(0.45, 0.85), rng.choice([0.5, 0.8, 1.5, 2])
            t = rng.uniform(-0.3, 0.3)
            marks.append([(px - a, py - b), (px + a * 0.8, py - b * 0.8), (px + a + t, py + b * 0.7), (px + t, py + b)])
        self._emit(marks, INK)

    def dot(self, x, y, r, color: str = INK) -> None:
        self.fill(ellipse_d(x, y, r), color, rough=0.1)

    # ---- clipping and output

    @contextmanager
    def clip(self, d: str):
        """Cut everything drawn inside to the shape."""
        self.n += 1
        cid = f"c{self.n}"
        body = "".join(self._enc(*self._join(runs, smooth)) for runs, _, smooth in self._runs(d))
        self.defs.append(f'<clipPath id="{cid}"><path d="{body}"/></clipPath>')
        self.out.append(f'<g clip-path="url(#{cid})">')
        yield self
        self.out.append("</g>")

    def svg(self) -> str:
        title = self.title.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
        defs = f"<defs>{''.join(self.defs)}</defs>\n" if self.defs else ""
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(self.w * 10)} {f(self.h * 10)}" '
            f'width="{f(self.w)}" height="{f(self.h)}" role="img" aria-label="{title}" fill="{INK}">\n'
            f"<title>{title}</title>\n{defs}" + "\n".join(self.out) + "\n</svg>\n"
        )


def _thin(p: list[Pt], far: float) -> list[Pt]:
    """Drop every other point where the line is nearly straight."""
    out, i = [p[0]], 1
    while i < len(p) - 1:
        if i < len(p) - 2 and _turn(p, i) < 3.5 and _turn(p, i + 1) < 3.5 and math.dist(out[-1], p[i + 1]) <= far * 1.05:
            i += 1
        out.append(p[i])
        i += 1
    out.append(p[-1])
    return out


def _turn(q: list[Pt], n: int) -> float:
    """How sharply a polyline turns at point n, in degrees."""
    a = math.atan2(q[n][1] - q[n - 1][1], q[n][0] - q[n - 1][0])
    b = math.atan2(q[n + 1][1] - q[n][1], q[n + 1][0] - q[n][0])
    return abs(math.degrees((b - a + math.pi) % (2 * math.pi) - math.pi))


def _turn_close(q: list[Pt]) -> float:
    a = math.atan2(q[-1][1] - q[-2][1], q[-1][0] - q[-2][0])
    b = math.atan2(q[1][1] - q[0][1], q[1][0] - q[0][0])
    return abs(math.degrees((b - a + math.pi) % (2 * math.pi) - math.pi))


def _along(p: list[Pt], t: float) -> Pt:
    for i in range(1, len(p)):
        s = math.dist(p[i - 1], p[i])
        if t <= s and s > 0:
            u = t / s
            return (p[i - 1][0] + (p[i][0] - p[i - 1][0]) * u, p[i - 1][1] + (p[i][1] - p[i - 1][1]) * u)
        t -= s
    return p[-1]


def _frange(a, b, step):
    while a <= b:
        yield a
        a += step
