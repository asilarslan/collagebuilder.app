# collagebuilder.app

Website for **Collage Builder: Photo Editor** (Android, [Google Play com.asilarslan.collagebuilder](https://play.google.com/store/apps/details?id=com.asilarslan.collagebuilder)).
GitHub Pages, custom domain in `CNAME`; pushing to `main` publishes.

```bash
python3 build.py          # regenerate all pages, sitemap.xml, robots.txt, manifest.json
python3 build.py --ping   # after deploy: submit all URLs to IndexNow
```

- 4 languages: English (`/`), German (`/de/`), Spanish (`/es/`), French (`/fr/`)
- 21 pages per language (`content/pages_<lang>.py`): 10 collage types, 6 ideas, 5 guides — spec in `content/PAGES_SPEC.md`
- Free browser tools (`assets/tools.js`, nothing is uploaded): collage maker (`/collage-maker/`) and seamless carousel splitter (`/carousel-splitter/`)
- Images are the app's real Google Play screenshots and crops of them; store links carry a `referrer` with `utm_campaign` per placement
- Privacy policy and terms (`content/legal.py`) are served at `/privacy.html` and `/terms.html`, the URLs the Play listing uses
- Styles: `assets/theme.css` (colors) + `assets/base.css` (shared layout), inlined into every page
- Ratings are shown only once there are at least 10 (`MIN_RATINGS`, `content/app.json`)
