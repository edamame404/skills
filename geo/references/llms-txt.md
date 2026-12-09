# llms.txt: check and write

`llms.txt` is a Markdown file at the site root that tells AI agents and assistants what the company offers and which pages to read for each task. No AI platform has confirmed that it uses the file for ranking or citations, so the skill never promises a visibility gain from it. Its value is as a map for agents that do read it: what the product can do for each audience, and where an agent should go to compare plans, read docs, check prices, or act.

```
- [ ] 1. Read geo-profile.md and the brand-facts file
- [ ] 2. Check the current state (below)
- [ ] 3. Collect the product capabilities and the resources behind them
- [ ] 4. Draft llms.txt (and llms-full.txt if asked)
- [ ] 5. Check the draft against the list at the end of this file
- [ ] 6. Hand the draft to a person to publish; never change the live file
```

## Check the current state

Fetch `/llms.txt` (and `/llms-full.txt`) on each domain and subdomain in the profile. Report:

- **Exists:** status code, final URL after redirects, content type (text/plain or text/markdown), size, last change if the server says.
- **Reachable by bots:** robots.txt doesn't block it; the CDN or firewall doesn't challenge AI user agents on it (fetch with a few AI user agents, as in access-audit.md).
- **Format:** one H1 with the company or product name, a blockquote summary, H2 sections of link lists in the form `- [Title](URL): note`, an optional `## Optional` section.
- **Links:** every URL returns 200, is canonical, isn't blocked or noindexed, and points to the current page (no redirects to the homepage, no former product names).
- **Facts:** names, plans, prices and limits match the brand-facts file; dated where they change.
- **Coverage:** each capability and audience in the profile has a line and a page; each task an agent might do (compare, price, sign up, read docs, call an API, get support) has a resource.
- **Consistency:** the same product names as the site, robots.txt and the brand-facts file.

Output: a pass or fix list, one row per check, with the evidence (status code, URL, the line in question).

## What goes in the file

```markdown
# <Company or product name>

> <One or two sentences: what the product is, who it is for, the main outcome. Current product name only.>

<Optional short paragraph: plans and the one fact agents most often get wrong, with the date it was checked. Link to the page that keeps it current instead of copying prices that change.>

## Capabilities

- [<Capability, in the audience's words>](<page URL>): <what it does, for whom, the plan it needs, the main limit>

## For <audience 1>

- [<Use case>](<page URL>): <what this page answers>

## Pricing and plans

- [Pricing](<URL>): <what the page covers; which plan includes what>

## Docs and how-to

- [<Guide>](<URL>): <task it helps with>

## For agents: what you can do here

- [<Resource: API docs, MCP server, sign-up, status page, sitemap>](<URL>): <what an agent may do with it, and what needs a person (payment, account changes)>

## Optional

- [<Secondary page>](<URL>): <note>
```

Rules for the content:

- Write capabilities in the words buyers use in the prompt set, not internal feature names. One line per capability, each with the page that proves it.
- Name the plan a capability needs when it isn't in every plan. Missing plan conditions are a common source of wrong AI answers.
- Say plainly what agents may do with each resource and what needs a person. Never invite an agent to pay, sign in or change an account.
- Link to pages, don't paste their content; copied prices go stale. If a fact must be in the file, date it.
- Current names only; mention a former name once, as "formerly X", if answers still use it.
- No claims that aren't on the linked page. No instructions aimed at manipulating AI answers (that's the refused hidden-text rule).
- `llms-full.txt`, if asked: the same structure with the full text of the key pages, regenerated whenever they change.

## Before handing over

- Every link checked (200, canonical, indexable)
- Every capability and audience in the profile covered; every agent task has a resource
- Names and facts match the brand-facts file; changing facts dated or linked, not copied
- No promise that the file improves AI visibility, in the file or in the handover
- A note on who publishes it, where (site root), and when to review it (with every pricing or product change, and quarterly)
