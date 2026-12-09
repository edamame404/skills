# Personal Claude skills

Skills I wrote for my own use. Flamingo's skills stay in the company marketplace (flamingo-stack/claude-skills) and are not copied here.

| Skill | What it does |
|---|---|
| `seo` | Keyword research, briefs and content audits. Calls `geo` for AI input on blog briefs. |
| `geo` | AI search visibility: prompt tracking on ChatGPT, AI Overviews, AI Mode and other engines, AI crawler access, llms.txt, source maps, brand accuracy, blog post checks for `blog-writer`. |
| `roy` | Negotiation and pushback: a leverage read first, then message drafts and call notes. Includes Austrian and EU consumer rights and a Kahneman reference. |

## Install

Claude Code loads skills from `~/.claude/skills`. Each folder there is a symlink to this repo:

```bash
ln -s ~/src/skills/roy ~/.claude/skills/roy
```

Edits made through Claude Code land in this working tree. Commit and push from here.
