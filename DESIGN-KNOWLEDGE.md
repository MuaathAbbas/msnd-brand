# msnd (مسند) — Brand Design Knowledge File

Everything learned while designing the msndApp identity: what was decided, why, how it is built, what failed, and what is still open. Written so that a new designer or a new AI session can continue without the original conversation.

- Product: msndApp — a platform for accounting, an online store, HR, delivery/logistics and payments.
- Name: **msnd = «مسند»**, after the Musnad (Ancient South Arabian) script.
- Owner language: Arabic. The owner follows on a phone, so every result was shown as a tall, large-type image.
- All deliverables are **SVG only** (except the social-media PNGs, which platforms require).
- Colours in the package are **provisional**. The owner will change them later; every file is code-generated so a recolour is a one-line change.

---

## 1. The mark

The owner supplied the idea: **two overlapping arches (an "M")**, navy over teal, woven. The designer refined it; the owner explicitly rejected a redraw ("refine, do not redesign").

Final decisions, in order of approval:

| # | Decision | Notes |
|---|---|---|
| 1 | **Woven** overlap (navy arch passes over the teal one) | Chosen over XOR and tri-colour split |
| 2 | Hill-like arches, shape between two proposals | Low height relative to width, soft curve |
| 3 | A "pen stroke" shade on the **left leg of both arches** | Smooth boundary that exits along the other leg's inner edge |
| 4 | Feet: flat base, **sharp outer corners (RC=26)**, **rounder inner corners (RI=80)** | A full round cap was rejected as "a perfect circle" |
| 5 | Thickness **W=135** (options were 160/135/115) | 135 keeps the nib and the gap readable at icon size |
| 6 | Small triangle between the arches becomes a **pen nib** | See section 2 |

### Geometry constants (`logo8/pen.py`)
`H=640` height, `S=0.67` leg slope, `R=170` crown radius, `W=135` ribbon width, `GAP=round(22*W/160)` halo width, `BASE=800` baseline.
Derived: `k=sqrt(1+S²)`, horizontal half-width `h0=W*k/2`, `top=BASE-H`, `half=S*H`, `cA=half+W`, `cB=cA+1.21*half`.
Teal arch B's left-leg centreline: `x = cB - S*(y-top)`. Leg direction `u=(-S,1)/k`, perpendicular `n=(1,S)/k`; negative offsets along `n` are the outer edge.

### How the weave is drawn
1. Draw B (teal) with its gradient.
2. Draw A's **halo**: the same path at width `W+2*GAP` in the *background colour*.
3. Draw A (navy) on top.
This is why every asset is background-specific (see section 8).
A blurred shadow of A is masked so it only falls on B (`mask#onB`), never on the white page.

---

## 2. The pen nib (the hardest part)

The triangle left between the arches was turned into a fountain-pen nib. It took many iterations; the owner's feedback shaped each:

1. Realistic nib, shape of the piece may change → rejected: looked like an illustration pasted into a flat geometric mark.
2. "Rotate it so it sits on the same line as the leg" → nib axis parallel to B's left leg.
3. "Tip at the outer edge, not centred" → later reversed (see 7).
4. Reference photo of a gold nib: the middle is **raised**, not slanted.
5. "Slit toward the outside, not the middle" → one-sided nib.
6. "The shape is not sensible" / "the nib is not consistent with the logo" → the illustrative nibs (`nib2`..`nib5`) were abandoned.
7. Owner picked the **simplified nib (option ج)**; then asked for the slit and breather hole to be added **without changing the outer shape**; then "it resembles inappropriate things" → rebuilt as a **classic symmetric nib** (`nib6`).

**Final: `nib6` in `logo9/ideas.py`.**
- Axis parallel to B's left leg through the leg centreline; base half-width `0.5*W`, **hidden under the navy arch A** (the nib "emerges from beneath" it).
- Both edges leave the base along the leg then taper by a cubic Bézier to a fine point on the baseline.
- Slit on the axis ending in a round breather hole (`r = 0.07*W`); the inner half is darkened (opacity .22) for a metal ridge.
- Implementation detail: `pen.mark(..., under=<nib svg>, under_mask=<nib outline>, holeB=<hole polygon>)`. `holeB` is an even-odd clip that removes the original triangle from B and from B's shadow mask; `under` is drawn with B but beneath A's halo.

