"""
The people, built the way the "Votes in a Name" crowd is built (see AGENTS.md, 4.1 and 4.3),
but with every line drawn here from scratch. What was learnt from looking at the originals:

- The head is a tall box with a rounded top, turned to the right. The far side of the face
  (our right) is one long, heavy, nearly straight line that rounds into the chin and is
  lifted there; the chin line does not meet the jaw.
- The near side runs from under the ear straight down into the collar: jaw and neck are one
  line. There is no neck cylinder. The shoulders begin at the height of the chin.
- Each eye is a lid: a thin arc that ends in a drop of ink at its right end, so everyone
  looks to our right. The far eye's lid runs on into the nose, in the same stroke.
- Usually no mouth. A moustache or beard says enough.
- The ear is big, sits on top of the hair, and has one drop of ink in it.
- Hair is a solid black mass with a hard hairline, coming down in a wedge before the ear.
- The body is three-quarter: the near arm (our left) hangs in front, the far arm is hidden.
  Torsos and trousers are long boxes; the hand is a zigzag of four fingers.
- Drawn small (a portrait in a circle, a crowd), the face changes: two upright dashes for
  eyes and a J for the nose, in a thick line. Use mini=True for heads under ~30px on screen.

Local space: the head is centred on (0, 0), about 49 tall (y -25 to 24) and 36 wide, facing
right. A standing figure's soles are at y = 232. Mirror with sk.at(..., flip=True).
"""

from __future__ import annotations

from brush import INK, PAPER, SPOT, Sketch, ellipse_d, rect_d

# ------------------------------------------------------------------ heads

# three builds: (skin, the far edge and chin as one stroke, the jaw as a short lifted stroke)
FACE = {
    "long": (
        "M-12 0 C-14 -13 -10 -25 2 -25 C11 -25 15 -18 15.2 -9 L15.8 8 C16 18 11 24.5 4 24.5 C-3 24.5 -8.5 18 -11.4 8 Z",
        "M7 -24.4 C12.5 -22 15 -16 15.2 -9 L15.8 8 C15.9 16.5 12 23.6 5.5 24.4 C1.5 24.8 -2.4 23.4 -5.4 20.8",
        "M-11.6 7.6 C-10.4 12.6 -8.8 16.4 -6.2 19.8",
    ),
    "square": (
        "M-12 0 C-14 -13 -10 -24.5 2 -24.5 C11 -24.5 14.8 -19 15 -9 L15.4 13 C15.6 20 13 23.4 7 23.6 C-1 24 -8 20.5 -11.4 8 Z",
        "M7 -24 C12.5 -21.6 14.8 -16 15 -9 L15.4 13 C15.5 19.6 13 23 8 23.4 C3.4 23.8 -0.6 23.2 -4.6 21.8",
        "M-11.6 7.6 C-10.6 13 -9.6 16.6 -7.8 20",
    ),
    "soft": (
        "M-12 0 C-14 -13 -10 -24.5 2 -24.5 C11.5 -24.5 15 -18 15 -8 L14.6 7 C14.4 16 10 21.6 4.4 21.8 C-2.6 22 -8.6 16 -11.4 8 Z",
        "M7 -24 C12.5 -21.6 15 -15 15 -8 L14.6 7 C14.3 15 10.4 21.2 5 21.8 C1.6 22.2 -1.8 21 -4.2 19",
        "M-11.6 7.6 C-10.4 11.6 -8.6 14.8 -6 17.4",
    ),
}

EAR = "M-11.2 1.6 C-13 -4.6 -19.8 -5.4 -21 1.4 C-22 7.6 -18.6 12.6 -14.6 11.6 C-12.8 11 -11.8 9.6 -11.5 7.8"

