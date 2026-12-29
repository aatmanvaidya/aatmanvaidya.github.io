# AGENTS.md

Instructions for anyone, human or AI agent, who changes this website. Most changes are one of
three jobs, each with its own section:

1. [Add a paper](#1-add-a-paper) to the research page, with its drawing.
2. [Add a press item](#2-add-a-press-item), with its icon.
3. [Add a news item](#3-add-a-news-item) on the home page.

Before you draw anything, read [How the drawings are made](#4-how-the-drawings-are-made).

(`CLAUDE.md` only imports this file, so Claude Code reads it too. Both are excluded from the
Jekyll build in `_config.yml`, so neither is published.)
[The site itself](#5-the-site-itself) covers setup, structure and styling.

---

## 0. Ground rules

- **Run the site and look at your change in a browser** before calling it done
  (see [Running locally](#51-running-locally)). Check desktop and phone width (375px).
- **Do not commit or push unless the owner asks.** A push to `main` deploys the live site
  (see [Deploying](#53-deploying)).
- **Read the source before you draw.** Every drawing has to carry the paper's or article's
  main finding, not just its topic. Open the PDF or the article and read it. A drawing made
  from the title alone is the wrong drawing.
- **Do not invent facts.** If a bib abstract disagrees with the paper, tell the owner; don't
  quietly "fix" either.
- Keep `Gemfile.lock` as you find it. The Docker entry point deletes and regenerates it, so it
  often shows up as modified; that is not your change.
- `_themes.scss` has Windows (CRLF) line endings. Keep them, or the diff shows every line
  as changed.

---

## 1. Add a paper

A paper is a BibTeX entry in [`_bibliography/papers.bib`](_bibliography/papers.bib). It is
rendered on `/research/` ([`_pages/publications.md`](_pages/publications.md)) by
[`_layouts/bib.html`](_layouts/bib.html) via jekyll-scholar.

### 1.1 Steps, in order

1. **Get the paper.** Find the PDF (arXiv, ACL Anthology, a co-author's site, the owner).
   Read the abstract, introduction, results and conclusion. Note:
   - the one finding a reader should leave with;
   - the paper's own concrete objects (an ad, a phone, a review, a network, a dataset, a
     language, a platform);
   - any numbers that give it scale.
2. **Host the PDF on this site** (preferred over linking to someone else's copy, which can
   move or vanish):
   ```bash
   curl -sSfL -o assets/papers/<short_name>.pdf "<url of the pdf>"
   file assets/papers/<short_name>.pdf   # must say "PDF document"
   ```
   Name it `snake_case`, short, no year: `betting_apps.pdf`, `gambling_ads_eu_uk.pdf`.
3. **Draw the illustration** ([section 4](#4-how-the-drawings-are-made)): add a scene
   function to [`_sketches/paper_sketches.py`](_sketches/paper_sketches.py), register it in
   `SCENES`, and run it. It writes `assets/img/publication_preview/<name>.svg`.
4. **Add the bib entry** (template below).
5. **Add co-authors' homepages** to [`_data/coauthors.yml`](_data/coauthors.yml) if they are
   not there already. That is what makes their names links.
6. **Check `/research/`** in the browser: the drawing, title, badge, buttons, abstract toggle.
7. **Update the home page if the paper belongs to a research theme.** The theme lists in
   [`_pages/about.md`](_pages/about.md) are hand-written HTML (`<ul class="paper-list">`).
   They are not generated from the bib, so add an `<li>` there yourself. Link the PDF as
   `https://aatmanvaidya.github.io/assets/papers/<short_name>.pdf`, the way the others are linked.

### 1.2 The bib entry

```bibtex
@inproceedings{vaidya2027shortkey,
  preview={short-kebab-name.svg},
  abbr={VENUE 2027},
  title={Exact Title of the Paper},
  author={Vaidya, Aatman and Garimella, Kiran},
  abstract={Paste the abstract exactly.},
  booktitle={Full Venue Name (ABBR)},
  publisher={acl},
  year={2027},
  html={https://link-to-the-paper-page},
  pdf={../papers/short_name.pdf},
  award={Best Paper Award},
  metatype={published}
}
```

The fields:

| Field | Required | What it does |
|---|---|---|
| `preview` | yes | File name of the drawing in `assets/img/publication_preview/`. Kebab-case, `.svg`. |
| `metatype` | yes | Which section it appears in: `ongoing` or `published`. Anything else and it does not appear at all. The sections and their order come from `type: [ongoing, published]` in `_pages/publications.md`. |
| `title`, `author` | yes | Authors as `Last, First and Last, First`. Owner's name is bolded automatically (`scholar.last_name` / `first_name` in `_config.yml`). |
| `abbr` | for published | The terracotta venue badge above the title, e.g. `ICWSM 2026`, `ACL 2026`, `ArXiv`. Omit for in-preparation work. |
| `booktitle` / `journal` | yes | The italic venue line. For work in progress use `journal={In Preparation}` (or `In Submission`). |
| `year` | for published | Printed after the venue. |
| `pdf` | if there is one | `../papers/<name>.pdf`. The layout prepends `/assets/pdf/`, so the `../` lands in `assets/papers/`. That is intended: keep the `../`. A full URL (`https://…`) is used as is. |
| `html` | optional | The **WEB** button (publisher or anthology page). |
| `abstract` | optional | Shows the **ABSTRACT** toggle. |
| `award` | optional | Pink award pill with a trophy. |
| `data_story` | optional | The **DATA STORY** button: full URL of the paper's page on the [research portfolio](https://aatmanvaidya.github.io/research-portfolio/). Leave it out if there is none. |
| `dataset`, `website`, `code`, `slides`, `poster`, `arxiv`, `supp`, `blog` | optional | More buttons. A relative value is looked up in `assets/pdf/` the same way as `pdf`; a URL is used as is. |
| `publisher` | optional | A `@string` key at the top of the file (`aaai`, `acm`, `arxiv`, `acl`, `icwsm`). |

Rules:

- Entry type: `@inproceedings` for conferences and workshops, `@article` for journals and
  in-preparation work, `@misc` for arXiv-only.
- The key is `<firstauthorlastname><year><word>`, lowercase, unique.
- Entries display in file order within each section. Put a new entry where it belongs,
  usually first in its section.
- To hide an entry without deleting it, change `@inproceedings{` to `@COMMENT{`.
- When an ongoing paper is published: change `metatype` to `published`, add `abbr`,
  `booktitle`, `year`, `html`, and update the PDF. The drawing stays.

---

## 2. Add a press item

Press items live in [`_data/press.yml`](_data/press.yml), newest first, and are rendered by
[`_pages/press.md`](_pages/press.md) at `/press/`.

### 2.1 Steps

1. **Read the article.** Open the link and read it. Note what it is about and how the owner's
   work (Tattle, Uli, Feluda, the Deepfakes Analysis Unit, a paper) comes into it. Some sites
   block automated fetches (the NYT shows a CAPTCHA, and WEF and Pulitzer return 403 to plain
   fetchers but open in a real browser). Never bypass a CAPTCHA. If you cannot read an
   article, draw from its headline and say so.
2. **Draw the icon** ([section 4.6](#46-press-icons)): add a function to
   [`_sketches/press_icons.py`](_sketches/press_icons.py), register it in `ICONS`, and run it.
   It writes `assets/img/press/<name>.svg`.
3. **Add the entry** at the top of `_data/press.yml`:
   ```yaml
   - outlet: Outlet Name
     title: "Exact Headline, In Quotes"
     url: https://…
     icon: outlet-short-topic.svg
     date: Mon YYYY
     related: Optional, shown under the headline (e.g. a paper title)
   ```
   - `date` is shown as written, e.g. `Jun 2026`.
   - `icon` is a file name in `assets/img/press/`. Name it `<outlet>-<topic>`, kebab-case:
     `cdt-tamil-moderation.svg`.
   - Quote the title if it contains `:` or `'`.
4. **Check `/press/`** at desktop and phone width.

---

## 3. Add a news item

Add a Markdown file to [`_news/`](_news/), named one higher than the last (`an_10.md` after
`an_9.md`):

```markdown
---
layout: post
date: 2027-01-15
inline: true
---

One sentence, with [links](https://…) as Markdown.
```

It shows in the news list on the home page, newest first.

---

## 4. How the drawings are made

Every paper on `/research/` has a drawing, and every press item has an icon. They are
**SVG, generated by Python** (standard library only, no dependencies) from:

| File | What it is |
|---|---|
| [`_sketches/brush.py`](_sketches/brush.py) | The pen. Turns path data into brush lines, black masses, hatching. Colours are here. |
| [`_sketches/people.py`](_sketches/people.py) | The figures: heads, hair, clothes, arms, portraits in a ring. |
| [`_sketches/props.py`](_sketches/props.py) | The things: panel, cards, bubbles, writing, robots, phones, books, arrows, … |
| [`_sketches/paper_sketches.py`](_sketches/paper_sketches.py) | One function per paper → `assets/img/publication_preview/*.svg` |
| [`_sketches/press_icons.py`](_sketches/press_icons.py) | One function per press item → `assets/img/press/*.svg` |
| [`_sketches/page_sketches.py`](_sketches/page_sketches.py) | The drawing beside a page's description (`/research/`), with no panel, and the small icon beside its title → `assets/img/pages/*.svg` |
| [`_sketches/cat.py`](_sketches/cat.py) | A sleeping cat, not on the site for now ([4.7](#47-the-sleeping-cat-not-on-the-site)) |

`_sketches/` starts with `_`, so Jekyll never publishes it. Only the SVGs it writes are served.

```bash
python3 _sketches/paper_sketches.py                          # all paper drawings
python3 _sketches/paper_sketches.py indic-llms uli-dataset   # only these
python3 _sketches/press_icons.py                             # all press icons
```

Never edit the generated SVGs by hand: change the Python and run it again.

### 4.1 The reference: look at it before you draw

The drawings follow **Reechik Banerjee's illustrations for Diagram Chasing's
[Votes in a Name](https://diagramchasing.fun/2024/votes-in-a-name)**. Open these and look at
them closely, zoomed in 3–7×, every time you draw a new figure:

| Link | What to look at it for |
|---|---|
| [The story](https://diagramchasing.fun/2024/votes-in-a-name) | How the drawings sit on a page, and how big they are |
| [Repository](https://github.com/diagram-chasing/votes-in-a-name) | Everything, including the story's CSS |
| [`assets/`](https://github.com/diagram-chasing/votes-in-a-name/tree/master/assets) | All the drawings, with the licence in its README |
| [`assets/crowd/`](https://github.com/diagram-chasing/votes-in-a-name/tree/master/assets/crowd) | Whole standing figures: bodies, clothes, hands, shoes |
| [`assets/face-builder/`](https://github.com/diagram-chasing/votes-in-a-name/tree/master/assets/face-builder) | Head shapes, faces, front and back hair, glasses, beard, as separate layers |
| [`assets/election-assets/`](https://github.com/diagram-chasing/votes-in-a-name/tree/master/assets/election-assets) | Posters, playing cards, the voting machine, the hand: hatching, frames, small faces |
| [`assets/school/`](https://github.com/diagram-chasing/votes-in-a-name/tree/master/assets/school) | Children, a classroom, a fan |
| [`assets/output/`](https://github.com/diagram-chasing/votes-in-a-name/tree/master/assets/output) | One contact sheet per folder: the quickest overview |

To study them properly, clone the repository **outside this one** and crop into the images:

```bash
git clone --depth 1 https://github.com/diagram-chasing/votes-in-a-name.git <a scratch folder>
```

The owner's [research portfolio](https://aatmanvaidya.github.io/research-portfolio/)
([code](https://github.com/aatmanvaidya/research-portfolio), `src/routes/HomeArt.svelte`) is an
earlier attempt at the same manner.

#### What a close look shows

The line:

- **It is a brush, not a pen of one width.** It swells and thins, tapers where it is lifted,
  and has a slightly ragged edge. An SVG `stroke` cannot do that, so `brush.py` never writes
  one: each line is a filled outline whose width changes. Do not add raw `<path stroke=…>`.
- Shapes are heavier on their right and lower sides.
- **Black is solid and used in large areas** (hair, trousers, a shirt, a phone), with a few
  flecks of paper showing through. Every drawing needs at least one big black shape.
- **There is no grey.** Shading is "////" hatching: short, fat wedges, always leaning the same
  way, standing on the **inner left and bottom edges** of a card or poster. It is not a drop
  shadow outside the shape.
- Empty walls get a few specks: small upright ticks.

The people:

- The **head is a tall box with a rounded top, turned to the right**. The far side of the face
  is one long, heavy, nearly straight line that rounds into the chin and lifts off there. It
  does not meet the jaw.
- The near side runs from under the ear **straight down into the collar**. There is no neck
  cylinder, and the shoulders start at the height of the chin.
- An **eye is a thin lid ending in a drop of ink**, so everyone looks to our right. The far
  eye's lid runs on into the **nose, in the same stroke**.
- **Usually no mouth.** A moustache or a beard says enough.
- The **ear is big**, sits on top of the hair, and has one drop of ink in it.
- **Hair is one black mass with a hard hairline**, coming down in a wedge in front of the ear.
- Bodies are three-quarter: the near arm (our left) hangs in front and the far arm is hidden.
  Torso and legs are long boxes, the hand is a zigzag of four fingers, shoes are wedges. A
  standing figure is a little over 5 heads tall.
- The clothes are ordinary Indian ones: saree, dupatta, kurta, shirt and trousers, turban,
  headscarf. Mix them, and mix hair and faces, so no two people in a drawing are the same.
- **Small faces are simplified**: two upright dashes for eyes, a J for the nose, a thicker line.
  A full face shrunk down turns to mud. Use `mini=True` for any head under about 30px on screen.

What this site adds:

- **One spot colour, terracotta** (`SPOT #ba5b38`), on the one thing that matters: the toxic
  link, the slot machine's 7, the ad's promise. Not for decoration, and no other colours.
- `INK #111000` on `PAPER #ffffff`.
- **A ruled poster panel** round each paper drawing (`panel`). Press icons have none.

### 4.2 Choosing what to draw (the important part)

The drawing is shown at about **177px wide on a desktop and 240px on a phone**, beside or above
the title. At that size only **two or three big motifs** survive. So:

1. Write the paper's main finding as one sentence. Example: *"Advertisers target everyone;
   Meta's delivery decides who sees what: betting slips go to men, slots to women."*
2. Turn that sentence into objects and a relation between them: **input → mechanism →
   output**, **promise vs. reality**, **many vs. few**, **before → after**. In the example: two
   ad cards → one funnel with a cog → a crowd of men and a couple of women.
3. Use the paper's own objects (its phones, ads, reviews, scripts, networks), drawn simply.
4. **People only when they carry meaning.** A face is good when the finding is about who
   (who sees the ads, who annotates, users who amplify toxicity). Otherwise draw the objects.
   The owner asked for this explicitly.
5. Put the terracotta on the one element that is the point.
6. **No text and no numbers in the drawing**, except writing-like marks (`writing`), comic-strip
   swearing (`swear`) or a `7` on a slot reel. Check that the marks do not spell a real word:
   change the `seed` if they do.

The existing drawings, as models (each function's docstring states its idea):

| Paper | Scene | Function |
|---|---|---|
| Gambling ads, EU/UK | two ad cards → black funnel with a cog → footballs to a crowd of men, 7s to two women | `ads_eu_uk` |
| Information seeking | chatbot, search and video windows, dashed hand-offs between them; a woman holds up the note she carries across | `info_seeking` |
| Betting apps, India | a hand holding a phone (plane, rising curve, coins) → a stack of one-star reviews, a padlocked button | `betting_india` |
| Polarization | two clashing speech bubbles in different scripts; a robot on a pile of books holds a magnifier to the spark between them | `polarization` |
| Toxicity modelling | angry portraits passing jagged terracotta arrows → peace-bots in heavy rings → calm dotted links to smiling portraits | `toxicity_model` |
| Indic LLMs | a bookcase: English shelf packed, a few terracotta Indian-script books and a cobweb below; a robot reading one | `indic_llms` |
| Uli dataset | a post with the slur blacked out; three annotators hold up ✓ ✓ ✗ | `uli` |
| Toxicity on Twitter | three people pass on an angry message: small→huge, big→small, same→same | `toxicity_twitter` |

### 4.3 Writing a paper scene

Add a function to `_sketches/paper_sketches.py` with this shape:

```python
def my_paper() -> Sketch:
    """One paragraph: the paper's finding, and how the drawing shows it."""
    sk = Sketch(99, "Alt text: one plain sentence describing what is drawn.")
    with panel(sk, 18, avoid=[(30, 30, 160, 120), (210, 110, 150, 180)]):  # keep specks off the motifs
        # back to front: later calls paint over earlier ones
        with sk.at(40, 40, rot=-4):                 # move, turn, scale, mirror
            card(sk, 130, 90)
            rules(sk, 14, 20, [70, 50], gap=9)
            sk.mass(rect_d(14, 44, 100, 32, 3))
        with sk.at(280, 180, s=1.3, lw=1.1):
            person(sk, "bun", "saree", nose="long")
    return sk
```

Then register it in `SCENES` (name → function). The name becomes the file name and the
`preview` value. Run `python3 _sketches/paper_sketches.py my-paper`.

The canvas:

- **400 × 300**, origin top-left. `panel` cuts everything to the frame, so people and shelves
  can run off the bottom edge on purpose.
- The seed (first argument of `Sketch`) fixes everything random: the wander of the hand, flecks,
  specks, writing. Use a new one per drawing. Change it if something lands badly.
- Small rotations (±2–6°) on cards and windows make a scene feel hand-placed.
- Main outlines are 2.2–2.9 units, details 1.6 and up.

The pen (`brush.py`); `d` is ordinary path data, or `rect_d`, `ellipse_d`, `poly_d`:

| Call | Use |
|---|---|
| `sk.stroke(d, w, color, ends=(a, b))` | a brush line; `ends` is the width left at each end (1 = blunt, 0.3 = a long taper) |
| `sk.shape(d, fill, w)` | a filled, outlined shape |
| `sk.mass(d, color)` | solid black with a ragged edge and flecks of paper (`flecks=0` for none) |
| `sk.fill(d, color)` | colour with no outline |
| `sk.hatch(d, depth, gap)` | "////" wedges standing on the line `d` |
| `sk.shade(d, gap, angle)` | parallel lines filling the shape `d` |
| `sk.dot(x, y, r)` | a dot |
| `with sk.at(x, y, rot=, s=, flip=, lw=):` | a moved, turned, scaled, mirrored space. Lines get thinner more slowly than shapes do; `lw` overrides how much |
| `with sk.clip(d):` | cut what is drawn inside to a shape |

The people (`people.py`). The head is centred on (0, 0) and about 49 tall, looking right; soles
are at y = 232. Use `sk.at(…, flip=True)` to make someone look left:

| Call | Use |
|---|---|
| `person(sk, hair, top, …)` | head and body, cut at the hem (`hem=`) unless `full=True` |
| `portrait(sk, x, y, r, hair, top, flip=…)` | a small face in a ring, for networks and avatars |
| `head(sk, hair, …)` | only the head |

- `hair`: `crop`, `side`, `curly`, `balding`, `bald`, `bun`, `braid`, `bob`, `long`, `grey`,
  `turban`, `scarf`
- `top`: `shirt`, `pocket`, `black`, `jumper`, `tee`, `stripe`, `kurta`, `saree`, `dupatta`
  (`portrait` takes `white`, `black`, `saree`, `collar`, `spot`)
- `arm`: `"down"`, `"hold"` (a raised fist at about (-56, 30); draw the sign **before** the
  person so the fingers close over it, as `uli` does), `"phone"`, or `None`
- `legs`: `black`, `white`. `spot=True` puts terracotta in the cloth
- face: `face` = `long`, `square`, `soft`; `nose` = `hook`, `long`, `round`; `moustache` =
  `thick`, `thin`; `mouth` = `shout`, `smile`, `flat`; `brow` = `cross`, `up`; `specs=True`;
  `beard=True`; `mini=True` for small heads

The things (`props.py`); each docstring says where its origin is:

| Part | Use |
|---|---|
| `panel(sk, specks, avoid)` | the ruled poster frame, as a `with` block round the whole scene |
| `card(sk, w, h)` | a sheet: ads, windows, reviews, posts |
| `rules(sk, x, y, widths, gap)` | lines of text too small to read |
| `bubble(sk, w, h, tail=(t, lean, drop))` | a speech bubble |
| `writing(sk, script, x, y, width, size)` | writing-like marks: `deva`, `bangla`, `tamil`, `latin`, `arabic` |
| `burst(sk, r)`, `swear(sk, width, marks)` | a spiked, toxic message, and the swearing in it |
| `arrow(sk, d, dash=…)`, `bolt_arrow(sk, x1, y1, x2, y2)` | a brushed arrow; a jagged, toxic one |
| `robot_head(sk, mood=…)`, `claw`, `tube` | the model or bot (`calm`, `look`, `down`), its hand, its limbs |
| `phone`, `book`, `flat_book`, `magnifier`, `padlock`, `bulb`, `pencil`, `cog` | objects |
| `star`, `football`, `seven`, `tick`, `cross` | small marks |

Add new shared parts to `props.py` or `people.py`, with a docstring, when they could be reused.

### 4.4 Reviewing a drawing (required)

Expect to go round this several times. The first version is never the good one.

1. **Look at it large.** On macOS, Quick Look turns an SVG into a PNG you can open:
   ```bash
   qlmanage -t -s 1200 -o <a scratch folder> assets/img/publication_preview/<name>.svg
   ```
   Or open `http://0.0.0.0:8080/assets/img/publication_preview/<name>.svg` in the browser and
   run `document.documentElement.setAttribute('width','1200')` in the page.
2. **Put it beside the reference** (4.1) at the same size, and compare line weight, amount of
   black, and faces.
3. **Look at it on `/research/` at its real size**, on a desktop and at 375px wide. Most
   problems only show there. Images load lazily: if one is blank, scroll or wait.
4. Check, and fix by changing the Python:
   - Can you tell what it is about in two seconds? If not, cut motifs and enlarge what is left.
   - Is the terracotta on the one element that is the point?
   - Is there enough black? Squint: the drawing should still have a shape.
   - Do small faces have `mini=True`?
   - Are there lines thinner than ~1.2 units? They vanish at display size.
   - Does a line end in mid-air, a hand float off its arm, or a finger miss what it holds?
   - Does anything collide, or get cut by the frame where it shouldn't?
   - Does any writing spell a word?
   - Is a speck sitting on a motif? Add that area to `panel(…, avoid=[…])`.
   - Does it sit well next to the other drawings on `/research/`: same weight, same density?
5. Jekyll copies new files on its next rebuild (a few seconds). If the browser still shows the
   old image, wait and add `?v=<anything>` to the URL.

### 4.5 Licence and credit

The reference images are © Reechik Banerjee, under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
([their README](https://github.com/diagram-chasing/votes-in-a-name/blob/master/assets/README.md)).
Ours are original vector work *after* that style: none of the image files is embedded or traced.
The credit line under the research list (`drawings-credit` in `_pages/publications.md`)
names the style source. Keep it. **If you ever embed or trace one of those assets**, you must
credit Reechik Banerjee / Diagram Chasing, and that drawing must be shared under CC BY-SA 4.0.
Prefer drawing your own, and do not copy their image files into this repository.

### 4.6 Press icons

Press icons are the same style, shrunk to an emoji-sized mark, shown at **52px**
(`3.25rem`) beside each press item.

Rules that differ from paper drawings:

- Canvas is **100 × 100**. There's no panel, and the background is transparent.
- **One motif.** At 52px, anything with more than one object is mud.
- **Heavier lines**: `LW = 4.0` for outlines, `LW2 = 3.0` for details (about 2px on screen).
  Nothing under ~2.2.
- Terracotta on one part. Large black shapes (a phone, a ballot box) carry well at this size.
- Faces always use `mini=True`.
- Hatching only on the inner left and bottom edges, and only if there is room.
- Keep the whole motif, line width included, inside the 100 × 100 square.

Template, in `_sketches/press_icons.py`:

```python
def outlet_topic() -> Sketch:
    """What the article is about, and why this motif."""
    sk = icon(31, "Alt text: one plain sentence describing what is drawn.")
    sk.shape(rect_d(18, 14, 64, 70, 5), PAPER, LW)
    sk.hatch("M19 78 L19 24", depth=8, gap=4.6, w=2.4)
    sk.mass(rect_d(32, 30, 36, 30, 3), SPOT)      # one motif, terracotta on the key part
    return sk
```

Register it in `ICONS` and run `python3 _sketches/press_icons.py <name>`. `icon()` is a
100 × 100 `Sketch` with a steadier hand, so small shapes keep their form. Everything in
`brush.py`, `people.py` and `props.py` works here too. To put a face in a frame, clip `head(…)`
to the frame (see `pulitzer` and `wef`).

The existing icons, as models:

| Item | Icon | Function |
|---|---|---|
| Pulitzer: AI undressing economy | a woman's photo with a chain hooked through its corner | `pulitzer` |
| Digital Futures Lab: open source AI | an open padlock with `</>` | `dfl` |
| CDT: Tamil moderation | a Tamil speech bubble, half of it blotted out | `cdt` |
| FOSS United: Feluda maintainer | a magnifying glass over a commit graph (Feluda is Ray's detective) | `forklore` |
| WEF: deepfakes in elections | a phone with a face made of two people, a terracotta seam between them | `wef` |
| NYT: army vs. flood of deepfakes | a black wave carrying video frames | `nyt` |
| Nieman Lab: journalists vs. deepfakes | a notebook with a waveform, the doubtful stretch ringed | `nieman` |
| DPGA: election information integrity | a ballot box with a shield, a ticked ballot going in | `dpga` |

Review the same way: open the icon large (in the browser; Quick Look draws icons small), then look
at `/press/` at real size, and at 375px wide.

### 4.7 The sleeping cat (not on the site)

`_sketches/cat.py` draws a small ginger street cat, asleep and swishing its tail, for the space
beside the email on the home page. The owner took it off for now, so don't put it back unless they
ask; the file says how. It is also the model for any **animated** drawing: the moving part is drawn
again in each of 20 poses, CSS inside the SVG shows them in turn, and it holds still under
`prefers-reduced-motion`.

---

## 5. The site itself

An academic homepage built with **Jekyll** on a customised
[al-folio](https://github.com/alshedivat/al-folio) theme. Live at
<https://aatmanvaidya.github.io>.

### 5.1 Running locally

With Docker (how the owner runs it):

```bash
docker compose up --build
```

The site is served at <http://0.0.0.0:8080/>. [`bin/entry_point.sh`](bin/entry_point.sh) runs
`jekyll serve --watch --livereload --force_polling`, so edits to pages, data, Sass, the bib
and assets rebuild by themselves in a few seconds. Changes to `_config.yml` restart Jekyll.

Without Docker (Ruby 3.2, as in CI):

```bash
bundle install
bundle exec jekyll serve --port 8080 --host 0.0.0.0 --livereload
```

### 5.2 Where things are

| Path | What |
|---|---|
| `_config.yml` | Site settings: name, social links, `max_width: 900px`, jekyll-scholar config (`scholar:`), and `portfolio_url` (the **work samples ↗** navbar tab after **cv**, which opens the [research portfolio](https://aatmanvaidya.github.io/research-portfolio/) in a new tab; delete the line to hide the tab). |
| `_includes/header.html` | The navbar. Pages with `nav: true` become tabs in `nav_order`; **cv** (`enable_cv`) and **work samples** (`portfolio_url`) are added after them. The tab is not called "portfolio" on purpose: this whole site is the portfolio. |
| `_pages/about.md` | Home page (`/`): bio, research themes with hand-written paper lists, news. Layout `_layouts/about.html`. |
| `_pages/publications.md` | `/research/`: loops over `ongoing` then `published` and renders the bib. Its front matter holds the description, and the phrases in it to highlight (`highlights`) or link to a key paper (`links`), plus the drawings (`title_drawing`, `illustration`); `_layouts/page.html` puts them together. |
| `_pages/press.md` | `/press/`: loops over `_data/press.yml`. |
| `_bibliography/papers.bib` | All papers. |
| `_layouts/bib.html` | How one paper renders: drawing column (`col-sm-3`), venue badge, title, authors, award, venue, buttons, abstract. |
| `_data/coauthors.yml` | Co-author homepage links, keyed by last name. |
| `_data/press.yml` | Press items. |
| `_news/` | News items. |
| `_includes/head.html` | `<head>`: loads the Asap font from Google Fonts. |
| `_sass/_variables.scss` | Colours (the terracotta palette) and breakpoints. |
| `_sass/_themes.scss` | CSS custom properties (`--global-theme-color`, `--global-link-color`, `--global-highlight-color`, `--global-highlight-text`). CRLF line endings. |
| `_sass/_base.scss` | Typography, links, highlights, research page (`.publications`), press page (`.press`). |
| `assets/papers/` | Paper PDFs (served at `/assets/papers/…`). |
| `assets/img/publication_preview/` | Paper drawings (generated). |
| `assets/img/press/` | Press icons (generated). |
| `assets/cv.pdf` | The CV linked from the navbar. |
| `_sketches/` | Drawing code (not published). |

### 5.3 Deploying

[`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) builds the site with
`bundle exec jekyll build` on every push to `main` and publishes `_site/` to GitHub Pages.
So pushing to `main` changes the live site. Only do it when the owner asks.

### 5.4 Design system

The look follows Diagram Chasing's
[Votes in a Name](https://diagramchasing.fun/2024/votes-in-a-name) (its
[CSS](https://github.com/diagram-chasing/votes-in-a-name/blob/master/src/lib/styles/app.css)).

- **Typeface: Asap** (Google Fonts, variable 100–900), the story's face. Body 400 at
  `1.0625rem`, line-height 1.6. Headings 800, in the accent colour inside articles.
- **Colours**, in `_sass/_variables.scss` (the story's oklch values converted to hex):

  | Variable | Hex | Use |
  |---|---|---|
  | `$terracotta` | `#ba5b38` | accent: headings, badges, nav active, drawings' spot colour |
  | `$terracotta-dark` | `#772a0d` | link text |
  | `$terracotta-tint` | `#fce6dc` | background of highlighted words |
  | `$terracotta-ink` | `#5f2c1a` | text on highlighted words |
  | `$story-ink` | `#111000` | body text, drawings' ink |
  | `$story-ink-soft` | `#535146` | secondary text |

- **Highlighted words**: in Markdown, wrap a phrase in backticks (`` `computational social
  science` ``). It renders as a pale terracotta pill with dark brown text. `<mark>` and
  `.hl` render the same way.
- **Links** in running text on the home page are deep brown, weight 500, with a soft underline.
- `/research/` and `/press/` run a size smaller than the rest (`font-size: 0.9rem` on
  `.publications` / `.press`, smaller page titles) so more fits on a screen.
- Dark mode is turned off in `_config.yml`.

### 5.5 Checklist before you hand back

- [ ] The source (paper or article) was read; the drawing shows its finding.
- [ ] Generated with the Python script, not edited by hand.
- [ ] Looked at large **and** at real size on the page, desktop and 375px.
- [ ] PDF is in `assets/papers/` and the button opens it.
- [ ] Bib entry has `preview` and `metatype`; co-authors in `coauthors.yml`.
- [ ] Home-page theme list updated if relevant.
- [ ] No unrelated files changed (beyond `Gemfile.lock`); `_themes.scss` still CRLF.
- [ ] Nothing committed or pushed unless asked.
