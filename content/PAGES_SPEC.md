# Content for collagebuilder.app (content/home_<lang>.py → HOME dict, content/pages_<lang>.py → PAGES list)

Site for the Android app **Collage Builder: Photo Editor** (Google Play id com.asilarslan.collagebuilder).
Angle: photo collage maker for Android — grids, freestyle, Smart Collage, carousels, before & after, moodboards,
year-in-review recaps; collage ideas per occasion; practical guides; a free in-browser collage maker and carousel splitter.

## App facts you may use (Google Play listing + real screens only)
Listing:
- CLASSIC GRID: 1 to 100 photos, balanced automatically; hundreds of layouts with spacing, margins and rounded corners;
  swap photos with a long press, pan and zoom inside every cell.
- FREESTYLE: layers, groups, alignment guides and snapping; masks, borders and soft shadows; text with beautiful fonts,
  stickers, shapes and paper backgrounds.
- SMART COLLAGE: measures faces, subjects, sharpness, orientation and color on your device; ranks designs in eleven styles:
  Minimal, Editorial, Magazine, Cinematic, Polaroid and more (screens also show Fashion and Luxury); Shuffle for fresh variations.
- MORE WAYS TO CREATE: Year in review: "My Year in Nine", month by month and birthday recaps; seamless Instagram carousels
  that line up when swiped; scrapbook, magazine and memory layouts; Before & After comparisons, moodboards with palettes,
  photo stitching, exact social sizes.
- PHOTO EDITING: exposure, contrast, warmth, highlights, shadows, grain, vignette and more; film-inspired filters with
  adjustable intensity.
- EXPORT: JPEG, PNG, PDF and ZIP, from 1080 px up to 8K (Pro above 2160 px); save to gallery, share or print.
- PRIVATE BY DESIGN: no account, no ads, no tracking; photos processed on device and never uploaded.
- PRO (subscription): every template, Smart Collage, carousel export, premium fonts, filters and stickers, 4K/8K export.
  Weekly (3-day free trial for eligible new subscribers) or yearly. Do NOT state prices.
Screens (exact UI words):
- Home: "Smart Collage — Pick photos, get designed layouts in seconds" with "Try it"; CREATE row: Grid, Freestyle, Carousel;
  FEATURED TEMPLATES (some marked PRO) with "Browse all"; CONTINUE EDITING; bottom tabs Home, Templates, + (new), Projects,
  Settings; "Go Pro". Light and dark appearance.
- Templates: "Search templates", Favorites, style chips All, Minimal, Classic, Editorial, Luxury …; size chips Any size,
  4:5, 1:1, 9:16, 16:9, 2:3; template cards with names such as Quiet Pair (2 photos), Still Trio (3 photos), White Room
  (4 photos), Single Frame; heart to favorite.
- Smart Collage result: "Ranked by how well each layout fits your photos. Tap one to edit."; cards Cinematic (Best match),
  Magazine, Fashion, Luxury …; buttons Shuffle and Use best.
- Editor: close, undo, redo, layers, Export; bottom tools Replace, Crop, Adjust, Filters, Mask, Border; Filters row
  Original, Clean, Golden, Nordic, Mono … with an Intensity slider.
- Before & After: BEFORE/AFTER labels with a drag handle; layouts Side by side, Stacked, Diagonal; Swap order;
  "Drag the handle to compare."; Open in editor.
- Export sheet: FORMAT JPEG / PNG / PDF; SIZE Standard · 1080×1350, High · 1728×2160, 4K · 3840×…; Quality slider (e.g. 92%);
  Print; Export.
- Projects: "Search projects", sort Recent / Name / Favorites.
Rules: no ratings, download counts, user numbers, prices or speed claims; no iOS claims (site is Android/Google Play only).
Platform names (Instagram, Facebook, Pinterest, TikTok, WhatsApp…) may be used descriptively for sizes and sharing,
never in a way that implies affiliation. Only photos you have the right to use; for photos of other people, ask them.
Exact social sizes you may state (common platform recommendations): Instagram feed portrait 1080×1350 (4:5), square
1080×1080, story/reel 1080×1920 (9:16); Facebook post 1200×630 landscape or 1080×1080; Pinterest pin 1000×1500 (2:3);
X/Twitter post 1600×900 (16:9); YouTube thumbnail 1280×720; print: 300 DPI rule (e.g. 4×6 in = 1200×1800 px,
8×10 in = 2400×3000 px, A4 = 2480×3508 px, A3 = 3508×4961 px). Say sizes "can change; check the platform" once per page where relevant.

