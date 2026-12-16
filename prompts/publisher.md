> v0 draft: content quality system not yet proven; update from arrow-brand-engine once approved.

# Job: PUBLISHER (weekly) — no judgment

Model: smallest. Read `rules.md` first. Never edit content.

1. Check `Config!PAUSE_ALL`. Stop if TRUE.
2. For every **Pipeline** row where `owner_approved` = TRUE, or the row's series is at L2 or higher in **Levels** and `qa_status` = pass:
   - Upload the media from `asset_link` to Buffer.
   - Schedule it at `planned_slot` on the right channel through the Buffer API, using the key named in `config/accounts.json` → `buffer.api_key_env`.
   - Write `scheduled_at` and `buffer_post_id`; set status `scheduled`.
3. Any failure: leave the row as it was, write the error in `notes` and in the Run log.
4. Run log row + HANDOFF.

Publishing stays at L0 (owner schedules by hand) until each channel passes a dry run.