### Lessons
- A **background polygon covering the old triangle** gave double anti-aliasing (a ghost outline). The `holeB` clip on B itself fixed it.
- A's blurred shadow showed inside the hole until the `onB` mask was clipped by `holeB` too.
- The feet clip cut the nib's bulge into a notch; fix was drawing the nib **outside** the feet clip, cut only at the baseline (`flat` clip).
- A **tip that floats above the baseline** happens when the tip is moved sideways; solve with `L=(BASE-1-ys-(S/k)*v_tip)*k`.
- A local function named `hw` shadowed the global half-width float → `TypeError`. Use distinct names.
- Asymmetric "leaf" shapes read as unintended objects. Symmetric, restrained shapes are the safe choice for a logo.

---

## 3. Wordmarks

| Variant | Content | Where it is built |
|---|---|---|
| English | mark + `msnd` (navy) + `App` (teal), Cairo Latin 700 | `logo10/lockup.py` `en()` |
| Musnad | mark **rotated a quarter turn** = the Musnad letter *mem*, closed by a thin teal stem on its open side, then **س ن د** in Musnad glyphs at **2/3 of the mark height**, thinned | `lockup.py` `ye()` |
| Arabic | mark + «مُسْنَد» in **Thuluth** | `logo10/thuluth.py`, `package.py` `ar()` |
| Stacked | mark, Arabic, then Latin | `package.py` `stack()` |

- Musnad glyph outlines live in `logo4/glyphs.json` (keys `m s n d sep s1`). Letters are thinned by painting a background-coloured stroke (`thin=25`); `thin=70` was far too hairline.
- The rotated mark is `translate(0 Wd) rotate(-90)` on the upright SVG.
- The Arabic wordmark must be **outlined** — see section 4.

### Arabic typeface history
- Cairo Arabic was the first Arabic option; the owner wanted a calligraphic hand.
- **Thuluth with very little ornament** was requested; the owner approved **option A**: Layla Thuluth, slightly thickened (stroke ≈ 2.2% of the font size), with harakat → «مُسْنَد».
- **Diwani** was requested next. The only OFL Diwani font found (Layla Diwani) failed on this word: the initial *meem* is tiny (reads like a tooth of the *seen*), the noon has no dot, and the style is flat. **Not adopted.** The honest recommendation: have a calligrapher write «مسند» once (Thuluth or Diwani), then vectorise and integrate it. A commercial licensed Diwani face is the alternative.
- Free "Diwani" fonts on most font sites are personal-use only.

---

## 4. Shaping Arabic without HarfBuzz

`uharfbuzz` was not installable in the sandbox, so Arabic text was converted to paths in two ways:

**Method A — manual shaping (used for `thuluth.py`).** The fonts only have a GSUB table (no GPOS), so contextual forms are looked up by hand: for مسند use `meeminitial`, `seenmedial`, `noonmedial`, `dalfinal` (Cairo: `uniFEE3 uniFEB4 uniFEE8 uniFEAA`). Glyphs are laid right-to-left using `hmtx` advances and drawn with `SVGPathPen` + `TransformPen`.
- In the bundled Layla Thuluth, `noonmedial` includes the dot. Adding a second diamond makes مسند look like مستد. Place the fatha above the existing dot.
- Harakat (`damma`, `sukun`, `fatha`) are centred over their letter, a fixed gap above it (or above the dot).

**Method B — Chromium + Poppler (verified working, used to check results).** Shape with Chromium (full OpenType), print to PDF, then `pdftocairo -svg` gives true outlines. Useful when GSUB lookups are more complex than the hand method can handle.

---

## 5. Icons

- **App icons (4)**: upright mark on white or navy; rotated mark (the *mem*) on white or navy. All four are kept so themes can swap between them. Canvas 1024, corner radius 230.
- **Store icon**: the mark inside a **shopping bag**.
  - A cart was drawn and set aside (too many details, the mark shrinks).
  - A 3D bag read as a **cube** ("it became a cube"): rejected.
  - The first flat bag's single long handle read as a **padlock**: rejected.
  - Final: a **flat trapezoid bag, narrower at the top and wider at the bottom**, a folded top band, two long thin rope handles (back one darker) through two grommets. Handle width `HW=12`, centres `FC,BC,SP=497,533,200`. Code: `logo10/bag3.py`.
