# Access audit

Checks that AI crawlers and agents can reach and read the site. Run it first for a new company and after any robots.txt, CDN, firewall or rendering change.

```
- [ ] 1. Read geo-profile.md (domains, AI bot policy)
- [ ] 2. robots.txt by bot class
- [ ] 3. CDN, firewall and bot protection
- [ ] 4. Server HTML
- [ ] 5. Snippet controls and the Search Console AI control
- [ ] 6. Bing indexing
- [ ] 7. llms.txt state (llms-txt.md, "Check the current state")
- [ ] 8. Pass or fix list; indexing and rendering fixes go to the seo skill
```

## Rules

1. **Get retrieved first.** Keep target pages indexed and snippet-eligible. Never block Googlebot to stay out of AI Overviews; AI Overviews and AI Mode use the Search index. Don't opt out in the Search Console AI control unless the business decides to.
2. **Treat bot classes separately.** Each platform has a search crawler (OAI-SearchBot, PerplexityBot, Claude-SearchBot, Bingbot), a training crawler (GPTBot, ClaudeBot, Google-Extended, CCBot) and user-triggered fetchers (ChatGPT-User, Perplexity-User, Claude-User). Allow the search crawlers. Opting out of training is a separate business decision, recorded in the profile. User-triggered fetchers may ignore robots.txt. Blocking a training crawler does not remove the company from answers.
3. **Check the CDN, firewall and bot protection.** Fetch key pages with each search crawler's user agent and confirm a 200 with the real page, not a challenge. Where the tools allow, check the bot's requests in logs, verified by its published IP ranges. Check again after every CDN or security change.
4. **Key text in the server HTML.** Product names, capabilities, prices and plan limits should be in the HTML the server returns, not only after JavaScript runs; most AI crawlers don't render JavaScript.
5. **Keep Bing current.** Submit changes with IndexNow and keep sitemap `lastmod` accurate. Copilot uses Bing; ChatGPT search draws on it too.
6. **Snippet controls.** `nosnippet`, `max-snippet` and `data-nosnippet` also limit what AI features can quote. Flag any on target pages.

## Output

A table: check, status (pass, fix, unknown), evidence (status code, user agent, URL, line), owner. "Unknown" when the data isn't connected; say which source would show it.
