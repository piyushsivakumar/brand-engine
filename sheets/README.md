# sheets/ — sheet layouts

`content-calendar/` holds one CSV per tab of the **Content Calendar** Google Sheet (the engine's working database). Each file is the real header row plus **3 invented sample rows** (year 2030, example.com links) so you can see the shape. No real data is in this repo.

To build a fresh sheet: create a Google Sheet, add one tab per CSV with the same name, paste the header row, freeze row 1. Delete the sample rows.

| Tab | Written by | What one row is |
|---|---|---|
| Config | owner | one setting (key, value, note). The brand's real values are in `config/engine-settings.csv` |
| Pipeline | Producer, Publisher, Analyst | one post, from plan to published |
| Ideas | any job, owner | one content idea |
| Metrics | Analyst | one post's stats on one platform |
| Tests | Analyst | one A/B test |
| Patterns | Producer / Strategist research | one outside post worth learning from |
| Levels | Analyst | one series or workstream and its automation level (L0 to L3) |
| Owner queue | any job | one thing the owner has to do |
| Run log | every job | one job run |
| Incidents | any job, owner | one strike, takedown, fact error or QA miss |
