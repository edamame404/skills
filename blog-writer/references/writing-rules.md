# Writing rules

How the post is written. The brief decides what the post covers; these rules decide how. The voice guide in `writing-profile.md` overrides the style rules here.

## Contents
- Structure
- Links, video and diagrams
- Sentences and paragraphs
- Evidence and argument
- Edit passes: reverse outline and AI tells
- Post checklist (run before delivering)

## Structure

- Follow the brief's outline in order. Don't add, drop or merge sections. A missing section goes back to the seo skill.
- Use the title, H1, meta description and slug exactly as briefed.
- No intro. Start with the TL;DR, written as bullet points, not a paragraph.
- The main claim or answer belongs in the first one to three sentences, following the inverted pyramid: conclusion, then support, then background. This holds for the post and for every section.
- H2s use the brief's wording exactly. Right after each question H2, a 40-60-word answer.
- When a section has several items, put a list or table right after its answer. Comparisons get a real table. On roundups, the full table goes at the top.
- Long bullets become walls of text. Keep each bullet under 15 words, and a list to 7 bullets at most.
- Sentence case for the H1, H2s, H3s and every other heading.
- The product section, FAQ and call to action go where the brief places them, with the disclosure line from the profile when the post mentions the company's own product.
- The call to action is "Learn more", linking to the product or service page in the profile, unless the brief or the article specifies another. Don't sell a free trial in the post.
- Skip end-of-article summaries.
- No word-count target: length follows what the topic needs. No keyword-density target.

## Links, video and diagrams

- Use every outbound link in the brief, with the right `rel`. At most one link per paragraph.
- Open every outbound link before delivery and drop anything that doesn't load (404, 403 or a bot check).
- For a claim about a vendor, link that vendor's own page (nofollow). G2 and Capterra scores go in as plain text with a date.
- Internal links use the full address with www (`https://www.example.com/blog/slug`), never a bare path.
- Find one or more relevant YouTube videos to insert. First priority: videos the company owns (channel in `writing-profile.md`). If none of them fits, find the best third-party video with an expert in it.
- Add 4-10 diagrams and charts. Write a spec for each (what it shows, the figures it uses, where it goes) and hand them to the design skill named in `writing-profile.md`. Without one, leave each spec as a placeholder: `[DIAGRAM: what it shows; data; alt text]`.

## Sentences and paragraphs

- Sentences should be no more than 15-20 words, with real variation in length, not a fixed size.
- One idea per paragraph. No one-line paragraphs that only restate the point; a one-liner is fine when it carries something new.
- After a paragraph, add something that helps the reader take in what they just read: an image, a video, a quote or a table.
- Use passive voice only when the actor is unknown. Flag passive when a known actor matters, especially for responsibility.
- Restore hidden verbs. "We conduct an analysis of the data" becomes "We analyze data"; "I'm responsible for management of SEO" becomes "I manage SEO"; "This leads to a reduction in repeat tickets" becomes "This reduces repeat tickets". Spot nouns ending in -ment, -tion, -sion or -ance, and a weak verb doing the work (achieve, effect, give, have, make, reach, take, conduct, perform).
- Unpack labels and expert ideas into what actually happens. Describe what a thing does before giving its name or acronym. Follow every abstract claim with a concrete instance within a sentence or two. Treat product nicknames and in-house terms as labels to unpack.
- Avoid buzzwords, hype, exclamation marks and condescending words like "simply", "easy" and "actually". Be specific: "in our tests on 40 tenants", not "often".

## Evidence and argument

- Never invent numbers, quotes, customers or tests. Gaps are marked `[NEED: what, from whom]`.
- Attribute anything you did not gather or confirm to the originating source, in brackets (Source) or with a nofollow link. Link every statistic to the primary study, not a blog quoting it. Name who measured it, when, the sample and the method. Label vendor surveys as vendor surveys. Write "linked to", not "drives", for correlations.
- Combine numbers and stories. Don't put several data points in the same paragraph. Build stories with identifiable characters and vivid imagery. Personify systems to make them easier to learn, as Kahneman does with System 1 and System 2 in *Thinking, Fast and Slow*.
- Name the real limits of what you recommend, including the author's own product. Answer the strongest objection rather than just listing it.
- First teach the method so it works without the product. Then show concretely where the product removes a step, with a screenshot or config rather than adjectives. Don't slide into sales copy.

## Edit passes: reverse outline and AI tells

Run these after the draft is complete, before the post checklist.

**Reverse outline.** Write one sentence per paragraph that says what the paragraph does; the topic sentence can serve if it's accurate. Put those sentences in a separate list, so you read the argument without the prose. Then ask:
- Does every paragraph support the main claim?
- Is every paragraph needed, or do two say the same thing?
- Where would a reader get lost: a jump, a missing step, something in the wrong order?

Cut, merge or move what fails.

**AI tells.** Compare the draft against [ai-tells.md](ai-tells.md) and remove every AI writing sign it finds, using the fix the file gives for each one.

## Post checklist (run before delivering)

Check the post against every line. If any item fails, fix the post and run the whole checklist again. Deliver only when all items pass.

```
- [ ] Every section of the brief's outline is present, in order; title, H1, meta and slug match the brief
- [ ] No intro: the post starts with a bulleted TL;DR; each section answers in its first 1-3 sentences
- [ ] Every H2 uses the brief's wording; each question H2 has a 40-60-word answer
- [ ] Lists and tables follow the answer; comparisons are real tables; bullets under 15 words, max 7
- [ ] Headings in sentence case; no end-of-article summary
- [ ] Every briefed link used, right rel, max one per paragraph; every outbound link opened and loads
- [ ] Vendor claims link the vendor's page; G2/Capterra scores in plain text with a date; internal links use the full www address
- [ ] Video found (company's own first); 4-10 diagram and chart specs handed to the design skill or left as placeholders
- [ ] Sentences mostly 15-20 words with real variation; one idea per paragraph; no restating one-liners
- [ ] Passive only where the actor is unknown; hidden verbs restored; labels unpacked; no buzzwords, hype or "simply"
- [ ] No invented numbers, quotes, customers or tests; gaps marked [NEED]; every statistic attributed to its primary source
- [ ] Numbers paired with stories; limits named; strongest objection answered; method before product
- [ ] Reverse outline passed; draft compared against ai-tells.md and every AI tell removed
- [ ] Voice guide followed; fact-check list and link table complete
```
