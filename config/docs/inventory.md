# Inventory: where each part of this client's engine lives

Template. Fill in the "Lives today" column as you set up, then commit.

| Part | Lives today | In repo |
|---|---|---|
| Engine code (`render.py`, `carousel.py`, `tts.py`, `brand.py`) | this repo | `engine/` |
| Job prompts | this repo | `prompts/` |
| Brand config | (fill in) | `config/brand.json` |
| Logo, font | (fill in) | `config/assets/` |
| Brand Bible | Drive doc: (fill in link) | `config/brand-bible.md` snapshot |
| Format and Hook Library | Drive doc: (fill in link) | `config/format-and-hook-library.md` snapshot |
| Learnings | Drive doc: (fill in link) | `config/learnings.md` snapshot |
| Content Calendar sheet (10 tabs) | Google Sheet: (fill in link) | `sheets/content-calendar/*.csv` layouts; Config tab in `config/engine-settings.csv` |
| Buffer account | (fill in login) | named in `config/accounts.json` |
| API keys | environment / cloud env | names only, in `.env.example` |
| Kokoro voice model files (~90 MB) | downloaded at run time | **not committed** |
| Rendered reels and PDFs | Drive Renders folder | **not committed** |
| Scheduled tasks for the 4 jobs | (fill in: created? yes/no) | times in `config/schedule.json` |