# hair in front of the head (drawn after the face, before the ear)
HAIR_FRONT = {
    # cropped, with a square hairline and a sideburn
    "crop": "M-10.4 4 L-7 -2.6 L-5.8 -14.4 C0 -12.4 8.6 -12.4 14.2 -14.6 L15.4 -9 L16.6 -13 C18 -19 15.6 -24.6 10 -27 C3 -30 -7 -29.6 -12.6 -25 C-18.4 -20.4 -19.4 -11 -17.6 -4 C-16.6 -1.4 -13.6 0.8 -10.4 4 Z",
    # side parting, the long side swept over the brow
    "side": "M-10.6 4.6 C-8 2 -6.8 -2 -6.4 -7 L-4.4 -17.6 C-0.6 -12.6 6 -11.4 13.4 -11.6 L15.4 -4 L16.8 -2 C18.6 -9 18.6 -15.8 15 -20.6 C10.6 -27.4 4 -31.4 -2.4 -29.6 C-5.8 -28.6 -8 -26.6 -9.4 -24.6 C-12.6 -27.2 -16.4 -24.6 -18 -19 C-19.8 -12.4 -19 -5 -17.4 -1.4 C-15.8 0.6 -12.8 2.2 -10.6 4.6 Z",
    # what is left of it: a band round the back, a thin line over the top
    "balding": "M-10.6 4.8 L-7.4 -4 L-7.6 -15.6 C-4.6 -21.4 2 -24.6 7.6 -24.4 C3 -28.2 -7 -27.6 -12.4 -22.4 C-17 -18 -18.2 -10 -17.2 -3 C-15 -1.6 -12.4 1.4 -10.6 4.8 Z",
    # centre parting: two straight falls from the crown
    "part": "M-10 5 C-10.6 2 -9.4 0.2 -7.6 -2.6 L4.6 -19.4 C7.6 -15 11.4 -10.8 15.2 -8.4 L15.8 -2.4 L17 -4.6 C19 -11.4 17.4 -20.4 12.4 -25 C6.6 -30 -6.6 -30.2 -13 -24.6 C-19.4 -19 -20.4 -9.4 -18.6 0 C-16 -1 -12 1 -10 5 Z",
    # parted off-centre, a softer fall
    "fall": "M-10 5 L-5.2 -5 L1.4 -20 C5 -14.6 10.4 -9 15 -5.4 L15.4 3 L17.4 -1 C19.8 -9.6 18 -19.6 12.4 -25 C6 -30.4 -5.4 -30.2 -12.4 -24.4 C-18.6 -19 -20.6 -9.4 -18.8 0.6 C-16 -0.6 -12 1.4 -10 5 Z",
}

# hair behind the head and neck (drawn before the body)
HAIR_BACK = {
    "bun": "M-18.4 -6 C-19.8 4 -18.4 12 -13.6 15.6 C-10 17.6 -6 17 -4 14 L-6 -2 Z",
    "bob": "M-17.8 -8 C-22.6 3 -23.4 14 -20 19.6 C-16.4 24.6 -8 23.4 -3 20.4 L-4 0 Z M14 -14 C20 -8 20.6 4 17.6 11 C16.8 12.6 15.4 12.4 14.4 11 Z",
    "long": "M-17 -14 C-23.6 -6 -19.6 2 -22.4 9 C-25 16 -21.4 21 -23.4 28 C-23.6 34 -16 36.4 -11 34 C-7 32 -5 28 -5 23 L14 22 C15 29 19.4 33.4 24 31 C27.4 28.6 22.6 23 23.6 16 C24.6 9 20.6 4 21.8 -3 C22.8 -9 19 -14 15 -17 Z",
    "braid": "M-18.4 -6 C-20.4 4 -20.4 12 -17.4 18 L-6 20 L-6 -2 Z",
}


def _lid(sk: Sketch, w: float) -> None:
    """Near eye, then the far eye and the nose in one go."""
    sk.stroke("M-6.6 -0.4 C-4.6 -4.6 0 -5.2 2 -1.8", w * 0.74, ends=(0.4, 0.95), press=0.1)
    sk.fill("M0.3 -2.8 C2.4 -3.8 4.4 -1.2 4 1.4 C3.7 3.4 1.2 3.6 0.4 1.8 C0 0.6 -0.2 -1.6 0.3 -2.8 Z", INK)


NOSE = {
    "hook": "M12.6 -1.8 C11.4 -4.8 7.4 -4.6 6.5 -1 C6 3 8.4 7.4 8.4 11.4 C8.2 14.8 4.2 15.4 2.9 11.8",
    "long": "M12.6 -1.8 C11.4 -4.8 7.6 -4.6 6.8 -1 C6.4 3.4 8 8 7.9 12 C7.6 14.2 5.4 14.2 2.8 13.6",
    "round": "M12.6 -1.8 C11.4 -4.8 7 -4.4 6.3 -0.8 C6 2.8 9.6 6 9 9.8 C8.4 13 5 13.4 2.4 12",
}

SPECS = {
    "bar": "M-13.4 -1.6 L-7 -2.4",
    "rims": "M-7.4 -2.8 C-3.4 -4 1 -4 4 -3 M4 -2.6 L8 -3 M8 -3.4 C10.6 -4.2 14 -4.2 16.8 -3.2",
    "lens": "M-7 -2.6 C-7.6 3.4 -4.6 6.4 -1.4 6.4 C2.2 6.2 4 2.4 4 -2.6 M8 -3 C7.4 3 9.6 6.2 12.2 6 C15 5.8 16.6 2 16.6 -3",
}


