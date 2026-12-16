# Yōkoso — website source

Sushi and Pan-Asian dining, Al Madani Tower, Sylhet. Static site: no framework, no database.
Everything is generated from `data/menu.json` and the builders in `src/`.

## Build · test · deploy

```
python3 make.py                 # builds the whole site into dist/  (≈0.1 s)
python3 tests/check_site.py     # 16 end-to-end checks — must say "All checks passed."
```
Tests need Playwright once: `pip install playwright && python3 -m playwright install chromium`.

**Deploy** — either drag the `dist/` folder onto the Netlify site's *Deploys* page, or connect this
repository to Netlify (the root `netlify.toml` runs `python3 make.py` and publishes `dist/`).
Security and cache headers live in `static/_headers`, which Netlify honours both ways.

## Where things are

| Path | What it builds |
|---|---|
| `data/menu.json` | The menu: 17 sections, sets and dishes, transcribed from the printed menu (Dec 2026). **The single source for every price and dish.** |
| `src/shell.py` | Shared by every page: the facts (phone, address, domain), footer, reservation sheet, dish portraits, evening light, final polish. |
| `src/home.py` | Homepage: the ink pond (`frag.glsl`), the boats, the Card, Visit, the close. |
| `src/menu.py` | The Menu (`/menu/`): Chronograph dial, filters, Ask the menu, lively dishes. |
| `src/pages.py` | Story, Visit, Privacy, 404, sitemap, robots. |
| `src/shaderlib.py`, `src/food.py`, `src/frag.glsl` | Shader header, the drawn boat, the pond shader. |
| `static/` | Copied into `dist/` as is: offline worker, app manifest, icons, share image, headers, redirects. |

## Common changes

**A price or dish** — edit `data/menu.json`, then build. Fields per dish: `name`, `price`
(`"670 / 1,320"` for rolls in two portion sizes, `"Chicken 470 · Beef 540"` for variants, `"MRP"`), `description`, `pick` (chef's pick 推), `vegetarian`,
`sharing`, `heat` (0–3). A chef's pick with a description automatically gets a portrait.

**The three dishes on the homepage** — `PICKS` in `src/home.py` (use starred dishes only).

**Chef's picks and heat** follow the printed menu's ★ and chillies; set menus carry `pick` and `sharing` fields of their own.

**Phone, address, domain** — the top of `src/shell.py` (`PHONE_TEL`, `PHONE_TXT`, `WA`, `ADDR1/2`, `SITE`).
`SITE` drives canonical links, share previews, Google's restaurant data and the sitemap.

**Opening hours (12:30 pm – 11 pm)** appear in five places — change all five together:
1. `HOURS_TXT` and the footer text in `src/shell.py`
2. `openingHoursSpecification` in `restaurant_ld()` in `src/shell.py`
3. The live clock under the name: `750` (12:30) and `1380` (23:00) minutes in `src/home.py`
4. Reservation times: `for(var m=750;m<=1350;m+=30)` in `RESV_JS`, `src/shell.py`
5. Visit page rows in `src/pages.py`

**Exchange rates** — `RATE={BDT:1,GBP:163,USD:123}` in `src/home.py` and `src/menu.py`
(checked 25 September 2026; converted prices show ≈).

**After changing any file in `static/`** — bump `const V = 'yokoso-v2'` in `static/sw.js` so
returning visitors' offline copies refresh.

## Living details

- **Evening light** follows Sylhet's sunset; **rain** falls on the pond when it rains in Sylhet
  (live weather from open-meteo.com, no key, cached 20 min). Preview any sky with
  `?sky=rain`, `?sky=evening`, `?sky=rain,evening`, `?sky=day`.
- **Reservations** compose a complete WhatsApp request; nothing is stored anywhere.
- **Analytics-ready**: key actions carry `data-ev="…"`. Paste a Plausible (or GA4) snippet into
  the pages' `<head>` and add its domain to `script-src` and `connect-src` in `static/_headers`.

## Pending (needs the restaurant)
Domain · self-hosted fonts (upload Shippori Mincho + Zen Kaku Gothic New) · last seating time ·
halal / parking / payments for a *Good to know* page · the kitchen's story · guest reviews ·
social links · OpenStreetMap export for the drawn map.

*The older Astro project is superseded by this repository.*
