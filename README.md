# UrbanWild Smooth (v5)

Standalone UrbanWild v5 site (*"One continuous climb"*), bundled with all local assets and linked Kilimanjaro trip page (`final-palette/trip.html`) for zero-config static deployment on Vercel.

## Deploy on Vercel
1. Import this repository in Vercel.
2. Leave **Framework Preset** as `Other` and **Output Directory** blank (root).
3. Deploy — `index.html` is served directly from `/`.

## Local Preview
```bash
python -m http.server 4173 --bind 127.0.0.1
```
Then open `http://127.0.0.1:4173/`.