def head(
    sk: Sketch,
    hair: str = "crop",
    face: str = "long",
    nose: str = "hook",
    mini: bool = False,
    specs: bool = False,
    moustache: str | None = None,
    beard: bool = False,
    mouth: str | None = None,
    brow: str | None = None,
    w: float = 2.1,
) -> None:
    """One head. hair: crop, side, curly, balding, bald, bun, braid, bob, long, grey, turban,
    scarf. nose: hook, long, round. moustache: thick, thin. mouth: shout, smile, flat.
    brow: cross, up. The body and any back hair come first: see `person`."""
    skin, edge, jaw = FACE[face]
    if mini:
        w *= 1.12
    if hair == "scarf":
        _scarf(sk, skin, w)
    else:
        sk.fill(skin, PAPER)
    if beard:
        sk.mass(
            "M-12 2 L-8.2 3 C-7 8.6 -4.4 12.4 -1.6 15.4 C0.4 12.6 3.4 11 6 11.6 C8.6 10.8 11.4 12.2 13.4 14 L15.4 8 "
            "L16.4 10 C16.4 19.6 12 27.4 4 27.4 C-5 27.4 -11 19.4 -12.6 9 Z",
            flecks=1.6,
        )
        if not mini:
            sk.fill("M1.6 17.4 C3.4 15.4 5.4 14.8 7 15.2 C9 14.8 10.8 16 11.6 17.6 C9.6 20.4 4 20.6 1.6 17.4 Z", PAPER)
    # the far side of the face: the heaviest line in the head
    if hair != "scarf":
        sk.stroke(edge, w * 1.12, ends=(0.6, 0.2))
        if not beard:
            sk.stroke(jaw, w * 0.95, ends=(1, 0.4))

    # hair
    if hair in HAIR_FRONT:
        sk.mass(HAIR_FRONT[hair], flecks=1.5)
        if hair == "balding":
            sk.stroke("M4 -25.4 C10 -25 14 -19 15 -10", w * 1.25, ends=(1, 1))
    elif hair in ("bun", "braid", "bob"):
        sk.mass(HAIR_FRONT["part" if hair != "bob" else "fall"], flecks=1.5)
    elif hair == "long":
        sk.mass(HAIR_FRONT["fall"], flecks=1.5)
    elif hair == "curly":
        _curls(sk)
    elif hair == "bald":
        sk.stroke("M-12 0 C-14 -13 -9.6 -25.2 2 -25 C6 -25 9 -23.8 11 -21.6", w, ends=(0.7, 0.8))
    elif hair == "grey":
        sk.shape(HAIR_FRONT["fall"], PAPER, w * 0.95)
        sk.stroke("M-15 -10 C-13 -18 -8 -23 -1 -25 M-11 -5 C-9.4 -13 -5 -19 1 -23.6 M8 -24 C12 -20 14.6 -15 15.6 -10", w * 0.62, ends=(0.6, 0.3))
    elif hair == "turban":
        _turban(sk, w)

    # the ear, on top of the hair
    if hair != "scarf":
        sk.fill(EAR + "Z", PAPER)
        sk.stroke(EAR, w * 0.95, ends=(0.6, 0.7))
        if not mini:
            sk.stroke("M-18 1.8 C-17.2 3.4 -16.2 4.4 -15.6 6.4", w * 1.05, ends=(0.3, 0.9), press=0.05)

    # the features
    if mini:
        sk.stroke("M-1.6 -2 L-1.2 2.2", w * 1.5, ends=(1, 0.8), press=0.05)
        sk.stroke("M12 -2.4 L12.2 1.4", w * 1.35, ends=(1, 0.8), press=0.05)
        sk.stroke("M5.8 -2 C6 2.6 7.6 6.6 7.4 10 C7 12 4.6 12.2 2.8 11.4", w * 1.05, ends=(0.8, 0.9), press=0.05)
    else:
        _lid(sk, w)
        sk.stroke(NOSE[nose], w * 0.86, ends=(0.8, 0.4), press=0.12)
        sk.fill("M11.2 -3.2 C13 -4 14.8 -1.6 14.4 1 C14.1 2.8 12 2.9 11.4 1.4 C11 0.2 10.8 -2 11.2 -3.2 Z", INK)
    if specs:
        sk.stroke(SPECS["bar"], w * 1.1, ends=(1, 1))
        sk.stroke(SPECS["rims"], w * 1.15, ends=(1, 1), press=0.1)
        sk.stroke(SPECS["lens"], w * 0.8, ends=(1, 0.6), press=0.12)
    if brow == "cross":
        sk.stroke("M-6.8 -10.6 C-3.6 -10.4 0 -9.2 3 -6.8 M7 -7 C9 -9.2 11.4 -10.4 14 -10.8", w * 1.25, ends=(0.6, 0.8))
    elif brow == "up":
        sk.stroke("M-6 -8.8 C-3.6 -11.4 0 -11.4 2 -9.4 M7.8 -9.6 C9.4 -11.4 12 -11.4 13.4 -9.6", w * 0.95, ends=(0.6, 0.6))
    if moustache == "thick":
        sk.mass("M-1.8 17.4 C-1.2 14 2 12.2 4 12.6 C5 13.4 6.6 13.4 8 12.6 C11 12.2 13.4 14.4 14.2 17.2 C10 16.8 2.6 16.8 -1.8 17.4 Z", flecks=0)
    elif moustache == "thin":
        sk.stroke("M-2.6 16 C0 17.6 3.4 15.4 5.6 14.8 C8.6 15.6 11 17.4 14 15.8", w * 1.5, ends=(0.5, 0.5))
    if mini and mouth in ("shout", "flat"):
        sk.stroke("M3.4 17.6 C6 15.6 9 15.6 11.4 17.4" if mouth == "shout" else "M4 17 L10.4 16.8", w * 1.15, ends=(0.8, 0.7))
    elif mouth == "shout":
        sk.mass("M1.4 16.4 C4.6 14.8 9.4 14.6 12.6 15.6 C12.6 19.6 10.4 22.6 7.2 22.6 C4 22.4 2 20 1.4 16.4 Z", flecks=0)
        sk.fill("M4.2 21 C6 19.4 8.8 19.4 10.4 20.8 C9 22 5.8 22.2 4.2 21 Z", PAPER)
    elif mouth == "smile":
        sk.stroke("M1.6 17.4 C4.6 19.4 8.6 19.2 11 16.8", w * 0.85, ends=(0.5, 0.4))
    elif mouth == "flat":
        sk.stroke("M2.4 18 C5 17.6 8 17.4 10.8 17.8", w * 0.85, ends=(0.6, 0.4))