- **Logistics icon**: a **map location pin** with the mark inside its head and a short curve at the split tip (`logo10/services.cjs`). A truck, a box and a parcel-with-pin were drawn first; the owner asked for the pin.
  - First pin had a mismatched circle and triangle. Fix: classic proportions, head radius 7K, tip 13K below the centre, `K=35`, sides leaving the circle at its widest points and curving smoothly into the tip. Tangent points via `acos(R/d)` were wrong the first time.
  - Options C (teal pin on white) and D (teal pin on navy) were kept for theme switching.
  - Owner asked for the mark inside the disc to be larger (`disc r=R-34`, mark width 365).

---

## 6. Store sub-brand colours

The store gets its own colour so that it differs from the parent teal. The owner approved **«Tutti» rose**:
- light `#ff6b8b`, dark `#d6264f`, deep `#5a0a1e`, handle `#f0436a`.
- Only the teal half, the handles and the word *Store* change; navy stays the parent-brand colour.
- Alternatives shown: crimson (`#c8102e`) and pink (`#e0457b`).
- Planned: logistics gets amber (`#f08c00`/`#ffc94d` family). Not built yet.
- Six **store variants** exist for variety (rose bag with one arch white, all-white mark on navy, white bag on rose, navy bag on rose, rose bag with light-pink handles…). Code: `package.py` `variant()`.
- **Known defect:** the "rose cover" alternative (rose background, white `msnd`) makes the word *Store* nearly invisible. Do not use it until fixed.

---

## 7. Motion

Pure SVG/SMIL, so it plays in a browser and inside an `<img>` tag.
- `loading.svg` / `loading-dark.svg`: looping 1.8 s. A mask `<rect>` grows left to right so the mark appears to be *written* by a pen, then fades.
- `splash.svg` (1080×1920): navy background; the mark is written in 1 s, then «مُسْنَد» and `msndApp` fade up. Plays once and holds the last frame.
- Verified by pausing animations in Playwright and calling `setCurrentTime(t)` on the SVG root, then screenshotting each frame.
- Pitfall: screenshotting several `<svg>` elements in one page can show only the first frame; render one file per page.

---

## 8. Package layout and usage rules

`package.py` builds `msnd-brand/` and `msnd-brand.zip` (80 SVGs + a README).

- `1-logo/{color,dark,black,white}/` — every variant. **Each folder is made for one background**:
  `color` → white or light; `dark` → navy `#071c3a`; `black` → one colour on white; `white` → one colour on black `#000`.
  The weave gap, nib slit and breather hole are transparent. Pick each treatment for contrast.
- `1-logo/lettering/{diwani,sanaa}/` — alternate outlines for the word مسند.
- `2-icons/{app,store,store-variants,logistics,services}/`
- `3-store/msndStore*.svg`
- `4-motion/*.svg`
- All text is outlined paths. No font is needed to open any file.

One-colour versions (`black.py`): replace every mark colour by one ink, remove the shading overlays and the blurred shadow. The openings remain transparent.

---

## 9. Social-media pack (PNG)

Built in `social/` (`social.mjs`, `platforms.mjs`). A full-bleed square, **not** a rounded icon, because platforms crop to a circle; the bag is scaled to 86% to stay inside the circular safe zone. The owner chose **option ج (white bag on rose)**.

Sizes (third-party sources; **verify in each app before uploading**):

| Platform | Profile | Cover |
|---|---|---|
| WhatsApp Business | 640×640 (min 192) | none |
| Facebook | 320×320, shown as a circle | 851×315 (mobile crops the sides, so keep the logo central) |
| X (Twitter) | 400×400 | 1500×500 |
| Telegram | 512×512 | none |
| TikTok | 200×200 or larger (sources disagree) | none |
| Snapchat | no confirmed figure | none |

The rose avatar reads well on WhatsApp green, black (X, TikTok), Telegram blue, white and Snapchat yellow, so one avatar serves all platforms.

---

## 10. Working notes that saved time

