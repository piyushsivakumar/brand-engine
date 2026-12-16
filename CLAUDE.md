# Rules for working on this repo

This is the client-agnostic template of `piyushsivakumar/arrow-brand-engine`. Fixes to generic code go in both repos.

## Layout
- `engine/`, `prompts/` and `sheets/` must stay **generic**. No client name, website, colours, handles, IDs or facts in them. Put those in `config/` and read them from there (`engine/brand.py` for code).
- `config/` holds placeholders and invented samples. `config/README.md` lists each file and what a new client fills in. For a real client, work in a copy of this repo, not here.
- `sheets/` holds layouts only: header row + 3 invented rows (year 2030, example.com). Never real data.

## Never commit
- API keys, tokens or `.env` (names go in `.env.example` only).
- Real lead, client or contact data, metrics rows or sheet exports.
- Rendered media (mp4, wav, large PDFs) or the Kokoro model files. `.gitignore` covers these; don't force-add.

## Status of the content layer
- Engine code is working. `prompts/` and `config/brand-bible.md` are **v0 drafts** (each says so on its first line). When arrow-brand-engine's content quality system is approved, copy the generic parts over and remove the marker lines. Don't "improve" them independently.

## Content rules the code must keep
- Posts only use the Brand Bible's **Approved Facts**. Never invented reviews, numbers or results. No faces. No copyrighted music.
- Every job checks `PAUSE_ALL` first and writes a Run log row.
- Publishing only through Buffer's API.
- Don't write to a live sheet, Drive or Buffer while working on code unless the owner asks.

## Working
- Test a change with a quick preview before committing:
  `python3 engine/render.py config/specs/W01-R1.json /tmp/out --no-voice` and
  `python3 engine/carousel.py config/specs/W01-L1.json /tmp/out/x.pdf`.
- Small commits with clear names. Explain steps plainly: the owner is not a developer.
