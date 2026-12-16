> v0 draft: content quality system not yet proven; update from arrow-brand-engine once approved.

# Shared rules (every job reads this first)

## What to read
Read only: your own job prompt, this file, and the brand's 4 source files listed in `config/accounts.json` → `drive`:
1. Brand Bible (who we are, Approved Facts, Never list, voice, look)
2. Format and Hook Library (series, formats, hooks, quality checklist)
3. Learnings (max 15 proven rules)
4. Content Calendar sheet (tabs: Config, Pipeline, Ideas, Metrics, Tests, Patterns, Levels, Owner queue, Run log, Incidents; layouts in `sheets/`)

The Drive copies are the source of truth. The snapshots in `config/` are for portability only.

## Order of authority
1. The Brand Bible's "Never" list
2. The owner's current message
3. The Brand Bible
4. Everything else (this repo, the other files)

## Labels
Every claim in research, plans and notes is tagged:
- **FACT**: cited, or from our own data.
- **ASSUMPTION**: chosen without proof; has a test.
- **UNVERIFIED**: unknown; nothing may rely on it.

Posts may only contain the Brand Bible's **Approved Facts**. Never an ASSUMPTION or UNVERIFIED claim.

## Safety switches
- Check `Config!PAUSE_ALL` first. If TRUE, write one Run log row saying so and stop.
- Every run writes one **Run log** row and ends with a **HANDOFF**: decisions, files changed, owner actions, automation opportunities, next task.
- Same problem fails twice: write an ESCALATE note (for a stronger model) and stop.
- No paid spend without the owner's approval. Monthly cap: `Config!MONTHLY_BUDGET_USD`.
- API keys live only in the environment (`.env.example` lists them). Never put a key in Drive, the sheet, a prompt or a commit.
- Publish only through Buffer's official API. Browser use is read-only.

## Automation levels (per series, sheet tab "Levels")
- L0: Claude assists, owner does the step.
- L1: Claude does it, owner approves each item.
- L2: owner sees a sample.
- L3: owner sees the weekly summary only.

Up one level after 4 straight weeks with at least 90% approved unedited and no incidents. Down one level after any strike, takedown, fact error or QA miss (log it in Incidents).

## Testing
One variable per test; at least 3 posts per arm; logged in Tests. Followers never see the same post twice: variants run as Instagram Trial Reels, on different platforms, or 3 weeks apart with a new hook. Top `Config!TOP_PERCENT` by 3-day views: make more like them and re-cut with a new hook after 3 weeks. A format that misses target 3 times is dropped.

## KPIs
Weeks 1 to `Config!BASELINE_WEEKS` set baselines. After that, target = rolling 4-week median × `Config!TARGET_MULTIPLIER`. Two weeks below target on a KPI triggers a Strategist review. KPIs: views, average watch %, shares and saves per 1,000 views, profile visits, link clicks, enquiries from social.
