# CleanTake website

The site for **CleanTake** (working name), the retake and pause remover for Mac, iPhone and iPad (app repo
~/cleantake-app). GitHub Pages serves this repo's `main` branch from the root at https://coderalert0.github.io/cleantake-site/.
Made Dec 10 2026, before the app has an App Store record: the pages say "Coming soon to the App Store" and show no
price. Same layout and build as the Trueline site (src/build.py is the shared generator, copied in; this copy takes
`OPERATING_SYSTEM` from the config and leaves out offers while `OFFERS` is empty).

## Build and check

```
python3 -m venv .venv && .venv/bin/pip install markdown pillow
.venv/bin/python src/build.py          # writes the pages, sitemap, robots.txt, llms.txt, icons and img/og.png into the root
python3 src/check.py                   # pages, internal links and anchors, titles, descriptions, JSON-LD, sitemap
```

Edit only `src/`, `style.css` and `site.js`; every `.html`, `sitemap.xml`, `robots.txt`, `llms*.txt`, `icon.png`,
`favicon-32.png` and `img/` in the root is generated. Everything about the app (names, facts, privacy facts, wording)
is in `src/site_config.py`; check it against the app when the app changes, and change `UPDATED`.

What the site describes is what a store build does: English speech only (Punjabi is in the owner's own build only),
and no publishing or AI thumbnails (they need the owner's own accounts and keys). When the app gets its real name and
an App Store record: set `NAME`/`APP_NAME`, `APP_ID`, prices (`OFFERS`, a pricing section) and add screenshots in
`src/art/shots/` with `shots.json`.

| Source | Page |
|---|---|
| `src/pages/home.html` | `index.html` |
| `src/pages/support.body.html` | `support.html` |
| `src/pages/privacy.body.html` | `privacy.html` |
| `src/pages/terms.body.html` | `terms.html` |

The app icon is `src/art/icon-1024.png`, copied from ~/cleantake-app/App/Assets.xcassets/AppIcon.appiconset.
The support address is written by `site.js`. `f20c61879019fc0d79655527b61ae2ba.txt` is the IndexNow key shared by
the app sites on coderalert0.github.io.