def _curls(sk: Sketch) -> None:
    lobes = [
        (-15.4, -1.6, 3.6), (-17.6, -7, 4.2), (-17, -13.4, 4.6), (-13.6, -19.2, 4.8), (-8.2, -23.6, 4.8), (-1.8, -25.8, 4.8),
        (4.8, -25.4, 4.6), (10.4, -22.8, 4.4), (14.2, -18.2, 4), (15.6, -13, 3.2), (11.4, -12.6, 3), (6.2, -13.4, 3.2),
        (0.8, -14, 3.2), (-4.2, -12.2, 3.2), (-7.4, -7.6, 3.2), (-9.6, -2.2, 3),
    ]
    sk.mass("M-14 -1 C-19 -14 -10 -26 2 -25.6 C11 -25.4 16 -19 15.4 -13 C9 -15.6 0 -16 -5 -11 L-10 -1 Z", flecks=2.4)
    for x, y, r in lobes:
        sk.fill(ellipse_d(x, y, r * 0.98, r), INK, rough=0.25)


def _turban(sk: Sketch, w: float) -> None:
    sk.mass("M1.6 -12 L9.4 -20 L14.4 -11.6 Z", flecks=0)
    d = "M-10.6 1.6 C-15 0 -19.4 -4 -20.4 -10 C-21 -20 -10 -29.6 3 -30.4 C13.6 -30.8 20.6 -21 20.4 -10 C20.2 -5.6 18.4 -1.8 15.4 0 C15.6 -7 13.6 -14.6 9.6 -20.4 C4 -13 -3 -5.6 -10.6 1.6 Z"
    sk.shape(d, PAPER, w)
    sk.stroke("M-19.4 -7 C-9 -12 0 -19 6.4 -27 M-16.4 -2.4 C-7 -7.6 3.4 -16 8.4 -22.4 M-18.6 -14.6 C-13 -18 -8 -22 -5.4 -26.4 M12 -24.6 C15.4 -19.6 17.4 -13 17.8 -6.4 M10.4 -19.6 C13 -15 15 -9.6 15.8 -4", w * 0.7, ends=(0.5, 0.4))


def _scarf(sk: Sketch, skin: str, w: float) -> None:
    """A headscarf: a solid black wrap, the face an opening in it."""
    sk.mass("M-6 22 C-15 17 -19 6 -18.8 -5 C-18.6 -19 -10 -29.6 2.4 -29.4 C13 -29.4 18.4 -20 18 -8 L18 8 C18 17 14.6 25 9 29 C2 31 -4 27 -6 22 Z", flecks=1.6)
    sk.fill("M-9.4 -4 C-9 -14 -4.6 -20.6 2.8 -20.8 C10.4 -20.8 14.8 -15 15 -7 L15.2 7 C15 16 10.6 22.4 5 22.4 C-3 22 -9.8 9 -9.4 -4 Z", PAPER)


# ------------------------------------------------------------------ hands and arms


def hand_down(sk: Sketch, w: float = 1.9) -> None:
    """The hanging hand: four fingers in one zigzag. Origin at the middle of the wrist."""
    d = "M-4.6 -1 C-5.4 3 -8.6 8.4 -10.2 13.4 C-10.6 15.4 -8.2 15.6 -7.2 13.6 L-4.6 8.8 C-6 12.6 -7 15.2 -7 17 C-6.6 18.8 -4.6 18.4 -4 16.6 L-1.2 9.6 C-1.8 13 -2.6 15.8 -2.4 17.6 C-1.8 19.2 0.2 18.8 0.6 17 L2.2 9.8 C2 13 1.8 15 2.2 16.4 C2.8 17.8 4.4 17.2 4.8 15.4 C5.6 10.4 5.2 4 4.6 -1"
    sk.fill(d + "Z", PAPER)
    sk.stroke(d, w, ends=(0.8, 0.8), press=0.12)


