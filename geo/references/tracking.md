# Visibility tracking

How to find out whether AI answers name, recommend and cite the company: in ChatGPT, Google AI Overviews, Google AI Mode, Perplexity, Gemini, Claude and Copilot. The same flow serves a one-off study, the monthly tracking and the re-measure of a change.

```
- [ ] 1. Read geo-profile.md and the brand-facts file; note the date the facts were checked
- [ ] 2. Write the prompt set and save where each wording comes from
- [ ] 3. Fix and write down the run conditions per engine
- [ ] 4. Pilot one prompt on one engine; fix the brief, then start the counted runs
- [ ] 5. Run every prompt the planned number of times; capture each run
- [ ] 6. Log one row per run; check the log against the raw answers
- [ ] 7. Write variance notes per prompt and engine
- [ ] 8. Build the summary table
- [ ] 9. Hand the findings to gap research (gap-research.md) when there is a gap to explain
- [ ] 10. Package the report and the evidence folder
```

## 1. The prompt set

- Write prompts the way buyers ask, from real sources. Give every prompt at least two sources, save a screenshot or link for each and keep an index (`prompt-sources/index.md`, with the capture date and the Google `hl`/`gl` used). Label any prompt you wrote yourself as synthetic. Sources, in order of use:
  - **AnswerThePublic:** the AI Models report (prompts people send to ChatGPT and other assistants on the topic), its People Also Ask questions, and its keyword suggestions. The AI Models report is the closest public record of how buyers word prompts; start there. Save the report link.
  - Google: People Also Ask, related searches ("People also search for"), and the questions an AI Overview asks the searcher back (for example "what will you use the site for?").
  - Community threads (Reddit, forums) where buyers ask in their own words; note the comment count.
  - The company's own FAQ, competitor FAQs and comparison pages, and review sites' comparisons.
  - Sales-call and support questions, on-site search, Search Console question queries.
- Search volumes for prompt-length wordings are small or zero. Say in the report that the prompts are representative of how people ask, not a ranking of the most-asked questions.
- Cover the buyer stages evenly: **researching** (who is out there), **comparing** (the company against a rival, price), **choosing** (fit for a specific need). A study of 6 prompts takes two per stage. Each prompt tests one thing: a persona, the category, a head-to-head, price, a feature, fit for a purchase.
- Fix the wording before the first run and keep 2-4 spares, written down, for a later round.
- Mix two kinds:
  - **Prompts that don't name the company**, where the question is whether it is named at all: the category ("best X for small businesses"), a persona with a need ("I run a small Y business, which X should I use?"), price ("cheapest X that includes Z"), a feature or use case ("I need X with online booking").
  - **Prompts that name the company**, where the question is the verdict: head-to-head ("Company vs Competitor: which is better for…?") and fit ("Is Company's X right for me if…?").
- A study starts with 5-8 prompts. Tracking grows to a locked core set of 30-50, grouped by topic, with each prompt tagged: topic, funnel stage, persona, names the company or not, source, locale. Version the set; change it only at the quarterly refresh.
- The same wording every run. Never reword mid-study.

## 2. Run conditions

Write these down before the first run, and repeat them in the header of every raw answer:

- date and time window, location (connection or Google `gl`/`hl` settings), language
- account state (signed out, signed in, plan) and mode (temporary or incognito chat, model label the engine shows)
- one new chat per run; prefer signed-out, temporary or incognito modes so the user's history and memory don't shape answers, and record when that isn't possible
- if a condition changes mid-study (a tab signs itself in, a mode changes), write down what changed and the time, label the runs before and after, and say in the report whether they are counted together

Per engine:

| Engine | How to run |
|---|---|
| ChatGPT | New chat per run; record the model label shown |
| Google AI Overviews | A normal Google search with `hl` and `gl` fixed in the URL. Overviews don't show for every query, so first log whether one appeared (`ai_overview_shown`); expand it fully before reading; log "no" and stop when there is none |
| Google AI Mode | A new AI Mode search per run, with `hl` and `gl` fixed in the URL |
| Perplexity | Incognito or a new thread per run |
| Gemini | Temporary chat; note whether it showed sources |
| Claude | Incognito chat; note whether it searched the web |
| Copilot | New conversation per run |

Run counts: 3-8 runs per prompt per engine. Default: 5 on the engines that matter most, at least 2 on the rest. Fewer than 5 is directional; say so.

## 3. Pilot run

Before the counted runs, run one prompt once on one engine with the shared brief. Check that the raw file, screenshots, sources and row come out complete, then fix the brief or the tooling. Keep the pilot in `pilot/` with its own row and don't count it.

## 4. Doing the runs

Run them with a tracker tool when one is connected (label its numbers as the tracker reports them), or manually in a browser. Manual runs can go in parallel: one agent per engine, each in its own tab, all following one shared brief ([assets/run-brief.md](assets/run-brief.md)).

Per run:

