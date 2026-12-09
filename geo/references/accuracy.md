# Brand accuracy check

Compares what AI answers say about the company with the brand-facts file.

```
- [ ] 1. Read the brand-facts file; confirm each fact against the live page the same day
- [ ] 2. Take the claims column of the run log (tracking.md), or run the prompts that name the company
- [ ] 3. Mark each claim: matches, wrong, outdated (true before), unverifiable
- [ ] 4. For each wrong or outdated claim, find where it comes from: the cited source, a former page, a third-party list
- [ ] 5. Error log for a person to review
```

## Rules

1. No accuracy score without a brand-facts file. Ask for it; don't build one from AI answers.
2. Check the reference facts against live pages first. Your own reference can be wrong; correct it and say so.
3. Prices change with promotions and by country. Record the price shown, the date and the location before calling an answer wrong.
4. Fix the company's own pages first, then the third-party pages AI cites (as drafts to their owners).
5. A person reviews every result an LLM judged.

## Error log

| Claim in the answer | Runs (x of n, engines) | Correct fact and its page | Likely source of the error | Fix | Owner |
|---|---|---|---|---|---|