def fist(sk: Sketch, w: float = 2.0) -> None:
    """A closed hand gripping something upright that passes behind the fingers. Origin at the
    middle of the fingers; the wrist leaves below (towards +y). Four stacked fingers, thumb over."""
    sk.fill("M-7.4 -8.6 C-3 -10.4 5 -10.4 7.4 -8 L8 7 C7 11 4 13.6 3.4 17 L-6.4 17 C-6.2 13 -8.6 10 -8.6 6 Z", PAPER)
    sk.stroke("M-6.4 17 C-6.2 13 -8.6 10 -8.6 5 L-7.6 -7.4", w, ends=(0.7, 0.8))
    for i in range(4):
        y = -9.4 + i * 4.5
        k = [0, 0.8, 0.6, -0.6][i]
        sk.shape(rect_d(-7.6, y, 15.4 + k, 4.7, 2.3), PAPER, w * 0.86, light=0.1)
    sk.stroke("M7.2 8.4 C5.8 11.6 4 13.6 3.4 17", w, ends=(0.8, 0.7))


def person(
    sk: Sketch,
    hair: str = "crop",
    top: str = "shirt",
    legs: str = "black",
    arm: str | None = "down",
    full: bool = False,
    w: float = 2.1,
    hem: float = 86,
    spot: bool = False,
    **face,
) -> None:
    """A person, head centred on (0, 0). full=False stops at the hem: put a desk, a frame or a
    clip over the cut. top: shirt, pocket, black, jumper, tee, stripe, kurta, saree, dupatta.
    legs: black, white. arm: "down", "hold", "phone" (see `_arm_bent`), or None when the scene
    draws its own (the shoulder is at about (-25, 34)). spot=True puts terracotta in the cloth."""
    # hair that falls behind the shoulders
    back = HAIR_BACK.get(hair)
    if hair == "bun":
        sk.mass(ellipse_d(-23, 8.6, 7.8, 8.6), flecks=1.4)
    if back:
        sk.mass(back, flecks=1.4)

    long_ = top in ("kurta", "dupatta")
    b = 150 if long_ and full else hem
    sleeve_long = top in ("jumper", "kurta", "dupatta", "long")

    if full and top != "saree":
        _legs(sk, legs, b, w)

    dark = top in ("black", "jumper")
    # torso, cut a little loose
    if top == "saree":
        bot = 226 if full else b
        torso = f"M-10 21 C-20 24 -27 29 -29 37 L-15 60 L{-17 if full else -16} {bot} L{33 if full else 34} {bot} L34 96 C33 84 37 76 34.6 66 C35 52 36 40 31 32 C27 26 21 24 15 22 Z"
    elif long_:
        torso = f"M-10 21 C-20 24 -27 29 -29 37 L-15 60 L-20 {b} L41 {b} C39 116 37 92 34.6 74 C35.4 58 36 42 31 32 C27 26 21 24 15 22 Z"
    else:
        torso = f"M-10 21 C-20 24 -27 29 -29 37 L-15 60 L-15 {b} L34 {b} C34.6 70 36 46 31.6 33 C28 26 21 24 15 22 Z"
    sk.fill(torso, INK if dark else PAPER)
    if top == "stripe":
        with sk.clip(torso):
            for i in range(14):
                y = 26 + i * 6.4
                sk.stroke(f"M-34 {y + 2} C-10 {y - 0.6} 14 {y + 0.6} 38 {y - 1.4}", w * 1.25, ends=(1, 1))
    if top == "saree":
        _saree(sk, w, full, b, spot)
    # far side: shoulder to hem in one heavy pull
    if not dark:
        far = {
            "saree": f"M14.6 22 C21 23.6 27.6 26.4 31 32 C36 40 35.4 54 34.6 66 C37 76 33 84 34 96 L{33 if full else 34} {226 if full else b}",
        }.get(top, f"M14.6 22 C21 23.6 27.6 26.4 31 32 C36 42 35.4 58 34.6 74 C37 92 39 116 41 {b}" if long_ else f"M14.6 22 C21 23.6 28.2 26.4 31.6 33 C36 46 34.6 70 34 {b}")
        sk.stroke(far, w * 1.15, ends=(0.6, 1))
        if full or b < hem + 1:
            x0, x1 = (-20, 41) if long_ else (-15, 34)
            sk.stroke(f"M{x0} {226 if top == 'saree' else b} L{x1 if top != 'saree' else 33} {226 if top == 'saree' else b}", w, ends=(1, 1))
        # near side, seen past the arm
        near = {"saree": -17}.get(top, -20 if long_ else -15)
        yb = 226 if (top == "saree" and full) else b
        if yb > 62:
            sk.stroke(f"M-15 60 L{near} {yb}", w * 0.95, ends=(0.8, 1))
        if top in ("shirt", "pocket"):
            sk.stroke("M4.4 39 C5.4 54 5.2 70 4.8 85", w * 0.72, ends=(1, 0.7))
        if top == "pocket":
            sk.stroke("M13.4 47 L26 46.4 L26.2 60 L13.6 60.6 Z", w * 0.72, light=0.1)
        # a crease of cloth
        if top in ("shirt", "pocket", "kurta"):
            sk.stroke(f"M33 58 C29 60 27 62 25.6 65", w * 0.75, ends=(0.8, 0.3))
    if top == "dupatta":
        _dupatta(sk, w, spot)

    # the near arm, in front
    if arm == "down":
        _arm_down(sk, top, dark, sleeve_long, w)
    elif arm in ("hold", "phone"):
        _arm_bent(sk, arm, top, dark, w)
    elif arm is None:
        # just the shoulder, so the scene's own arm can join it
        if not dark:
            sk.stroke("M-9.6 21.4 C-18 24 -25 27.6 -28 34", w, ends=(0.6, 0.8))

    _neck(sk, top, dark, w)
    if hair == "braid":
        _braid(sk, w)
    head(sk, hair, w=w, **face)


