---
name: app-competitor-analysis
description: Compares a mobile app with its top competitors on the App Store and Google Play (store listings, keywords, screenshots, ratings, pricing, update speed and what their users love and hate in reviews). Ends with where the app can win and a 30-day action list. Use when the user says "app competitor analysis", "analyze my competitors' apps", "compare my app", "competitor ASO", "who are my app's competitors", "app market research" or shares several app links.
---

# App Competitor Analysis

> **Helper script:** `scripts/store.py` is inside this skill's own folder, not the user's project. Run it by its full path: find this skill's folder (often `.claude/skills/app-competitor-analysis/`, `.agents/skills/app-competitor-analysis/` or the same under your home folder) and run `python3 <that folder>/scripts/store.py ...`. The script works for App Store data; for Google Play it reads the listing only. On Windows the command is `python` or `py` instead of `python3`. If the script fails or the store changed its page, ask the user to paste the data instead and carry on. Save every output file in the user's project folder (where they opened the agent), never inside the skill folder. Count characters with `store.py count "<text>"`, never by eye.

Find the gaps the competitors leave open, using only public store data.

## Before you start
- Read `app-marketing-context.md`.
- Competitors: from the file, or find them:
  ```bash
  python3 scripts/store.py search "<main use case>" --limit 15
  ```
  Pick 3 to 5: the market leader, 1 or 2 apps the same size as the user's, and 1 rising new app (recent first release, fast-growing ratings).

## Step 1: Pull everything
For the user's app and each competitor:
```bash
python3 scripts/store.py app "<link or id>"
python3 scripts/store.py reviews "<link or id>"
```
Then check 5 core keywords for all of them:
```bash
python3 scripts/store.py rank <app id> "<kw1>" "<kw2>" "<kw3>" "<kw4>" "<kw5>"
```

## Step 2: Compare
Build these tables:

**Listing**
| App | Title | Rating | # ratings | Price model | Last update | Screenshots | Languages |

**Keywords**
| Keyword | Us | Comp A | Comp B | Comp C |
(rank in each, "-" if not in top 200)

**Positioning**: for each app, in one line: who they say it's for, and the main promise (from title, subtitle, first screenshot).

**Reviews**: for each competitor, top 3 things users love and top 3 complaints. The complaints are the user's opportunity.

**Pricing**: free tier, trial length, monthly/yearly price. Check the store's in-app purchase list on the page.

## Step 3: Find where to win
Answer plainly:
1. What do all competitors do the same way? (The "boring middle": copying it won't stand out.)
2. Which complaint shows up across 2+ competitors that the user's app already solves? That's the headline for screenshots and ads.
3. Which keywords are relevant but weakly held (top apps have few ratings or poor titles)?
4. Is there an audience nobody speaks to directly ("for students", "for ADHD", "for couples")?
5. What does the leader do well that the user should copy now?

## Output
Save `competitor-analysis-<date>.md`:
1. One-paragraph summary: where the app stands.
2. The tables above.
3. **Where we win**: 3 bullets.
4. **30-day actions**: 5 tasks, each tied to a finding (e.g., "Add 'offline' to subtitle: 2 of 3 competitors get 1-star reviews for needing internet").

## Rules
- Public data only. Don't create accounts on competitor apps or scrape anything behind a login.
- Never state a competitor's downloads or revenue as fact. Free data can't see them. If the user has a paid tool, they can add those numbers.
- Quote reviews accurately. Don't invent them.
