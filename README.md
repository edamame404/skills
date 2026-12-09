# Personal Claude skills

Skills I wrote for my own use, all in one repo. Company-configured versions stay in the company marketplace (flamingo-stack/claude-skills) and are not copied here.

| Skill | What it does |
|---|---|
| `seo` | Finds keywords worth targeting, writes the content brief and audits live pages for decay, cannibalization and traffic drops. Works from Search Console first and labels every Ahrefs or Semrush number as an estimate. |
| `blog-writer` | Turns an approved `seo` brief into a full post in the brand's voice and saves it as a Google Doc. A fact-check list comes with it, plus `[NEED]` markers wherever first-hand input is missing. |
| `geo` | Tracks brand mentions and citations in seven AI engines against named competitors, finds the sites those answers cite, and reports monthly. Also checks `seo` briefs and `blog-writer` drafts for AI answers. |

How the content skills connect: `seo` writes the brief with `geo`'s AI input, `blog-writer` writes the post, and `geo` checks the post before it goes to the Google Doc. Fixes that change the outline go back to `seo`.

## Install

Claude Code loads skills from `~/.claude/skills`. Each folder there is a symlink to this repo:

```bash
ln -s ~/src/skills/geo ~/.claude/skills/geo
```

Edits made through Claude Code land in this working tree. Commit and push from here.
