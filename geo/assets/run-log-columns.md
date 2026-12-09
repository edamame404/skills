# Run log: columns and raw answer layout

## run-log.csv, one row per run

| Column | What goes in it |
|---|---|
| run_id | `<engine>-p<prompt>-r<run>`, e.g. `aimode-p5-r3` |
| date, time | When the run was made, with time zone |
| engine | Engine, account state, mode, model label shown |
| prompt_no, run_no | Which prompt, which run |
| searched_web | "yes" when the engine showed sources, else "no" |
| ai_overview_shown | Google AI Overviews only: "yes" or "no"; empty for other engines |
| brands_in_order | Brands named in the answer text, in order of first mention, as the answer writes them |
| company_position | e.g. "3 of 5", or "not named" |
| recommended | "top pick" (named first or called the best choice for what was asked), "one of several" (listed with no warning), "with a caveat" (listed with a warning, or limited to a narrow use), "absent" |
| recommended_for | What the answer says the company is best for, in its words |
| product_name_used | Exactly how the answer names the product, including former names |
| claims | What the answer says about the company (features, prices, limits), separated by "; " |
| wrong_or_outdated | Anything that doesn't match the brand-facts file, else "none seen" |
| own_domain_cited | "yes" if a company URL is among the sources |
| cited_domains | All source domains, separated by "; " |
| raw_file | `raw/<run_id>.txt` |
| notes | Who is the top pick, and anything notable: features credited to competitors only, price warnings, former names, popups |

"Named" means in the answer text. A source link alone does not count.

## raw/<run_id>.txt

```
Run: <run_id>
Date: <YYYY-MM-DD>, <HH:MM> <time zone>
Engine: <engine, site, signed in or out, mode, model label>, new chat, no follow-up
Location: <place or gl/hl>. Prompt in <language>.
Searched the web: <yes (k sources listed) | no sources shown>
AI Overview shown: <yes | no | n/a>
Chat URL: <if the engine gives one>

PROMPT
<prompt>

ANSWER
<full answer text, verbatim; keep its structure; mark which sources sit next to which statements, in [square brackets]>

FOLLOW-UP SUGGESTIONS SHOWN (not clicked)
<list>

SOURCES
1. <site>: <title> (<date if shown>) <url>
```

Screenshots: `shots/<run_id>-1`, `-2` … in reading order, and `shots/<run_id>-sources`.
