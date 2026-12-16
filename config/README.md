# config/ — everything specific to one client

The engine code (`engine/`) and job prompts (`prompts/`) are generic. Everything that makes this *one client's* engine lives here. **Every value in this folder is a placeholder or invented sample.** For a new client, replace each file as described below.

| File | What it holds | What a new client fills in |
|---|---|---|
| `brand.json` | Name, website, tagline, colours, font, logo, voice, video sizes. Read by the renderer. | Name, website, tagline, default CTA, 4 hex colours, pexels user agent. Keep sizes unless a platform changes. |
| `accounts.json` | Social channels, Buffer account, Drive file IDs, owner, time zone. No keys. | Owner, time zone, Buffer login, handles/page IDs, the 7 Drive IDs (after creating the docs and sheet). |
| `schedule.json` | When each job runs and on which model. | Time zone, run times, models. |
| `engine-settings.csv` | Copy of the Content Calendar sheet's **Config** tab (PAUSE_ALL, budget, posts per week, targets). | Posts per week, website, Buffer account, time zone; leave the targets until week 5. |
| `brand-bible.md` | Who we are, audience, Approved Facts, Never list, voice, look, hashtags. **v0 draft.** | Everything. Facts come from the client, never invented. Only the owner approves changes. |
| `format-and-hook-library.md` | Reel series, LinkedIn formats, hook bank, quality checklist. | Series and formats for the client's niche; start hooks as ASSUMPTION. |
| `learnings.md` | What the brand's own numbers have proven (max 15 rules). | Leave nearly empty; the Analyst fills it from week 5. |
| `assets/logo.png` | Placeholder logo. | The client's transparent PNG logo. |
| `assets/fonts/` | Plus Jakarta Sans (SIL Open Font License, see `OFL.txt`). | Optional: swap font and update `brand.json`. |
| `docs/` | Inventory checklist; architecture flowchart. | Fill in the inventory as you set up. |
| `specs/` | Example content specs (one reel, one carousel). | Nothing: the Producer job writes new ones. Delete the examples once real ones exist. |
| `captions/` | Example captions per week. | Nothing: the Producer job writes them. |

The Drive docs and the sheet are the live source of truth. The `.md` and `.csv` copies here are snapshots for portability; if they disagree, Drive wins.

Use another folder with `BRAND_CONFIG_DIR=path/to/config` (see `.env.example`).