def _neck(sk: Sketch, top: str, dark: bool, w: float) -> None:
    """The V of skin under the chin, and the collar that frames it."""
    if top in ("shirt", "pocket", "jumper", "kurta", "stripe"):
        sk.fill("M-11.4 9 C-10.4 14 -9 19 -6.4 22.4 L4 38.4 L10.6 22 Z", PAPER)
        sk.stroke("M-11.4 8 C-10.4 14 -8.8 18.6 -6.2 22.4 L4 38.2", w * 0.95, ends=(1, 0.8))
        sk.stroke("M9.6 23.4 L4.4 38", w * 0.95, ends=(0.8, 0.9))
        if top == "stripe":
            return
        if top == "kurta":
            sk.stroke("M4.2 38 L4.6 56", w * 0.85, ends=(1, 0.4))
            return
        near = "M-10.4 21 C-10.6 28 -9 35.6 -6.4 40.4 L-1 36.6 L4 39 Z"
        far = "M10.4 23.6 L4.4 38 L7.6 32.8 L13.4 37 C13 32 12.4 27 11 23.4 Z"
        for d in (near, far):
            sk.shape(d, PAPER, w * 0.85, light=0.1)
        sk.fill("M-9.4 18 C-8 21 -6 23 -4.4 25.4 L3 37 L9.6 24 L6 20 Z", PAPER)
        sk.stroke("M-9.6 17 C-8.6 19.6 -7.6 20.8 -6.2 22.6 L4 38.2", w * 0.95, ends=(0.8, 0.9))
        sk.stroke("M9.4 24 L4.4 38", w * 0.95, ends=(0.5, 0.9))
        return
    # round necks
    neck = "M-11 9 C-10.6 16 -10.6 20 -9.6 23.6 C-7 32 9 34 13 23.4 L13 12 Z"
    sk.fill(neck, PAPER)
    if not dark:
        sk.stroke("M-10.4 13 C-10.4 17 -10.2 20 -9.6 23.6 C-7 32 9 34 12.8 23.4", w * 0.95, ends=(0.4, 0.8))
        if top in ("tee", "saree"):
            sk.stroke("M-13 24.4 C-10 36 11 38 16 24", w * 0.7, ends=(0.6, 0.6))


def _arm_down(sk: Sketch, top: str, dark: bool, long_: bool, w: float) -> None:
    if long_:
        hx = -30.4
        with sk.at(hx, 104):
            hand_down(sk, w * 0.9)
        d = "M-9.6 21.4 C-19 24.4 -26.4 28 -29.4 36 C-34 50 -37 78 -37.6 101 L-22 103 C-20 84 -17 62 -14.6 48 Z"
        if dark:
            sk.mass(d)
            sk.stroke("M-15 50 C-17 64 -19.4 82 -20.8 100", w * 0.8, PAPER, ends=(0.3, 0.7))
            sk.shape("M-38 100 L-21.6 102 L-22 107.6 L-37.6 105.6 Z", PAPER, w * 0.85)
        else:
            sk.fill(d, PAPER)
            sk.stroke("M-9.6 21.4 C-19 24.4 -26.4 28 -29.4 36 C-34 50 -37 78 -37.6 101 L-21.8 103.2 C-20 84 -17 62 -14.6 48", w, ends=(0.6, 0.25))
        return
    # a bare forearm, then a short sleeve over it
    arm = "M-31.6 60 L-29.4 84 C-29 92 -30 98 -29.6 103 L-20.4 103 C-19.8 96 -18 80 -17.4 60 Z"
    with sk.at(-25, 104):
        hand_down(sk, w * 0.9)
    sk.fill(arm, PAPER)
    sk.stroke("M-31.8 60 L-29.6 84 C-29 92 -29.8 98 -29.6 104", w * 0.95, ends=(1, 0.7))
    sk.stroke("M-17.2 60 C-17.6 78 -19 92 -20.4 104", w * 0.95, ends=(1, 0.7))
    sl = "M-9.6 21.4 C-19 24.4 -26 28 -28.8 35 C-32 45 -34.4 54 -35.4 62.6 L-15.8 63.6 L-14.8 46 Z"
    if dark:
        sk.mass(sl)
        sk.stroke("M-14.8 47 L-15.6 62", w * 0.7, PAPER, ends=(0.3, 0.8))
        return
    sk.fill(sl, PAPER)
    if top == "stripe":
        with sk.clip(sl):
            for i in range(8):
                y = 24 + i * 6.4
                sk.stroke(f"M-40 {y + 5} C-30 {y + 1} -20 {y} -8 {y - 1}", w * 1.2, ends=(1, 1))
    sk.stroke("M-9.6 21.4 C-19 24.4 -26 28 -28.8 35 C-32 45 -34.4 54 -35.4 62.6 L-15.8 63.6 L-14.6 45", w, ends=(0.6, 0.25))
    if top == "saree":
        sk.stroke("M-34.4 57.6 L-15.6 58.6", w * 0.7, ends=(1, 1))


