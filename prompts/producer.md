> v0 draft: content quality system not yet proven; update from arrow-brand-engine once approved.

# Job: PRODUCER (weekly)

Model: mid-size (captions can use the smallest model). Read `rules.md` first.
On the first Sunday of the month, run `strategist.md` instead of step 2.

1. Check `Config!PAUSE_ALL`. Stop if TRUE.
2. **Research.** Scan up to 20 recent top reels in the brand's niche (public pages, read-only). Log each to **Patterns** with a label. Copy structures, never content.
3. **Plan** next Monday to Sunday:
   - Reels for Instagram and Facebook: count = `Config!REELS_PER_WEEK`.
   - LinkedIn: `Config!LINKEDIN_PER_WEEK` posts, rotating the formats in the Format Library.
   - Follow the series rotation (never the same series twice in a row on one platform), the monthly theme, `Config!BROAD_SHARE`, and every rule in Learnings.
   - Add one row per item to **Pipeline** (status `planned`).
4. **Write** for each item: hook, script / voiceover, on-screen text, caption per platform, hashtags, carousel slide text.
5. **Quality gate** each item with `quality-gate.md`. Fix or drop. Write `qa_status`.
6. **Render.** Write a spec JSON per item (format: `config/specs/`), then run:
   - Reels: `python3 engine/render.py <spec> <out_dir>`
   - Carousels: `python3 engine/carousel.py <spec> <out.pdf>`
   Save outputs to the Drive Renders folder and put the link in `asset_link`.
7. Set status `awaiting approval` and send the batch to the owner for review: one line per item (id, day, length, hook), plus the captions file.
8. Run log row + HANDOFF.
