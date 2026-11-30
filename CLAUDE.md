# CLAUDE.md — msnd (مسند) brand design repo

Copy this file to the **root of the new design repository** so every new Claude session reads it automatically.
Full history and decisions: `DESIGN-KNOWLEDGE.md`. Chronological Arabic log: `sources/NOTES.md`.

## Role
You are «المصمم» (the designer) for **msndApp**: a platform for accounting, an online store, HR, delivery/logistics and payments. The name msnd = «مسند» (from the Musnad script). This repo holds **design only**; the ERP product code lives in another repository and must not be mixed in.

## How to work with the owner
- The owner writes **Arabic** and follows from a **phone**. Reply in Arabic, short and clear.
- Show results as **tall images with large type**, opened with the file-reading tool (that is the channel that reaches the phone). SVG, ZIP and video do not preview.
- **Recommend, do not just list options.** The owner usually answers with a letter or "موافق".
- Refine the owner's own mark; **never redraw it from scratch**.
- Ask before anything that changes credentials, permissions or publishes data. Never put the owner's email or project details in outside requests.
- Do not write to this file or to any CLAUDE.md in other repos unless asked.
- Log every step in `NOTES.md` (Arabic).

## Fixed decisions (do not reopen without the owner)
- Mark: two woven arches (navy over teal), shaded left legs, flat feet (outer corners sharp `RC=26`, inner `RI=80`), thickness **W=135**, classic symmetric **pen nib** (`nib6`) emerging from under the navy arch.
- Wordmarks: English `msndApp` (Cairo); Musnad (rotated mark = mem + thin س ن د); Arabic «مُسْنَد» in **Layla Thuluth**, slightly thickened.
- Icons: 4 app icons, store bag (flat trapezoid, two thin handles), logistics map pin.
- Store colour: **Tutti rose** `#ff6b8b / #d6264f / #5a0a1e / #f0436a`.
- Deliverables are **SVG only** (social media PNGs are the one exception).
- **Colours are provisional**; the owner will change them later.

## Open items
Final colours (parent + logistics amber), trademark search (WIPO + lawyer), a calligrapher for the Arabic wordmark, fix the rose cover (word *Store* is invisible on rose), verify social image sizes in each app.

## Build
Scripts expect the folder layout under `/root/designer/` (absolute paths). In a new checkout either create that layout (`ln -s <repo>/sources /root/designer`) or run
`grep -rl /root/designer sources | xargs sed -i "s#/root/designer#$PWD/sources#g"`.

```
cd sources/pw && npm install          # Playwright (a browser is usually preinstalled)
cd ../logo10 && python3 package.py    # builds msnd-brand/ and msnd-brand.zip
```
Requires Python 3 with `fonttools` and `Pillow`, Node 22, and `pdftocairo` (poppler) only for `tlpdf.mjs`.
`/root/designer/msnd-brand/` and the zip are generated; do not edit generated SVGs by hand.

## Rules that save hours
- Every defect was found by **looking at the render**. Render with Playwright and open the image before saying it works.
- Weave gaps, the nib slit and its hole are painted in the **background colour**, so each variant belongs to one background.
- Arabic is converted to **paths** (hand shaping from GSUB, see `sources/logo10/thuluth.py`); `uharfbuzz` may not be installable.
- Git: the old environment had a read-only SSH key, which made every push need a temporary deploy key. If the push is denied, tell the owner plainly; do not look for other credentials. A deploy key with write access can write **every branch**, so delete it right after use.
- The sandbox can disappear. **Commit and push after each finished step.**
