# Blog post optimization (with the seo and blog-writer skills)

Shapes a post so AI answers and agents can find, quote and cite it. It runs at two points and never writes the post.

## A. Input to the brief (the seo skill calls this)

While the seo skill writes a brief, give it:

1. **Sub-questions AI answers cover** for the target query: run the main question on Google AI Mode and ChatGPT (2 runs each is enough here; label them observed samples with the date), and list the sub-questions and comparisons the answers break it into.
2. **Pages AI cites now** for that question, and what each covers that the planned outline doesn't.
3. **The company's current standing** if the prompt set already has the question: named x of n, position, label.
4. **Facts AI gets wrong** on the topic, from the accuracy log.

The seo skill decides what goes in the outline. This input goes in the brief's SERP findings.

## B. Post check (blog-writer calls this before the Google Doc)

Check the finished post and return a list of fixes. Each fix names the section, the problem and the change. Fixes inside a section go back to blog-writer; anything that adds, removes or reorders sections goes to the seo skill as a brief change.

## Rules

1. **Answer first.** The direct answer to each H2's question is in its first one or two sentences. Each section answers one question and makes sense read alone. Chunking is not a requirement; don't split sections for it.
2. **Cover the sub-questions inside the post**, from part A. Never a separate page per variant.
3. **Name things the way answers do.** Current product names, the competitor names buyers compare with, the terms from the prompt set. Former names once, as "formerly X", where answers still use them.
4. **Specific, verifiable, sourced.** First-hand figures, named sources with dates, plan conditions stated plainly ("on the Business plan and up"). Never add statistics or quotes only for AI.
5. **Key facts in text.** Product names, prices, plan limits and comparisons appear in HTML text, not only in images or script-rendered tables.
6. **Facts match the brand-facts file.** Flag any mismatch.
7. **Never bump a date** without a real change; update facts when they change.

## Output

A table: section, rule, problem, fix, goes to (blog-writer or seo). Then one line on what the check can't see (how the post will rank or be cited).
