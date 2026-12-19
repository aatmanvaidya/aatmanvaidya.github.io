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
| [`_sketches/ink.py`](_sketches/ink.py) | The drawing kit: colours, the ink filter, and parts (heads, busts, cards, bubbles, hatching, arrows, robots, books, …). |
| [`_sketches/paper_sketches.py`](_sketches/paper_sketches.py) | One function per paper → `assets/img/publication_preview/*.svg` |
| [`_sketches/press_icons.py`](_sketches/press_icons.py) | One function per press item → `assets/img/press/*.svg` |

`_sketches/` starts with `_`, so Jekyll never publishes it. Only the SVGs it writes are served.

```bash
python3 _sketches/paper_sketches.py                    # all paper drawings
python3 _sketches/paper_sketches.py indic-llms uli-dataset   # only these
python3 _sketches/press_icons.py                       # all press icons
```

Never edit the generated SVGs by hand: change the Python and run it again.

### 4.1 The style, and where it comes from

The drawings follow Reechik Banerjee's illustrations for Diagram Chasing's
**[Votes in a Name](https://diagramchasing.fun/2024/votes-in-a-name)**
([code](https://github.com/diagram-chasing/votes-in-a-name),
[assets](https://github.com/diagram-chasing/votes-in-a-name/tree/master/assets): see
`election-assets/`, `crowd/`, `face-builder/`). Look at those before you draw. The owner's
[research portfolio](https://aatmanvaidya.github.io/research-portfolio/)
([code](https://github.com/aatmanvaidya/research-portfolio), `src/routes/HomeArt.svelte`) is
an earlier attempt at the same manner.

What makes the style, which every drawing must keep:

- **One heavy black brush line** (`INK #111000`), round caps and joins. Main outlines are
  2.2–2.6 units wide on the 400×300 canvas; details 1.2–1.8.
- **Solid black masses**: hair, trousers, phone bodies, a black shirt. At least one large
  black shape per drawing gives it weight.
- **One spot colour, the story's terracotta** (`SPOT #ba5b38`), used for the one thing that
  matters: the toxic link, the slot machine's 7, the ad's promise. Not for decoration. Do not
  add other colours.
- **White paper** (`PAPER #ffffff`) inside shapes. There's no grey fill: shade with hatching.
- **"////" hatching** along shadow edges (`hatch_strip`) and as fill (`hatch_fill`), plus a
  hatched drop shadow under floating cards (`card`). A few stipple dots on empty walls.
- **Faces in the story's manner** (`head`, `bust`): three-quarter view facing right, ear on the
  far side, brows that hook into a dot for each eye, one long nose line, a small mouth.
- **A slight wobble**: the `#ink` SVG filter (`feTurbulence` + `feDisplacementMap`) roughens
  every line so it reads as drawn, not vector-perfect. It is added by `Sketch.svg()`.
- **A framed poster panel**: each paper drawing sits in a ruled frame with hatched left and
  bottom inner edges (`frame` + `frame_edges`), like the story's election posters.

### 4.2 Choosing what to draw (the important part)

The drawing is shown at about **240px wide**, beside the title. At that size only **two or
three big motifs** survive. So:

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
6. **No text and no numbers in the drawing**, except script-like marks (`script_marks`) or a
   `7` on a slot reel. Real words are unreadable at 240px.

The existing drawings, as models (each function's docstring states its idea):

| Paper | Scene | Function |
|---|---|---|
| Gambling ads, EU/UK | two ad cards → funnel with cog → many men / few women | `ads_eu_uk` |
| Information seeking | chatbot / search / video windows with intent icons, notes handed between them, a reader | `info_seeking` |
| Betting apps, India | phone ad (rising line, plane, coins) → stack of 1-star reviews, locked withdraw button | `betting_india` |
| Polarization | two clashing speech bubbles in different scripts, a reading glass on a stack of books | `polarization` |
| Toxicity modelling | network of faces in circles, terracotta toxic links, peace-bot robots at hubs | `toxicity_model` |
| Indic LLMs | bookshelf: packed English shelf above, a few Indian-script books thinning out, a robot reading | `indic_llms` |
| Uli dataset | post with a slur blacked out, a checklist and pencil, annotators in circles | `uli` |
| Toxicity on Twitter | three people: small→big message (amplifier), big→small, same→same | `toxicity_twitter` |

### 4.3 Writing a paper scene

Add a function to `_sketches/paper_sketches.py` with this shape:

```python
def my_paper() -> Sketch:
    """One paragraph: the paper's finding, and how the drawing shows it."""
    sk = Sketch(99, "Alt text: one plain sentence describing what is drawn.")
    sk.add(frame(sk, dots=24, avoid=[(x, y, w, h)]))    # panel + stipple; keep dots off your motifs

    # … the scene: sk.add(...) each part, back to front …

    sk.edges = frame_edges(sk)                         # ALWAYS last: rule + hatched edges on top
    return sk
```

Then register it in `SCENES` (name → function). The name becomes the file name and the
`preview` value. Run `python3 _sketches/paper_sketches.py my-paper`.

The canvas:

- `viewBox` is **400 × 300**, origin top-left. Everything is clipped to the inner panel
  (5…395, 5…295), so busts and shelves can run off the bottom edge on purpose.
- The seed (first argument of `Sketch`) fixes all randomness (stipple, hatching jitter,
  script marks). Use a new number per drawing. Change it if the stipple lands badly.
- Draw back to front: later `sk.add` calls paint over earlier ones.
- Use `g(parts, "translate(x y) rotate(a) scale(s)")` to place and rotate groups. Small
  rotations (±2–6°) on cards and windows make a scene feel hand-placed.

The kit (`from ink import …`), in short; read the docstrings in `ink.py` for details:

| Part | Use |
|---|---|
| `INK`, `PAPER`, `SPOT`, `W`, `H` | colours and canvas size |
| `path(d, fill, stroke, sw, extra)` | any SVG path; `extra=' stroke-dasharray="4 4"'` for dashes |
| `g(parts, transform)` | group and transform |
| `frame(sk, dots, avoid)` / `frame_edges(sk)` | the panel; edges go last, into `sk.edges` |
| `card(sk, w, h, fill, rx)` | floating card with hatched shadow (ads, windows, reviews, posts) |
| `bubble(sk, w, h, tail='bl'\|'br', fill)` | speech bubble, origin top-left |
| `script_marks(kind, x, y, w, color, sw, rng)` | fake writing: `latin`, `deva`, `tamil`, `arabic` |
| `hatch_strip(sk, x1, y1, x2, y2, depth, side, slant)` | "////" along an edge (under a desk, a shelf) |
| `hatch_fill(sk, clip_d, (x, y, w, h), gap, angle)` | hatching clipped to a shape |
| `stripes(sk, clip_d, bbox)` | horizontal stripes in a shape |
| `stipple(sk, x, y, w, h, n)` | scattered dots |
| `head(hair, mouth, glasses, moustache, beard)` | a head, ~26×37 units, centred on the eyes, facing right |
| `bust(sk, hair, shirt, mouth, glasses, depth)` | head and shoulders; scale it with `g(…, "translate() scale()")` |
| `standing(sk, …)` | full crowd-style figure |
| `spiky(sk, r, n, inner, fill)` | a spiked, angry bubble (toxicity) |
| `scribble(sk, w, h, color)` | angry scrawl inside a spiky bubble |
| `arrow(x1, y1, cx, cy, x2, y2, color, sw, dash)` | curved arrow with open head |
| `robot(face, chest)` | chatbot head (LLMs, bots) |
| `book(w, h, fill, marks, bands, rng)` | a book on a shelf, origin bottom-left |
| `phone(w, h, screen)`, `hand(x, y, side)`, `tube(d, w)` | phone, hand, limb |

Options: `hair` = `short`, `parted`, `curly`, `bald`, `long`, `bun`, `bob`; `shirt` = `white`,
`black`, `stripe`, `check`, `spot` (terracotta), `saree`, `dupatta`; `mouth` = `smile`, `line`,
`open`. Mirror a person to face left with `scale(-s s)`.

To crop a person into a circle (portrait medallion, network node), as in `toxicity_model` and
`uli`:

```python
cid = sk.uid("n")
sk.defs.append(f'<clipPath id="{cid}"><circle cx="{x}" cy="{y}" r="25"/></clipPath>')
sk.add(circle(x, y, 25, fill=PAPER, sw=0, stroke=None))
person = g(bust(sk, hair="bun", depth=30), f"translate({x - 2} {y - 3}) scale(0.74)")
sk.add(f'<g clip-path="url(#{cid})">{person}</g>')
sk.add(circle(x, y, 25, fill="none", sw=2.6))
```

`circle`, `rect`, `lines`, `star`, `football`, `seven` and `mini_head` are small helpers at the
top of `paper_sketches.py`. Add new shared parts to `ink.py`, with a docstring, when they could
be reused.

### 4.4 Reviewing a drawing (required)

There is no rasteriser in the toolchain, so look at the SVGs through the running site:

1. Open `http://0.0.0.0:8080/assets/img/publication_preview/<name>.svg`. To see it large,
   run this in the page: `document.documentElement.setAttribute('width','1200')`.
2. Then open `/research/` and look at it **at its real size (~240px)**. Most problems only
   show there.
3. Check, and fix by changing the Python:
   - Can you tell what it is about in two seconds at 240px? If not, cut motifs and enlarge
     what is left.
   - Is the terracotta on the one element that is the point?
   - Are there lines thinner than ~1.2 units? They vanish at display size.
   - Does anything collide, float oddly, or get clipped by the frame where it shouldn't?
   - Is any stipple dot sitting on a motif? Add that area to `frame(..., avoid=[...])`.
   - Does it sit well next to the other seven on `/research/`: same weight, same density?
4. Jekyll copies new files on its next rebuild (a few seconds). If the browser still shows the
   old image, wait and add `?v=<anything>` to the URL.

### 4.5 Licence and credit

The drawings are original vector work *after* the Votes in a Name style; none of that
repository's image files is embedded, so its CC BY-SA 4.0 licence does not bind these files.
The credit line under the research list (`drawings-credit` in `_pages/publications.md`)
names the style source. Keep it. **If you ever embed or trace one of the Votes assets**
(`crowd/`, `face-builder/`, `election-assets/`), you must credit Reechik Banerjee / Diagram
Chasing and that drawing must be shared under CC BY-SA 4.0. Prefer drawing your own.

### 4.6 Press icons

Press icons are the same style, shrunk to an emoji-sized mark, shown at **52px**
(`3.25rem`) beside each press item.

Rules that differ from paper drawings:

- Canvas is **100 × 100**. There's no frame, and the background is transparent.
- **One motif.** At 52px, anything with more than one object is mud.
- **Heavier lines**: `LW = 4.2` for outlines, `LW2 = 3.0` for details (about 2px on screen).
  Nothing under ~1.6.
- A hatched drop shadow (`shadow(ic, d)`, where `d` is the outline path) gives the
  ink-and-hatching feel. Use it on the main shape.
- Terracotta on one part. Large black shapes (a phone, a ballot box) carry well at this size.
- A gentler ink filter than the paper drawings (`scale=1.6`), so small shapes do not warp.

Template, in `_sketches/press_icons.py`:

```python
def outlet_topic() -> Icon:
    """What the article is about, and why this motif."""
    ic = Icon("Alt text: one plain sentence describing what is drawn.")
    d = rrect_d(18, 14, 64, 70, 5)            # outline of the main shape
    ic.add(shadow(ic, d), path(d, fill=PAPER, sw=LW))
    # … one motif, terracotta on the key part …
    return ic
```

Register it in `ICONS` and run `python3 _sketches/press_icons.py`. Helpers in that file:
`Icon`, `circle`, `rect`, `rrect_d` (rounded-rect path), `shadow`; it also imports `head`,
`script_marks`, `path`, `g` from `ink.py`. To put a face in a frame, clip `head(…)` scaled
≈1.0 to the frame (see `pulitzer` and `wef`).

The existing icons, as models:

| Item | Icon | Function |
|---|---|---|
| Pulitzer: AI undressing economy | a woman's photo with a chain hooked through it | `pulitzer` |
| Digital Futures Lab: open source AI | an open padlock with `</>` | `dfl` |
| CDT: Tamil moderation | a Tamil speech bubble, half hatched out | `cdt` |
| FOSS United: Feluda maintainer | a magnifying glass over a commit graph (Feluda is Ray's detective) | `forklore` |
| WEF: deepfakes in elections | a phone with a face split by a terracotta seam | `wef` |
| NYT: army vs. flood of deepfakes | a wave carrying video frames | `nyt` |
| Nieman Lab: journalists vs. deepfakes | a notebook with a waveform, the suspect part boxed | `nieman` |
| DPGA: election information integrity | a ballot box with a shield, ticked ballot going in | `dpga` |

Review the same way: open `http://0.0.0.0:8080/assets/img/press/<name>.svg` large, then look
at `/press/` at real size, and at 375px wide.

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
| `_pages/publications.md` | `/research/`: loops over `ongoing` then `published` and renders the bib. |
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
