> v0 draft: content quality system not yet proven; update from arrow-brand-engine once approved.

# Job: ANALYST (weekly)

Model: mid-size. Read `rules.md` first.

1. Check `Config!PAUSE_ALL`. Stop if TRUE.
2. Pull last week's post stats from Buffer (and Instagram Insights if available) into **Metrics**, one row per post per platform. Fill `published_at` in Pipeline.
3. Pull enquiries (quote requests, bookings, sign-ups) that came from social out of the brand's lead tracker (read-only; see `config/accounts.json`).
4. Compare series, hook types, lengths and posting times. Label each finding.
5. Rewrite **Learnings**: max 15 rules, each with evidence from at least 3 posts per arm; drop the weakest to add a 16th.
6. Propose one test in **Tests**.
7. Update **Levels** (weeks at level, approved-unedited %), applying the up/down rules.
8. Send the owner a 5-line summary: 3 numbers that matter, what won, what changes next week.
9. Run log row + HANDOFF.