def _arm_bent(sk: Sketch, pose: str, top: str, dark: bool, w: float) -> None:
    """hold: the forearm goes up beside the head, the fist at about (-56, 30), so the scene can
    draw a sign or a stick through it (draw that before the person). phone: the forearm comes
    across the chest with a phone in the hand, at about (10, 62)."""
    cloth = INK if dark else PAPER
    if pose == "hold":
        with sk.at(-56, 30, rot=-9, s=0.86, lw=0.95):
            fist(sk, w)
        skin = "M-41.6 57 C-44.6 52 -48 46 -50.4 40 L-60.6 42 C-58.6 54 -54.6 68 -50 76 C-46 82.6 -38 82.6 -33.4 76 L-27.6 67 Z"
        lines = "M-41.6 57 C-44.6 52 -48 46 -50.6 40 M-60.8 42 C-58.6 54 -54.6 68 -50 76 C-46 82.6 -38 82.6 -33.4 76 L-28 67"
        sleeve = "M-9.6 21.4 C-19 24.4 -27 27 -31 33 C-37 41 -42 48.6 -45.4 55.6 L-27.6 68 C-22.6 60.6 -17.4 54 -14.6 47"
    else:
        with sk.at(12, 58, rot=9):
            sk.shape(rect_d(-9, -17, 18, 31, 3.4), INK, w, flecks=0)
            sk.fill(rect_d(-6.6, -13.6, 13.2, 23, 1), PAPER)
        skin = "M-33.6 62 L-34 80 C-33.4 91 -25 95.6 -16.6 91.6 L1.6 81.6 L-4 70.8 L-16.6 77 L-16.4 63 Z"
        lines = "M-33.6 62 L-34 80 C-33.4 91 -25 95.6 -16.6 91.6 L0 82.4 M-16.4 63 L-16.6 77 L-4.6 71"
        sleeve = "M-9.6 21.4 C-19 24.4 -26 28 -28.8 35 C-32 45 -35.4 54 -36.4 63.6 L-14.6 64.6 L-14.6 45"
    sk.fill(skin, PAPER)
    sk.stroke(lines, w * 0.95, ends=(0.9, 0.9))
    if pose == "phone":
        with sk.at(10, 69, rot=62, s=0.74, lw=0.95):
            fist(sk, w)
    if dark:
        sk.mass(sleeve + "Z")
        sk.stroke("M-14.6 47 C-17.4 54 -22.6 60.6 -27 67" if pose == "hold" else "M-14.6 46 L-14.6 63", w * 0.7, PAPER, ends=(0.3, 0.8))
        return
    sk.fill(sleeve + "Z", cloth)
    if top == "stripe":
        with sk.clip(sleeve + "Z"):
            for i in range(9):
                y = 22 + i * 6.4
                tilt = 12 if pose == "hold" else 4
                sk.stroke(f"M-50 {y + tilt - 6} C-34 {y + 1} -22 {y + 2} -6 {y + 6 if pose == 'hold' else y}", w * 1.2, ends=(1, 1))
    sk.stroke(sleeve, w, ends=(0.6, 0.25))


def _legs(sk: Sketch, legs: str, b: float, w: float) -> None:
    d = f"M-15 {b - 2} L-17 222 L4 222 L8 {b + 32} L13 {b + 32} L14 222 L34 222 L34 {b - 2} Z"
    if b > 120:
        d = f"M-13 {b - 2} L-14 220 L5 220 L6 {b + 6} L16 {b + 6} L16 220 L33 220 L34 {b - 2} Z"
    for x in (-9, 20):  # ankles, then the wedge of a shoe
        sk.mass(f"M{x} 216 L{x + 8} 216 L{x + 8.4} 225 C{x + 14} 227 {x + 19} 229.4 {x + 21.6} 232 L{x - 0.6} 232 Z", flecks=0)
    if legs == "black":
        sk.mass(d, flecks=1.4)
    else:
        sk.shape(d, PAPER, w)