## home_<lang>.py (only for de/es/fr)
Copy the exact structure and keys of content/home_en.py (read it). Translate/adapt naturally for native speakers
(not word-for-word), keep facts identical. Rules:
- name/locale/badge/badge_alt/lang_label: de Deutsch de_DE de "Jetzt bei Google Play" "Sprache"; es Español es_ES es
  "Disponible en Google Play" "Idioma"; fr Français fr_FR fr "Disponible sur Google Play" "Langue".
- hubs (EXACT): DE k1 /de/collagen/ k2 /de/ideen/ k3 /de/ratgeber/ t1 /de/collage-erstellen/ t2 /de/karussell-teilen/
                ES k1 /es/collages/ k2 /es/ideas/ k3 /es/guias/ t1 /es/hacer-collage/ t2 /es/dividir-carrusel/
                FR k1 /fr/collages/ k2 /fr/idees/ k3 /fr/guides/ t1 /fr/creer-collage/ t2 /fr/decouper-carrousel/
- gallery: same tuples and same page keys, keep in-app names (Grid, Freestyle, Smart Collage, Cinematic, Magazine, Fashion,
  Luxury, Quiet Pair, Still Trio, White Room, Single Frame, Before & After) in English since the app UI is English.
- The Android app UI is translated (DE/ES/FR and more): use the exact local labels from the app's strings.xml
  (android/app/src/main/res/values-<lang>/strings.xml in the private app repo asilarslan/collage-builder), e.g. DE Raster,
  Freistil, Karussell, Vorlagen, Projekte. Filter names (Original, Clean, Golden, Nordic, Mono) stay English on Android.
- The + button opens the Create sheet: Smart Collage; "Year in review" (My Year in Nine, Month by Month, Birthday Recap);
  "Choose how to start" (Grid, Freestyle, Carousel, Scrapbook, Magazine, Moodboard, Before & After, Stitch, Memories,
  Social sizes); Template.
- compat ends with " · App auf Deutsch" / " · app en español" / " · appli en français".
- t1/t2: translate all strings including ratios labels (keep the keys "1:1" etc. EXACT), body HTML and faq.
- Titles 50-65 chars, desc 140-160 chars, with natural local search phrases (DE "Collage erstellen", "Fotocollage";
  ES "hacer un collage", "collage de fotos"; FR "faire un collage", "montage photo", "collage photo").

## pages_<lang>.py
PAGES = [dict(...), ...] with entries:
dict(key="photo-grid", kind="k1", lang="en", path="/collages/photo-grid/",
     title="<=65 chars, no site name", desc="140-160 chars", h1="...", intro="2 sentences, plain text",
     img="grid",   # one of: grid freestyle smart cinematic magazine fashion luxury quiet-pair still-trio white-room
                   #         single-frame before-after editor project export  (pick what fits; vary across pages)
     body="""HTML 450-650 words: <h2>, <h3>, <p>, <ul>/<ol>/<li>, <b>; optional <ol class="checks"> (<li><b>Title</b> text</li>)
             and <div class="table-scroll"><table>…</table></div>. Practical and specific: what it is, when to use it,
             which photos work, layout/spacing/size advice, step-by-step how to make it in the app with real UI words,
             export advice. Mention the app 1-2 times, never pushy. No links in body.""",
     faq=[("Q?", "A"), ("Q?", "A"), ("Q?", "A")],
     related=["key", "key", "key"])     # 3 keys from the list below, not the page itself

Keys (all 21, this order):
k1 collage types (10): photo-grid, freestyle-collage, smart-collage, instagram-carousel, before-and-after, moodboard,
                       photo-stitching, scrapbook-collage, magazine-collage, year-in-review
k2 ideas (6): birthday-collage, travel-collage, wedding-collage, baby-month-by-month, family-collage, pet-collage
k3 guides (5): how-to-make-a-photo-collage, collage-sizes-for-social-media, print-a-photo-collage,
               choosing-photos-for-a-collage, collage-design-tips

Paths: EN /collages/<slug>/ /ideas/<slug>/ /guides/<slug>/ with slug = key.
       DE/ES/FR: under the language hubs above; slug lowercase ASCII with hyphens using a local search phrase
       (e.g. DE /de/collagen/fotogitter/ or /de/ideen/geburtstagscollage/, ES /es/ideas/collage-de-cumpleanos/,
       FR /fr/idees/collage-anniversaire/). Every path unique, ends with "/".
Python: use triple-quoted strings for body; escape nothing else; keep valid Python (watch quotes inside strings).

Verify: python3 -c "import sys;sys.path.insert(0,'.');from content.home_XX import HOME;from content.pages_XX import PAGES;print(len(PAGES))"
then python3 build.py (must print all languages without errors).
