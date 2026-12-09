# AI tells

This file lists the signs that make a blog post read as machine-written, with a fix for each. Use it in the edit pass: compare the finished draft against every section below, apply the fix given for each tell you find, and leave alone anything listed under "Not tells". It covers words, phrases, sentence shapes, structure, formatting, content and tone. Rules on sentence length, hidden verbs, passive voice, buzzwords, attribution and the reverse outline live in [writing-rules.md](writing-rules.md); this file points to them instead of repeating them.

Sources: Wikipedia: Signs of AI writing (https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and the studies in reports/AI writing tells catalog.md. Last checked: 9 December 2026. Review every 3 months or when the drafting model changes.

Evidence labels used below:
- measured: peer-reviewed paper or preprint with counts
- industry study: Graphite's 2026 study (published method, no peer review)
- vendor study: detector or ad vendor figures without a full method
- editor consensus: Wikipedia editors and the open rule sets (humanizer, avoid-ai-writing, stop-slop, UNSLOP)

Model eras: "GPT-3.5/4 era" means 2023 to mid-2024 text; "2026 models" means GPT-6 Astra, Claude Opus 5/5.5 and Gemini 3.1 Pro.

## Contents

1. How to use this file
2. Hard fail (must be zero)
3. Rewrite on sight
4. Density checks
5. Content and tone tells
6. Not tells (don't "fix" these)
7. Re-scan after fixing

## 1. How to use this file

- Run this pass after the reverse outline in writing-rules.md, once the argument is settled.
- Content before lines. Check section 5 (content and tone) first. Cutting a redundant paragraph removes its line-level tells with it. Then work through sections 2, 3 and 4.
- Judge density, not single markers. One flagged word proves nothing: a classic AI-word list fired on 4.0% of human paragraphs and 3.9% of machine ones. A cluster of flagged items in one paragraph is the signal.
- Fix by rewriting to the specific fact, actor or consequence. Never swap a synonym ("pivotal" to "key", "showcasing" to "showing"): the sentence shape stays and so does the tell.
- Use the deletion test. Remove the flagged phrase. If the reader lost no fact, it stays deleted. If they lost one, write that fact plainly with "is" or "has" and a concrete object.
- If no fact exists, cut the sentence or mark `[NEED: what, from whom]`. Never invent a number, name or case to make a sentence concrete. A fabricated specific is worse than the vague phrase it replaced.
- Don't over-correct. No choppy fragments, no forcing every sentence into active voice, no slang or deliberate typos, no humanizer tools. See section 7.
- Count what can be counted: strings, dashes, bold, bullet share, sentence-length runs, flagged words per paragraph, "matters" frames, contrast frames. Count with a script or search, not by impression. Models grade their own text poorly (0.46 precision finding problem spans, against 0.57 agreement between human experts).
- The drafting model is Claude, so check hardest for its 2026 habits: "matters" frames, evaluative adjectives ("dependable", "steady"), "looking ahead", "rather than simply" and helpfulness closers.
- A person does the final read. Flag anything you were unsure about for them.

## 2. Hard fail (must be zero)

Search the draft for every item. Any hit blocks delivery until fixed. Evidence for this group: near-certain signs of pasted chatbot output (editor consensus, current).

| Tell | Search for | Fix |
|---|---|---|
| Chatbot leftovers | "Certainly!", "Great question", "I hope this helps", "Let me know if", "Would you like", "Certainly! Here's", "As an AI language model", "As of my last knowledge update" | Delete the wrapper, keep any content inside it. Source or cut any claim the cutoff line was hedging. |
| Citation artifacts | `oaicite`, `contentReference`, `turn0`, `utm_source=chatgpt.com`, `utm_source=copilot.com`, `referrer=grok.com`, any `utm_source=` on an outbound link, "↩" | Strip the artifact. Strip tracking parameters from the URL. Re-check the claim the link supports. |
| Placeholders | `[Your`, `[Insert`, `INSERT_`, `PASTE_`, `XX-XX`, "2025-XX-XX", `example.com/`, "source1" | Fill with a real, opened source, or delete. The only allowed brackets are `[NEED: ...]` and `[DIAGRAM: ...]` from writing-rules.md. |
| Markdown residue | Literal `**`, `##`, `---` or stray backticks where the output is rendered text; code fences around prose | Remove the characters; use the target format's own styling. |
| Links that don't load | Every outbound link | Open each one. Cut any 404, 403, bot wall, or page that does not contain the claim. (Measured: 55% of GPT-3.5 and 18% of GPT-4 citations were fabricated.) |
| Numbers or quotes without a source | Every figure, percentage, quote and named case | Attribute per writing-rules.md, or cut, or mark `[NEED]`. |
| Invented specifics | Customer names, test results, dates, prices, quotes no source supports | Cut, or turn into a `[NEED]` question for the expert. Rewording a fake statistic only makes it harder to catch. |

## 3. Rewrite on sight

Each of these is a formula. Rewrite the sentence whenever it appears, unless the "keep when" condition holds.

### Importance flags (2026 models, strongest in Claude and Astra)

- Pattern: "this matters", "why X matters", "matters because", "the distinction matters", "it's important to note", "it's worth noting", "crucial to note".
- Evidence: industry study. "matters because" at 357 times the human rate (Astra), "this matters" 116 times and "why _ matters" 92 times (Opus 5.5). "distinction matters" never appeared in the human corpus.
- Fix: state the fact or consequence and let it carry the weight.
- Before: "This distinction matters: per-seat pricing punishes growth." After: "Per-seat pricing raises your bill every time you hire a technician."
- Keep when: almost never. At most one "matters" frame per post, and only if the reason follows in the same sentence.

### Corrective contrasts (2026 models, the strongest syntax tell)

- Pattern: "X is not simply Y", "rather than merely", "is not just a X, it is a Y", "not X, but Y". Also the variants: split ("This does not mean X. It means Y."), countdown ("It's not the price. It's not the features. It's the trust."), "Not because X. Because Y.", "stops being X and starts being Y", clipped tail ("..., no guessing"), hedged ("should be treated as X rather than as Y").
- Evidence: industry study. "the _ is not simply" 576 times human (Astra), "rather than merely" 160 times (Opus 5), "is not just a _ it is" 153 times (Gemini 3.1).
- Fix: delete the negative half and state Y.
- Before: "Treat onboarding as a relationship, not a checklist." After: "Call each new client in week two and ask what is still broken."
- Before: "The options come from the selected item, no guessing." After: "The options come from the selected item, so the user does not have to guess."
- Keep when: it corrects a belief the reader actually holds, or the dismissed option is a real alternative with a reason ("Use a queue rather than polling, because polling misses events under load"). Limit: one per post.

### Tradeoff-free promises (2026 models)

- Pattern: "without sacrificing", "without losing", "without compromising", "without requiring" followed by an abstract noun.
- Evidence: industry study, 2.6 to 70 times human across Astra, Opus 5 and Gemini 3.1.
- Fix: say what is kept and how, with a number if a source gives one.
- Before: "Scale your helpdesk without sacrificing quality." After: "Two technicians now cover 600 seats, and first-response time held at 15 minutes." (Only with a source for both figures.)
- Keep when: the object is concrete ("without downtime", "without data loss").

### Stock openers (GPT-3.5/4 era, still widely recognised)

- Pattern: "In today's fast-paced world", "In an era where", "In this article, we'll explore", "Let's dive in", "Imagine a world where", "Whether you're X or Y".
- Evidence: vendor study, 11 to 35 times human.
- Fix: start with the point, the news or the reader's problem. Pick the one audience the post serves.
- Before: "Whether you're a solo MSP or a 200-seat enterprise, automation can transform your workflow." After: "If you run an MSP with fewer than ten technicians, scripted onboarding saves you the most time."
- Keep when: the piece gives each named audience different advice.

### Forward-looking and helpfulness closers (rising in Claude)

- Pattern: "Looking ahead, the...", "what comes next", "The future looks bright", "Only time will tell", "Ultimately, this...", "In conclusion", "can help you", "makes it easier".
- Evidence: industry study. "looking ahead the" 33 to 40 times human, "ultimately this" 78 times (Gemini). "In conclusion" is fading (GPT-3.5/4 era).
- Fix: end on the last concrete fact, a specific next step, or a sourced prediction someone could check later.
- Keep when: it is a real next step the reader can take.

### Inflated significance and participle tails (all eras, measured)

- Pattern: "stands as a testament", "plays a pivotal role", "marks a shift", "evolving landscape", "setting the stage", "reflects broader trends"; or a sentence ending in ", highlighting/underscoring/showcasing/reflecting its..." with an abstract object (commitment, importance, legacy, significance).
- Evidence: measured. Instruction-tuned models use participial clauses 2 to 5 times as often as humans (GPT-4o 5.3 times).
- Fix: delete the clause and end on the last concrete fact. Swapping "showcasing" for "showing" fixes nothing.
- Before: "The city opened a second rail line in 2019, highlighting its commitment to sustainable growth." After: "The city opened a second rail line in 2019."
- Before: "The platform adds automated patching, underscoring its focus on MSP efficiency." After: "The platform now patches endpoints automatically, so technicians stop scheduling patch windows by hand."
- Keep when: the tail states a concrete consequence ("The patch fixes the race, ensuring two workers never claim the same job"), or a source documents the wider claim.

### Vague attribution and vague connection

- Pattern: "experts say", "studies show", "industry reports", "analysts agree"; "associated with", "linked to", "in connection with" where a precise relationship exists.
- Evidence: editor consensus. Vague attribution is older; vague connection language is among the most common current signs (October 2026).
- Fix: name the source, test and result per writing-rules.md. Name the relationship: "X replaced Y", "X runs on Y", "X sells to Y". Never invent a source.
- Keep when: a named source follows at once. "Linked to" stays for correlations, per writing-rules.md.

### Copula avoidance

- Pattern: "serves as", "stands as", "functions as", "represents", "boasts", "features", "offers" where "is" or "has" fits.
- Evidence: measured on a regex count, about 8 times human in GPT-4o, only 1.5 to 1.8 times in Llama. Common in human corporate copy too.
- Fix: use "is" or "has".
- Before: "Gallery 825 serves as LAAA's exhibition space for contemporary art. The gallery features four separate spaces and boasts over 3,000 square feet." After: "Gallery 825 is LAAA's exhibition space for contemporary art. It has four separate spaces and over 3,000 square feet."
- Keep when: it names a real role ("serves as chair") or "features" is a noun.

### Throat-clearing, staged run-ups and colon reveals

- Pattern: "Here's the thing:", "The truth is", "It turns out", "Let me be clear", "Honestly,", "Look,", "The kicker:", "The message was clear:".
- Evidence: editor consensus.
- Fix: delete the announcement and state the point.
- Before: "Here's the thing: building products is hard." After: "Building products is hard."
- Keep when: quoted speech.

### Rhetorical questions answered at once

- Pattern: "The result? A 40% drop.", "So why should you care?", stacked questions, "What if I told you...".
- Evidence: editor consensus.
- Fix: make it a direct statement.
- Before: "The result? A 40% drop in tickets." After: "Tickets fell 40% in the first quarter."
- Keep when: FAQ headings, interviews, dialogue. Limit: one per section, never answered in the next word.

### Meta-commentary

- Pattern: "In this section, we'll...", "Let me walk you through", "The table below compares...", "Let's take a closer look".
- Evidence: editor consensus, current.
- Fix: describe the subject itself.
- Before: "Let's dive into how caching works in Next.js. Here's what you need to know." After: "Next.js caches data at several layers, including request memoization, the data cache and the router cache."
- Keep when: the reader cannot otherwise tell how to use a table or tool.

### Hedge stacks and source hedges

- Pattern: "could potentially", "may eventually", "may provide", "details are not widely documented", "based on available information".
- Evidence: industry study (Astra uses hedging "may" 3 times as often as GPT-4.1); source hedges among the most common current signs (editor consensus).
- Fix: a source hedge usually marks a missing source. Find one or cut the claim. Then hedge once, where the evidence really is uncertain, and say what is uncertain.
- Keep when: real uncertainty, stated with its condition.

### False breadth, false agency, staccato punchlines

| Pattern | Fix | Before / after |
|---|---|---|
| False breadth: "from small businesses to global enterprises" | Name the audience or range the post serves, from real data | "From small businesses to global enterprises, companies rely on endpoint management." / "Most of our customers manage between 50 and 2,000 endpoints." (real data only) |
| False agency: "the market rewards", "a complaint becomes a fix" | Name the person who acted | Keep conventional "the data shows" |
| Staccato fragments: "No aesthetic prior. No nostalgia.", "every. single. day.", "That's it. That's the tradeoff." | Merge into one specific claim | "It had no preference for symmetry. No aesthetic prior. No nostalgia for human taste." / "It had no preference for symmetry or for designs that look human-made." |
| Synonym cycling: "developers... engineers... practitioners... builders" for one group | Pick the clearest term and repeat it | "The RMM agent... the endpoint client... the monitoring daemon..." / "the agent... the agent... the agent" |

Evidence for this table: editor consensus.

## 4. Density checks

These patterns are fine in small amounts. Count them, then act at the threshold. The thresholds are rule-set defaults taken from the open rule sets, not measured cut-offs. Adjust them when a human editor's changes show they are off.

| Check | Threshold | Fix |
|---|---|---|
| Flagged vocabulary (both lists below) | 2 or more in one paragraph: rewrite the paragraph | Name the thing the word gestures at, or delete the clause |
| Corrective contrast | 1 per post | Section 3 |
| "Matters" frames | 0-1 per post | Section 3 |
| Rule of three | Real lists only | Use the number of items the content holds |
| Rhetorical questions | 1 per section | Section 3 |
| Em dashes | 0-1 per 1,000 words | Comma, period, colon or parentheses, chosen by how the clauses relate |
| Bold | 1 per section | Keep for a key number a skimmer needs |
| Bullets | Steps, options, checklists, specs only | Arguments go in prose |
| Same-length sentence runs | 4 or more in a row within 3 words of each other | Vary what each sentence does |
| Paragraph endings on a moral or summary | No more than about a third | End on a fact, example, number or next step |

### Vocabulary: GPT-3.5/4 era (measured, now near human rates in 2026 models)

delve, underscore(s), showcase/showcasing, meticulous, intricate, tapestry, testament, realm, pivotal, boasts, garner, interplay, landscape, crucial.

- Evidence: measured. In 2024 abstracts "delves" ran 28 times its expected frequency, "underscores" 13.8, "showcasing" 10.7. 2026 models rarely use them, but readers still read them as AI: 31% of expert explanations for wrongly flagging a human article cited words like "delve" and "crucial".
- The "-ing" and "-s" forms carry more signal than the base form ("leveraging" 3.1 against "leverage" 1.2).
- Fix: "testament to" becomes "shows" plus the evidence; "landscape" becomes the named market; "the intricacies of X" becomes the specific complexity.
- Keep when: literal or precise use ("underscore" in typography).

### Vocabulary: 2026 models (industry study)

- Evaluative adjectives: dependable, practical, meaningful, steady, thoughtful, deliberate, measured, profound, immense. Rates by model: Astra "dependable" 59 times human and "practical" 26 times; Opus 5.5 "dependable" 23 times and "steady" 11 times; Gemini "profound" 25 times.
- Intensifiers: incredibly, remarkably, truly, genuinely, deeply, fundamentally, "single most", "arguably the most", "every single". Gemini: "incredibly" 18 times, "remarkably" 19 times.
- Stock transitions: "Additionally,", "Furthermore, the", "another dimension", "adds another layer", "together these".
- Fix for adjectives: replace the rating with the measurement. "Dependable" becomes uptime, failure rate or years in service; "practical" becomes cost, time or number of steps; "steady" becomes the rate or range.
- Fix for intensifiers: delete; if the claim needs strength, add evidence.
- Fix for transitions: restructure so the link is obvious, or use "and", "also", "but".
- Keep when: the adjective is the precise word and a fact follows; the adverb changes the meaning; a transition is occasional.
- Buzzwords and promotional words (leverage, seamless, robust, nestled, vibrant, renowned): covered by writing-rules.md.

### Contrast framing and rule of three

- Contrast: see section 3. Count every "not X, but Y", "rather than", "instead of" frame. More than one in the post that fails the keep test: rewrite.
- Rule of three (editor consensus; one narrow count found the "colon into three short items" shape at 1.6 to 2.2 times human). Check every list of three adjectives, nouns or clauses.
- Before: "Our platform is fast, flexible, and future-proof." After: "Scripts deploy to 2,000 endpoints in under a minute." (Only if true and sourced.)
- Before: "The event features keynote sessions, panel discussions, and networking opportunities. Attendees can expect innovation, inspiration, and industry insights." After: "The event includes talks and panels, with time for informal networking between sessions."
- Never add or drop an item to hit or avoid three.

### Dashes

- Evidence: the em dash was a GPT-3.5/4 era tell. 2026 models have nearly dropped it (Opus 5.5 uses 99% fewer than Opus 5), and Wikipedia now files it as historical. Readers in marketing channels still read heavy dash use as AI.
- Fix: "The new policy, announced without warning, affects thousands of workers." Use a period, colon, parentheses or two sentences, chosen by the relationship between the clauses. Never add dashes in a rewrite.
- Don't swap every dash for a colon: that creates colon reveals.

### Bold and bullets

- Evidence: measured. Models default to headers, bullets and bold even when not asked. A "write in prose" instruction removes most of it, so the leftovers need counting.
- Bold: one key stat or term per section at most. No bold for tone, whole sentences or several per paragraph.
- Bold-label bullets ("**Scalability:** ...") stacked down the page: remove the labels or convert to prose. Keep when bullets are two or more sentences each and parallel.
- Bullets where an argument belongs (causes, trade-offs chopped into fragments; five or more bare noun phrases; nested bullets): rewrite as prose, because "because", "so" and "but" carry the reasoning.
- Keep bullets for the TL;DR and lists that writing-rules.md asks for, steps, options, checklists and specs.

### Uniform sentence and paragraph length

- Evidence: measured. Sentence-length variation was 0.40 to 0.44 for 2024 models against 0.65 for human text, in all six registers tested. LLM text stays more regular than human text even when imitating a style.
- Check: 4 or more consecutive sentences within 3 words of each other; a paragraph where every sentence shares one subject-verb skeleton; every paragraph 3 to 4 sentences.
- Fix: vary what each sentence does: a short claim, then a longer sentence carrying the evidence, cause and consequence. Sentence length limits are in writing-rules.md.
- Before: "Patch management is important for MSPs. It reduces security risk for clients. It also saves technician time. Automation makes the process easier. Many tools now support it." After: "Unpatched endpoints caused most of the breaches our clients reported last year. Automating patch approval took that work off our technicians' calendars, and the Tuesday-night patch window, which used to eat four hours a week, now runs unattended." (Specifics only if sourced.)
- Don't chop sentences into fragments to raise variation.

### Participle tails and nominalizations

- Participle tails: see section 3. Count all ", [verb]-ing ..." sentence endings; flag any whose object is abstract.
- Nominalizations (measured, 2.1 times human in GPT-4o): covered by the hidden-verbs rule in writing-rules.md.

### Structure and formatting

| Tell | Check | Fix | Keep when |
|---|---|---|---|
| Title Case headings | Any heading in Title Case | Sentence case, per writing-rules.md | Never on this site |
| Stock and decorative headings | "Why X matters", "Best practices", "Conclusion", "Final thoughts", "Future outlook", "Challenges", "X and Y" pairs, emoji or arrows | Name the section's claim or task (headings from the brief stay as briefed) | The brief set the wording |
| Intro restates the title | First sentence after the H1 or TL;DR paraphrases the headline | Delete it; open with the answer | Never |
| Recap endings | "In conclusion", "Wrapping up", a closing section that repeats the body | End on the last useful content or a next step; writing-rules.md already bans end summaries | The ending adds something new |
| Every section ends on a moral | One-line wrap at the end of each section or paragraph ("Let that sink in.", "Overall, ...") | Cut the line or end on a fact | The closing sentence adds a new fact |
| Same section skeleton | Every H2 runs definition, "why it matters", bullets, one-line wrap | Vary the shape by content; merge thin sections | Reference posts with a deliberate template |
| Formula challenges section | "Despite its..., X faces several challenges..." plus an upbeat close | Name the specific limit and who it affects, inside the section where it applies | Specific, sourced obstacles |
| Reshuffle test fails | Paragraphs could swap order without breaking the piece | It is a list, not an argument: add the links between points or make it a list | Genuine lists |

Evidence for this table: editor consensus, current.

## 5. Content and tone tells

These outweigh phrasing. In the best reader study, relevance, information density and tone were the strongest predictors of a "slop" label (measured). Professional editors spent 18% of their edits on redundant exposition in LLM drafts (measured).

### Fix by cutting

| Tell | What it looks like | Fix |
|---|---|---|
| Redundancy | A paragraph or sentence says what the previous one said; explains what the reader can infer | Delete the restatement |
| Off-topic background | History or context the reader did not come for | Test against the brief's reader question; delete |
| Low density | Long sentences with no fact, number, name or step | Cut the padding. If nothing remains, cut the paragraph or mark `[NEED]` |
| Promotional tone | "the leading", "end-to-end"; lists of awards or outlets that don't change the reader's decision | Replace the claim with a checkable fact; cut prestige lists. Adjectives fade in 2026 models, but promotion survives in which facts get chosen. |
| Sycophancy and canned reassurance | Praising the reader or the question; canned reassurance; repeated praise | Delete (named as a 2026 frontier-model habit across eight developer families) |
| Condescension | "simply", "just", "easy", "obviously" | Covered by writing-rules.md. Style preference, not AI evidence. |
| Editorializing | Interpretive flourishes ("not a mirror but a portal"), dramatic labels ("surgical teardown") | Say what happened in plain terms |

### Needs real input (mark `[NEED]`)

These can't be fixed by editing alone. Ask for SME notes, data or a real case. Never fill the gap with invented detail.

| Tell | Test | Fix |
|---|---|---|
| Generic advice | Swap test: replace the company or product name with a competitor's. If the sentence still holds, it's generic. | Replace with a detail from source notes, or `[NEED: specific example from SME]` |
| Hypothetical examples | "Imagine a mid-size MSP..." | Use a real case. If none exists, keep it short and label it as illustrative. |
| No position | The post never says what the reader should do | State the recommendation near the top. If the brief gives no verdict, `[NEED: position from owner]` |
| Reflexive balance | Symmetric pros and cons with no verdict; objections raised and left unanswered | Say which option wins and for whom; answer the strongest objection (raising objections without refuting them persuades less than a one-sided message, measured) |
| Homogenized angle | The post says what every ranking post says | `[NEED: first-hand data, test or opinion]`; the angle comes from the brief, not the model |

## 6. Not tells (don't "fix" these)

Changing these makes the text worse or pushes it toward a different model profile.

| Item | Why it stays |
|---|---|
| Perfect grammar, formal register, "bland" prose, mixed registers | Wikipedia lists them as ineffective indicators |
| Transition words alone; "moreover", "furthermore" | Not over-used in 2024 abstracts ("moreover" ratio 0.88, "furthermore" 1.13). Only "Additionally," and stacked transitions in a cluster count. |
| Oxford comma | No source treats it as a tell |
| Curly quotes | Editors auto-format them. A mix of curly and straight quotes in one document signals pasted text: make them consistent. |
| An em dash on its own | An audit found the dash check fired on 13.5% of human paragraphs and 1.3% of machine ones. Only the density limit in section 4 applies. |
| Hyphenated compounds after the noun ("well-documented") | Weak alone; editors auto-format |
| Agentless passives | GPT-4o uses them at about half the human rate. Forcing active voice everywhere moves text toward the model. Follow the passive rule in writing-rules.md. |
| Repeating the same technical term | Models vary words more than humans do. Repetition of the right term is the safer default. |
| Same-opener runs, short contrasts like "The tool died; the data didn't." | GPT-4o produced these less often than humans; not a general tell |
| "The data shows" | Conventional phrasing, fine |
| "Rather than" with a stated reason | A real alternative, not a corrective frame |
| Parentheses, first person, concrete time words ("last year"), plain verbs like "says" | Human markers in the studies. Keep them. (Exclamation marks are also human markers, but writing-rules.md bans them.) |
| One flagged word in a 1,000-word post | Normal in human text; only clusters count |

## 7. Re-scan after fixing

Fixes create their own tells. After the edit pass, search again for:

- Fragments and staccato rhythm, the "humanizer voice" that replaces generic phrasing with clipped bits.
- Colon reveals created by swapping dashes for colons.
- Paragraphs with only commas and periods, after every dash and semicolon was stripped. Keep a semicolon where two clauses belong together and parentheses for real asides.
- Stranded contrasts left after cutting half of a "not X, but Y".
- New synonyms introduced by swaps.
- Forced casualness: slang, jokes or typos added to sound human. Expert readers still caught casualised text by majority vote.
- Any number, name or case added during the fix that has no source. Cut it or mark `[NEED]`.

Then run the hard-fail search in section 2 once more. Fixing surface markers alone hides a draft without fixing its sourcing, so the fact check in writing-rules.md still applies.
