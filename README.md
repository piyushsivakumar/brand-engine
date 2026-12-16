# brand-engine

A client-agnostic organic social media engine. It plans, writes, renders, schedules and reviews short videos and LinkedIn carousels for Instagram, Facebook and LinkedIn, with the owner approving posts until each series earns auto-posting.

This is the template of `piyushsivakumar/arrow-brand-engine`. Code and prompts are generic; everything client-specific is in [`config/`](config/README.md), filled here with invented placeholders.

## Status

- **Engine code is working.** `engine/` (renderer, carousel builder, voice, config loader) is the proven code from arrow-brand-engine, checked by a preview render (see "Run it").
- **Content prompts are v0.** Everything in `prompts/` and the sample Brand Bible carries a "v0 draft" line. They will be replaced when Arrow's content quality system passes its review in arrow-brand-engine. Don't rely on them for a client's real quality bar yet.
- The sample Hook Library, Learnings, specs and sheet rows are invented.

## How it works

```
Drive "Social Engine"               this repo                       outside
---------------------               ---------                       -------
Brand Bible        ─┐
Hook Library        ├─> prompts/producer.md ─> spec JSON ─> engine/render.py  ─> reel .mp4
Learnings           │        (Sunday)                   └─> engine/carousel.py ─> LinkedIn .pdf
Content Calendar  <─┘                │
   (Google Sheet)                    └─> owner approves in the sheet
        ^                                   │
        │                prompts/publisher.md (Monday) ──> Buffer API ──> IG / FB / LinkedIn
        └──────────────  prompts/analyst.md   (Monday) <── Buffer stats, lead tracker
```

Each weekly job reads only its prompt, `prompts/rules.md` and the 4 Drive files, then writes to the sheet. A full diagram is in `config/docs/flowchart.html`.

| Folder | What's in it |
|---|---|
| `engine/` | Python renderer: reels (`render.py`), carousels (`carousel.py`), voice (`tts.py`), config loader (`brand.py`) |
| `prompts/` | Instructions for each scheduled job, plus shared rules and the quality gate |
| `sheets/` | Layout of every Content Calendar tab (headers + 3 invented rows) |
| `config/` | Everything client-specific (placeholders here); see `config/README.md` |

## Set up for a new client

1. **Copy this repo** to a new repo for the client (use as a template, or clone and change the remote).
2. **Fill `config/`.** Work through the table in [`config/README.md`](config/README.md): `brand.json`, `accounts.json`, `schedule.json`, `engine-settings.csv`, then the Brand Bible, Hook Library and Learnings. Replace `assets/logo.png`. Delete the example specs and captions.
3. **Connect Drive and the sheet.** Create a Drive folder with the Brand Bible, Hook Library, Learnings and Engine Rules docs, and a Google Sheet with one tab per CSV in `sheets/content-calendar/` (headers only, row 1 frozen). Put every ID in `config/accounts.json` → `drive`.
4. **Connect Buffer.** Create or use the client's own Buffer account, connect their channels, create an API key, and put the login and key variable name in `config/accounts.json` → `buffer`.
5. **Set `.env`.** `cp .env.example .env` and fill `BUFFER_API_KEY` and `PEXELS_API_KEY` (never commit `.env`). Download the Kokoro model files for voice (below).
6. **Preview, then schedule.** Run the preview commands below with your own spec. Run week 1 by hand, and only create the scheduled tasks from `config/schedule.json` after the owner has approved a week.

## Run it

You need Python 3.10+ and ffmpeg.

```bash
pip install -r requirements.txt
cp .env.example .env
```

Quick preview (no keys, no voice model; brand-gradient background, silent):

```bash
python3 engine/render.py config/specs/W01-R1.json out/ --no-voice
python3 engine/carousel.py config/specs/W01-L1.json out/W01-L1.pdf
```

Full reel with stock footage and voice:

1. Download `kokoro-v1.0.int8.onnx` and `voices-v1.0.bin` from the `model-files-v1.0` release of github.com/thewh1teagle/kokoro-onnx into `engine/models/` (git ignores it), or set `KOKORO_MODEL` / `KOKORO_VOICES`.
2. Set `PEXELS_API_KEY` (free at pexels.com/api).
3. `python3 engine/render.py config/specs/W01-R1.json out/`

Output: `<id>.mp4`, `<id>-cover.jpg`, `<id>-credits.json`. `engine/used_clips.json` remembers used stock clips.

## Spec format

Reel: `{"id": "...", "series": "S3", "voice": "af_heart", "cta": "End card text", "beats": [{"text": "On-screen text", "vo": "Spoken line", "query": "pexels search", "n": 1, "min": 1.8}]}`

Carousel: `{"id": "...", "slides": [{"kind": "title", "title": "...", "body": "..."}, {"n": 1, "title": "...", "body": "..."}, {"kind": "cta", "title": "...", "body": "...", "foot": "..."}]}`

## What it connects to

| Service | Used for | Secret |
|---|---|---|
| Google Drive + Sheets | The 4 source files and the Content Calendar | Claude's Google connectors |
| Buffer (the client's own account) | Scheduling posts and reading stats | `BUFFER_API_KEY` |
| Pexels | Free stock video | `PEXELS_API_KEY` |
| Kokoro ONNX | Free AI voice, runs locally | none (model files downloaded) |
| Lead tracker (optional) | Counting enquiries from social, read-only | Claude's Google connectors |
