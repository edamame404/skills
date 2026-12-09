# Research rules

Covers keyword research, prioritization, clustering, SERP and gap analysis, and the content brief. Output: a ranked target list with an update-or-create verdict per topic, a gap analysis, and a brief.

## Contents
- Where to start
- Building the candidate list
- Intent
- Coverage check: update or create
- Scoring and ranking
- Winnability: realistic results to beat
- SERP and gap analysis
- The angle

## Where to start

Start from 5–10 strategic topics tied to the product and the buyer's problems, taken from `seo-profile.md`. Keywords come after topics, not before.

Branch on site stage:
- **New sites** (little Search Console data): long-tail, high-fit, comparison and bottom-of-funnel terms in 1–2 tight clusters.
- **Established sites:** a Search Console pass first (striking distance, decay, cannibalization), then new head terms.

## Building the candidate list

Collect in this order, because earlier sources are closer to what buyers actually type:
1. Customer and product language (sales calls, support tickets, reviews, the product's own docs).
2. The site's own Search Console queries.
3. Keyword tool expansion.
4. Competitor gaps.
5. Forums, Reddit, People Also Ask, AnswerThePublic, autocomplete.

## Intent

Classify each keyword as informational, commercial, transactional or navigational, then read the live SERP for content type, format and angle. The SERP is the evidence; the classification is shorthand for it.

Treat ranking volatility or a SERP with mixed result types as a sign the intent isn't settled. Flag it rather than forcing a format.

## Coverage check: update or create

Before recommending new content, check what the site already ranks with for the keyword in Search Console:

| Current position | Verdict |
|---|---|
| Top 3 | Maintain |
| 4–20 | Improve the existing page |
| No ranking page | Create |

`scripts/striking_distance.py` lists the 4–20 band from a Search Console export.

## Scoring and ranking

1. **Score business fit first (0–3).** 3 = the product is the answer; 0 = the product can't be mentioned. Drop 0–1 unless the keyword supports a cluster. Test: does the searcher have a problem the product solves?
2. **Use traffic potential, not one keyword's volume.** Traffic potential is what the top page gets across all its keywords. A #1 result rarely gets more than ~30% of a keyword's volume (heuristic).
3. **Don't throw out zero- or low-volume keywords with high business fit.** Tools under-report long-tail and new terms.
4. **Judge keyword difficulty against the site's own authority.** Never compare KD across vendors: each tool computes it differently.
5. **Optional scoring formula,** labelled as synthesis, not a standard: business-fit gate × traffic potential × click-resilience discount ÷ (relative difficulty + production cost). The click-resilience discount lowers keywords whose SERP answers the query without a click (AI Overview, featured answer, calculator).

## Winnability: realistic results to beat

Count the realistic results to beat in the top 10. A result counts as beatable when:
- the ranking site's DR is below ours, or
- the ranking page has fewer links pointing to it than we could realistically earn (count links to that specific page, not the whole site), or
- a big site ranks with an off-topic or outdated page, whatever its DR.

Leave Reddit, G2 and Wikipedia out of the count: they show up on almost every results page.

Rank keywords with 3 or more beatable results higher (heuristic). Never drop a keyword just because every result has a higher DR. Name the metric used (Ahrefs DR, Semrush AS and Moz DA aren't comparable); DR is a vendor metric, not a Google signal.

## SERP and gap analysis

1. Read the top results. List their subtopics and count how many cover each ("7/10 cover X"). The common core is the minimum the brief must cover.
2. Check each competitor for original data, testing or first-hand experience.
3. Find what no one covers: unanswered questions from People Also Ask, Reddit and the site's own Search Console queries; missing formats; stale data.
4. Collect the question list for the H2s: AnswerThePublic, People Also Ask, Google autocomplete, the keyword tool's question report (e.g. Ahrefs "Questions") and question queries in Search Console. Keep each question in the searcher's wording with its source; the brief's H2s come from this list (see post-requirements.md).

## The angle

Commit to one differentiation angle and name the specific proof asset (data, test, expert quote, case) that delivers it. At least one element of the post must not exist anywhere in the current SERP.

Don't call "information gain" a confirmed ranking system: it is an unconfirmed patent. Google's helpful-content questions reward originality, which is reason enough.

Then fill [../assets/brief-template.md](../assets/brief-template.md) and run the checklist in [post-requirements.md](post-requirements.md).