- Build every asset **from code** (`logo8` → `logo10` scripts). A recolour or a thickness change is then one number.
- Render with Playwright (`chromium`, device scale factor 2 for what a person sees). Always **look at the result**; every defect above was found visually.
- For phone review: tall images, large type, one decision per image.
- Always give the owner a **recommendation**, not a menu. The owner often replied with a letter.
- Write the log after every step. Keep a `NOTES.md` (Arabic) in the working folder.
- Cairo woff2 files are embedded as data URIs in the preview pages, so they render without installed fonts.

### Environment pitfalls
- The sandbox is **ephemeral**. Anything not pushed is lost when it idles out.
- `SendUserFile` fails with "this session is not on a project thread". Images only reach the owner when opened with the file-reading tool.
- Pushing over SSH failed with "key marked as read only" (a read-only deploy key). A temporary ed25519 key was created, added by the owner with write access, used to push one branch, then deleted on both sides. A deploy key with write access can write **every branch**, so delete it right after use.
- The harness auto-denies credential probing (`ssh-add -l`, `ssh -T`) and `add_repo` for push; do not try to bypass it.
- Cross-session messaging was refused ("elevated_session_untrusted_device"). A peer session can still ask for a file to be printed as text with a sha256 and re-assemble it. A self-verifying Python script that regenerates files from a template plus colour vectors cut the transfer to about a quarter.
- A pixel diff after rounding coordinates to one decimal showed only anti-aliasing noise, so it is safe for transfer copies.

---

## 11. Fonts and licences

| Font | Use | Licence |
|---|---|---|
| Cairo (Latin 700) | `msndApp`, `msndStore` | SIL OFL 1.1 |
| Layla Thuluth (Mohammed Isam) | «مُسْنَد» | SIL OFL 1.1; Latin glyphs taken from Urdu Khush Khati |
| Katibeh | compared, not used | SIL OFL 1.1 |
| Layla Diwani | tested, rejected | SIL OFL 1.1 |
| Musnad letters | hand-drawn geometry | own work |

Text in the package is outlined, so the licences matter for redistribution of the font files only.

---

## 12. Open items

1. **Final colours** for the parent brand and for logistics (amber suggested). Deferred by the owner.
2. **Trademark check.** A reverse-image search found no match, but "M of two hills" is crowded; the closest were *Gobernanta* (an app) and *TransactionLink* (payments, rotated version). Recommend a WIPO/national search and a trademark lawyer before printing or filing.
3. **Calligrapher** for the Arabic wordmark (Thuluth or Diwani), then vectorise.
4. Fix the **rose cover** (`Store` word contrast) or drop it.
5. **Luxury refinements** that were suggested: lighter gradient, a one-colour version (done as black/white).
6. Per-platform covers for Facebook mobile safe area, and a cover in the rose colour.
7. Verify the social sizes inside each app.
8. A clean hand-off path for files (GitHub branch `design/msnd-brand` is the current one).

---

## 13. Script map

```
logo4/glyphs.json         Musnad glyph outlines (m s n d sep s1)
logo8/hills.py            arch shape, BASE
logo8/pen.py              the mark: weave, shading, feet, holeB/under/over hooks
logo9/musnad.py           rotation helper rot_of(), small-triangle helpers
logo9/ideas.py            nib1..nib6 and idea variants (nib6 is final)
logo10/final.py           build(w, dark): approved mark with nib6 at thickness w
logo10/lockup.py          English and Musnad lockups
logo10/thuluth.py         «مُسْنَد» outlined from Layla Thuluth
logo10/black.py           black and white one-colour versions
logo10/bag3.py            store bag icon
logo10/pin.py             former pin studies
logo10/services.cjs       four flat service icons, pencil alternative and three pin treatments
logo10/trace.cjs          two lights draw the outlines, followed by an edge-to-centre fill
logo10/draw.cjs           one-point ribbon reveal with original colours and weave
logo10/edge-motion.cjs    light tracing the mark, synced to the 135-unit silhouette
logo10/lettering.cjs      two alternate Arabic wordmarks
logo10/storecol.py        store colour palettes and msndStore lockup
logo10/package.py         builds msnd-brand/ and the zip
social/*.mjs              social avatars and covers
```
