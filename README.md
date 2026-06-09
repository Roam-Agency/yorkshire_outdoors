# Yorkshire Outdoors — website (demo build)

Mobile-first, static multi-page site for Yorkshire Outdoors. No framework, no
build dependency — plain HTML/CSS/JS, hosted on GitHub + Netlify.

**Main call to action everywhere: phone 01845 537 766** (sticky call bar on
mobile, prominent call buttons throughout).

## Pages
- `index.html` — homepage (video hero, experiences grid, awards, reviews)
- `experiences/` — 4×4, quad biking, clay shooting, archery, axe throwing
- `corporate.html` · `families.html` · `hen-stag.html`
- `about.html` · `contact.html` (with map) · `booking-enquiry.html` (form)

## Run locally
```bash
cd yorkshire-outdoors
python3 -m http.server 8000
# open http://localhost:8000
```

## Editing pages
Header, footer and the mobile call bar are generated identically across every
page by `build.py`, so edit shared chrome **there**, not in each file:
```bash
python3 build.py   # regenerates all pages
```
Page-specific copy lives in `build.py` too (one block per page). The homepage
`index.html` is hand-authored (it's the most bespoke) — edit it directly.

## Adding images & videos
See `assets/README.md` for the exact filenames the site expects. Drop files into
`assets/images/` and `assets/videos/` and they replace the placeholders
automatically.

## Deploy: GitHub + Netlify
1. Create a GitHub repo and push this folder.
2. In Netlify: **Add new site → Import from Git →** pick the repo.
3. Build command: *(none)*. Publish directory: `.`  (`netlify.toml` sets this.)
4. Deploy. Point the `yorkshire-outdoors.co.uk` domain at the Netlify site.

## Make the booking form live
The form is a working demo (client-side only). To capture submissions with
**Netlify Forms**, edit the `<form>` in `booking-enquiry.html`:
```html
<form id="booking-form" name="booking" method="POST" data-netlify="true" netlify-honeypot="bot-field">
  <input type="hidden" name="form-name" value="booking">
  <p hidden><input name="bot-field"></p>
  ...
```
Then remove the `e.preventDefault()` demo handler in `js/main.js`. Netlify
collects entries under the site's **Forms** tab (free tier included).

## Notes / next steps
- Swap award-badge text for real logo images when supplied.
- Replace the embedded Google map with an API key version if you want styling.
- Add a real `favicon.ico` / site icons to the root.
- Consider `.webp` + `<picture>` for image performance once real photos land.
