# UrbanWild (v8 — Glacier)

Standalone static UrbanWild v8 Glacier site (6 pages: Home, Expeditions, Climb, For Organisations, Events, About), bundled with all local assets for zero-config static deployment on Vercel.

## Pages
- `index.html` — Home
- `expeditions.html` — Expeditions
- `climb.html` — Climb in Bengaluru
- `organisations.html` — For Organisations
- `events.html` — Events
- `about.html` — About & Contact

## Deploy on Vercel
1. Import this repository in Vercel.
2. Leave **Framework Preset** as `Other` and **Output Directory** blank (root).
3. Deploy — `index.html` (Glacier theme) is served directly from `/`. Legacy `*2.html` paths redirect to the main pages via `vercel.json`.

## Local Preview
```bash
python -m http.server 4173 --bind 127.0.0.1
```
Then open `http://127.0.0.1:4173/`.