1. Start a fresh chat or search. Type the prompt exactly. Ask no follow-up, click no suggested question, open no link, submit no form in the answer.
2. Wait for the answer to finish. Read the whole text.
3. Open the sources list so all of it shows. Record every cited source: site, title, date if shown, URL.
4. Screenshot the whole answer top to bottom, and the sources list. No other chats, account details or browser-extension overlays in the shot.
5. Save the answer verbatim as `raw/<engine>-p<prompt>-r<run>.txt` with the run-conditions header (section 2), the prompt, the answer, any follow-up suggestions shown (not clicked), and the sources.
6. Write the run's row in the run log ([assets/run-log-columns.md](assets/run-log-columns.md)).

Stop and report on a login wall, captcha, rate limit, or anything asking for approval or payment. Never sign in, change settings, or work around it. Choose "reject non-essential" on cookie banners.

## 5. Checking the log

Read each row against its raw answer before counting: brand order, position, the recommendation level and the product name are where logs go wrong. Fix the row or list it under "Known issues" in the evidence README. Recount every reported number from the log before it goes into the report, and replace any earlier draft figure that the recount changes.

## 6. Variance notes (per prompt, per engine)

- In how many runs the company was named, its position each time, and the role it was given ("budget option", "best for beginners").
- Which competitors appeared in every run and which rotated; who was the top pick.
- The product name the answers used, and any former name.
- Claims made about the company, and which were wrong or outdated against the brand-facts file.
- Which source domains repeated; whether the company's own pages were cited; whether runs that cited its pages named it more often.
- Caveats attached to the company, and features credited to competitors but not to it.

## 7. Summary table

- **Prompts that don't name the company:** named x of n per engine and in total, with where it stands (first, never above third, last on the list).
- **Who is named:** count per brand across those prompts, and who is named first.
- **Prompts that name the company:** the verdict (overall pick, value pick, yes with caveats) and how many runs.
- **Own domain as a source:** runs with the company's pages among the sources, per prompt, out of the runs that showed sources.
- **Product name used:** current name, former names, no product name.

## 8. The report and the evidence folder

Keep an evidence folder: `run-log.csv`, `raw/`, `shots/`, `prompt-sources/`, `source-pages/` (screenshots, with the date, of the company's and third-party pages behind a finding, such as the plan table a price claim was checked against), `pilot/`, `summary-table.md`, and a README with the run conditions, the file naming, the columns and the known issues. Every number in a report traces to it.

The report (a deck or a document) states the method once: dates, location, language, engines, account states, run counts, and that the sample is directional. The body carries the summary table and the opportunities from gap research; raw answers and screenshots go to the appendix. Hand over the evidence folder as one archive with the report.

## Metrics for ongoing tracking

| Metric | Definition | Origin |
|---|---|---|
| Mention rate | Runs naming the company ÷ runs, per engine and topic | Observed sample |
| Citation rate | Runs citing at least one company URL ÷ runs that showed sources | Observed sample |
| Share of voice | Company mentions ÷ (company + competitor mentions) | Observed sample |
| Top-pick rate | Runs naming the company first or as the best choice ÷ runs naming it. Position in buckets (first, top 3, later), never an exact rank | Observed sample |
| Accuracy | Runs whose claims about the company match the brand-facts file ÷ runs naming it | Observed sample, reviewed by a person |
| AI Overview presence | Runs where an AI Overview showed, and where it named or cited the company | Observed sample |
| Google AI impressions and clicks | Search Console generative AI report | First-party |
| Copilot citations | Bing Webmaster Tools AI performance | First-party |
| AI referral sessions and conversions | GA4 custom AI channel | First-party |
| AI bot hits by class | Server or CDN logs: training, search and user-fetch bots, verified by published IP ranges. User-fetch hits are a proxy for live retrieval | First-party |

## Re-measure a change

1. Log every change with its date, URL and what changed.
2. Re-run the affected topics with the same prompts and conditions after 2-6 weeks (an assumption, not evidence).
3. Run unchanged topics at the same time as a comparison group.
4. Verdict: **win** only when the changed topics moved beyond their run-to-run spread and the comparison group did not; **no change**; or **inconclusive**. Never report a before-and-after without the comparison group.

## Analytics and reporting

- GA4: a custom channel for AI assistants (referrer regex for chatgpt.com, perplexity.ai, gemini.google.com, claude.ai, copilot.microsoft.com and others). AI Overview and AI Mode clicks can't be separated from organic in GA4; use the Search Console report for those.
- AI bot logs: split server or CDN log hits by bot class (training, search, user fetch), verified by IP. Note when logs aren't connected.
- Report AI referral value as measured. Expect it near organic; flag "converts 4-5x better" claims.
- Weekly: pull the tracker's numbers for the core prompt set when a tracker is connected; note big moves, don't act on one week.
- Monthly: mention rate, citation rate, share of voice, top-pick rate, accuracy, AI sessions and conversions, each with its origin and run count. Quarterly: refresh prompts, the GA4 regex and the competitor list.
- Each report ends with the blind spots from the shared rules.
