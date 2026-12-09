# Personal Claude skills

Skills I wrote for my own use, all in one repo. Company-configured versions stay in the company marketplace (flamingo-stack/claude-skills) and are not copied here.

| Skill | What it does |
|---|---|
| `seo` | Keyword research, briefs and content audits for any company's site. Asks `geo` for AI input on blog briefs. |
| `blog-writer` | Writes a blog post from an approved `seo` brief and saves it as a Google Doc. Asks `geo` for a post check before the Doc. |
| `geo` | AI search visibility: prompt tracking on ChatGPT, AI Overviews, AI Mode and other engines, AI crawler access, llms.txt, source maps, brand accuracy, post checks for `blog-writer`. |
| `roy` | Negotiation and pushback: a leverage read first, then message drafts and call notes. Includes Austrian and EU consumer rights and a Kahneman reference. |

How the content skills connect: `seo` writes the brief with `geo`'s AI input, `blog-writer` writes the post, and `geo` checks the post before it goes to the Google Doc. Fixes that change the outline go back to `seo`.

## Install

Claude Code loads skills from `~/.claude/skills`. Each folder there is a symlink to this repo:

```bash
ln -s ~/src/skills/geo ~/.claude/skills/geo
```

Edits made through Claude Code land in this working tree. Commit and push from here.