def _saree(sk: Sketch, w: float, full: bool, b: float, spot: bool) -> None:
    """The pallu: a striped border from the far shoulder, under the near arm."""
    band = "M15 22 C13.6 36 4 50 -14.6 58 L-15 72 C8 69 26 52 27 25 Z"
    sk.fill(band, SPOT if spot else PAPER)
    n = 13
    for i in range(1, n):
        t = i / n
        # rungs between the two edges of the band
        ax, ay = _cub((15, 22), (13.6, 36), (4, 50), (-14.6, 58), t)
        bx, by = _cub((27, 25), (26, 52), (8, 69), (-15, 72), t)
        sk.stroke(f"M{ax:.1f} {ay:.1f} L{bx:.1f} {by:.1f}", w * 0.95, ends=(1, 0.8))
    sk.stroke("M15 22 C13.6 36 4 50 -14.6 58", w, ends=(0.8, 0.8))
    sk.stroke("M27 25 C26 52 8 69 -15 72", w, ends=(0.8, 0.8))
    sk.stroke("M13.6 21.4 C18 22 24 23.8 28.6 28.4", w * 1.1, ends=(0.8, 1))
    if full:
        sk.stroke("M33 104 C32 150 14 196 -8 225", w, ends=(0.5, 0.6))


def _dupatta(sk: Sketch, w: float, spot: bool) -> None:
    d = "M-12 22 C-13 38 -6 66 9 70 C24 70 30 44 24 24 L14 22 C17 36 14 48 8 49 C0 48 -6 36 -7 22 Z"
    sk.shape(d, SPOT if spot else PAPER, w * 0.95)
    sk.stroke("M-9.6 28 C-8 44 -1 58 8.6 60 C18 59 23 44 21 28 M-4 48 C0 54 4 56.4 9 56 M13 63 C17.6 60 20.6 55 22 49", w * 0.7, ends=(0.5, 0.35))


def _braid(sk: Sketch, w: float) -> None:
    """A plait over the near shoulder."""
    pts = [(-15.6, 21, 5.4), (-17, 29, 5.6), (-17.8, 37, 5.4), (-18, 45, 5.1), (-17.8, 52.6, 4.7), (-17.2, 59.6, 4.2)]
    for x, y, r in pts:
        sk.fill(ellipse_d(x, y, r, r * 0.98), INK, rough=0.2)
    for i, (x, y, r) in enumerate(pts[1:]):
        s = 1 if i % 2 else -1
        sk.stroke(f"M{x - r * 0.9 * s} {y - r * 1.05} C{x - r * 0.2 * s} {y - r * 0.6} {x + r * 0.4 * s} {y - r * 0.1} {x + r * 0.8 * s} {y + r * 0.2}", w * 0.5, PAPER, ends=(0.4, 0.4))
    sk.stroke("M-20.4 63.4 L-13.8 64", w * 1.3, SPOT, ends=(1, 1))
    sk.mass("M-19.4 65 C-20.6 70 -19.6 74 -17 77 C-14.6 74 -14 70 -14.6 65 Z", flecks=0)


def _cub(a, b, c, d, t):
    u = 1 - t
    return tuple(u**3 * a[j] + 3 * u * u * t * b[j] + 3 * u * t * t * c[j] + t**3 * d[j] for j in (0, 1))


# ------------------------------------------------------------------ portraits in circles


def portrait(sk: Sketch, x: float, y: float, r: float, hair: str = "crop", top: str = "white", flip: bool = False, w: float = 2.3, **face) -> None:
    """A small head in a ring, like the poster portraits: the simplified face, a thick line.
    top: white, black, saree, collar, spot."""
    ring = ellipse_d(x, y, r)
    sk.fill(ring, PAPER)
    with sk.clip(ring):
        s = r / 37
        with sk.at(x + (r * 0.04 if not flip else -r * 0.04), y - r * 0.16, s=s, flip=flip, lw=1):
            if hair == "bun":
                sk.mass(ellipse_d(-23, 8.6, 7.8, 8.6), flecks=0)
            if hair in HAIR_BACK:
                sk.mass(HAIR_BACK[hair], flecks=0)
            body = "M-9 20 C-22 24 -29 32 -31 60 L36 60 C36 34 30 25 14 22 Z"
            sk.shape(body, {"black": INK, "spot": SPOT}.get(top, PAPER), w)
            sk.fill("M-10 10 L-9 24 C-4 30 9 30 12 24 L12 10 Z", PAPER)
            if top != "black":
                sk.stroke("M-9.4 22 C-4 30.4 9 30.4 12.6 22.6", w * 0.9, ends=(0.8, 0.8))
            if top == "saree":
                for i in range(4):
                    sk.stroke(f"M{-12 + i * 9} 60 L{8 + i * 8} {28 + i * 3}", w * 1.1, ends=(1, 1))
            elif top == "collar":
                sk.stroke("M-9 23 L-2 37 L2.4 29.6 L8 36.6 L12.6 23", w * 0.9, ends=(1, 1))
            head(sk, hair, mini=True, w=w * 0.96, **face)
    sk.stroke(ring, w * 1.1)
