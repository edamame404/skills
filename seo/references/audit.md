# Audit rules

Covers content audits (decay, refresh, merge, prune), cannibalization, ranking-drop diagnosis, technical health, and measuring changes. Output: a short, ranked queue of decisions. Each finding records issue, evidence, impact, fix, priority, confidence and tag.

## Contents
- Decisions
- Decay
- Cannibalization
- Ranking and traffic drops
- Technical health
- Measuring changes
- Working rules

## Decisions

In order of preference:

| Decision | When |
|---|---|
| Keep | The page works, or it has a non-SEO purpose |
| Update | The page has traffic, rankings or links and shows decay |
| Merge (+301) | It overlaps in intent with a better page: merge into the stronger page and 301 the weaker |
| Redirect | It has no traffic but has referring domains: 301 to the closest match |
| Remove (410/404, or noindex if users still need it) | Nothing above applies. Deleting is a last resort |

- Wait if the page is under ~6 months old or was significantly updated in the last ~6 months (heuristic): it may not have settled.
- Keep pages with a non-SEO purpose (legal, navigation, paid landing, sales). For B2B, check deal or CRM influence before cutting "low-value" pages.
- Refresh when the core is sound but dated. Rewrite when it was built around a keyword with no reader value or predates a positioning change. Either way, keep the URL.
- Never promise a site-wide lift from pruning.
- Any decision of refresh, rewrite or merge goes back to research for a new brief.

## Decay

Run `scripts/decay.py` on a page × month export.

- Compare two complete calendar months of clicks. Flag pages with more than 10 clicks in the prior month and a drop of more than 20% (heuristic). Sort by clicks lost, not percent, so small pages don't crowd the top.
- Confirmation signals: more than 20% loss over 90 days; more than 5 positions lost; CTR falling while impressions hold; 6+ months without new referring domains. One signal = investigate; two = prioritize.
- Separate fixable decay from falling demand: check year-over-year impressions or Google Trends. Editing can't fix a shrinking topic.

## Cannibalization

Run `scripts/cannibalization.py` on 3–6 months of query × page data.

It is a problem only when the split visibly hurts.

- **Flag when:** two or more URLs split traffic roughly evenly; a page sinks after a competing page launches; URLs swap places in positions 20–50 and never reach the top 10. The script flags queries where each URL holds at least 15% of impressions (an unsourced heuristic).
- **Don't flag:** pages serving different intents (how-to vs product page); one URL in the top 3 taking most clicks; branded or navigational queries.
- **Fix:** two pages in the top 5 → leave them. Two weak pages → merge into the stronger. The "wrong" page ranks → improve the intended page. Other fixes: differentiate the angle, canonicalize variants, re-point internal anchors.

## Ranking and traffic drops

Triage in this order, because the early causes are the cheapest to rule out:
1. Data artifacts (tracking, Search Console reporting changes, filters).
2. Seasonality and demand.
3. Indexing.
4. Algorithm update timing.
5. SERP feature changes (AI Overview, AI Mode).
6. Competitor gains or decay.
7. Cannibalization.

After a core update: wait at least a full week after it finishes, compare equal periods, and analyze Web, Images, Video and News separately. A small drop (e.g. position 2→4) needs no drastic action; a large one (e.g. 4→29) calls for a site-wide helpful-content review. Recovery can take months.

Impressions up, CTR down, position stable = likely an AI Overview taking clicks, not decay. CTR benchmarks from before 2024 are obsolete.

Striking distance (positions ~4–20 with meaningful impressions, where the page is the intended target) is industry convention, not a Google definition.

## Technical health

- URL Inspection per priority URL: is it indexed? Does Google's chosen canonical match the declared one? When was the last crawl?
- robots.txt controls crawling, not indexing. A noindex on a blocked page is never seen.
- Sitemaps list only 200-status canonical URLs with accurate `lastmod`. Google ignores `priority` and `changefreq`.
- Core Web Vitals at the 75th percentile of field data: LCP ≤2.5 s, INP <200 ms, CLS <0.1. Treat them as a tie-breaker; Google publishes no ranking weight.
- On JavaScript sites, compare raw and rendered HTML. Never report "no schema" from a plain fetch: it can't see JSON-LD added by JavaScript. Use a browser or the Rich Results Test.
- Every important page has at least one internal link; find orphans.
- Disavow only for a real or likely manual action.
- Fixes go to a developer task (see Handoffs in SKILL.md).

## Measuring changes

- Never sum page-level impressions to get a site total: the chart aggregates by property, page tables by page.
- Anonymized queries count in totals but vanish when filtered, so filtered rows never add up to the total.
- GA4 counts AI Overview and AI Mode clicks as Organic Search. GA4's AI-assistant channel isn't retroactive and undercounts (see references/sources.md).

Protocol:
1. Log the change (date, URL, what changed, baseline).
2. Confirm recrawl.
3. Wait 2–4 weeks (longer for quality changes).
4. Compare equal windows with the same weekdays, plus year over year.
5. Compare against similar unchanged pages.
6. Check for overlapping Google updates.
7. Split by brand/non-brand, device and country.

Label before/after results "directional". A real split test needs hundreds of same-template pages and ~30k organic sessions a month (SearchPilot's guidance). For business impact, measure influence on qualified opportunity, not closed-won; treat cookie-based numbers as a floor (Ercule).

## Working rules

- Work in batches and log every change.
- Each finding records: issue, evidence (with origin labels), impact, fix, priority, confidence, tag. Use [../assets/decision-queue-template.md](../assets/decision-queue-template.md).
