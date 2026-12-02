---
name: app-store-keywords
description: App Store and Google Play keyword research for ASO. Finds the words people actually type, checks where the app ranks today and where competitors rank, then writes the title, subtitle, 100-character keyword field and Play short description. Saves a keyword tracker the user can recheck monthly. Use when the user says "app store keywords", "ASO keywords", "keyword research for my app", "what keywords should my app rank for", "app keyword field", "track my app rankings" or "why doesn't my app show up in search".
---

# App Store Keywords

> **Helper script:** `scripts/store.py` is inside this skill's own folder, not the user's project. Run it by its full path: find this skill's folder (often `.claude/skills/app-store-keywords/`, `.agents/skills/app-store-keywords/` or the same under your home folder) and run `python3 <that folder>/scripts/store.py ...`. The script works for App Store data; for Google Play it reads the listing only. On Windows the command is `python` or `py` instead of `python3`. If the script fails or the store changed its page, ask the user to paste the data instead and carry on. Save every output file in the user's project folder (where they opened the agent), never inside the skill folder. Count characters with `store.py count "<text>"`, never by eye.

Find keywords that real people search, that the app can actually win, and put them in the right fields.

## Before you start
- Read `app-marketing-context.md` if it exists. You need: what the app does, who it's for, competitors, main country.
- Get the App Store id (from the link: the number after `id`).

## Step 1: Build a long list (aim for 60 to 100 phrases)
Collect from five places:

1. **What the app does**, in plain words: "habit tracker", "daily planner", "water reminder".
2. **Autocomplete** (what people type):
   ```bash
   python3 scripts/store.py suggest "<seed phrase>"
   ```
   Run it for 5 to 10 seeds. It already drops obvious junk; also drop anything that isn't someone looking for an app. Autocomplete shows people type a phrase, not how many: treat it as a yes/no signal.
3. **Competitor titles and subtitles**: run `python3 scripts/store.py search "<seed>"` and read the top 10 titles. Words that repeat in the top 10 are words Apple rewards.
4. **Reviews**: `python3 scripts/store.py reviews "<link>"` on the app and on 2 competitors. Note the words users use for the problem ("I keep forgetting to drink water").
5. **The user**: ask, "What would you type if you were looking for an app like yours?"

## Step 2: Score each phrase
For each phrase, check who ranks:
```bash
python3 scripts/store.py search "<phrase>" --limit 10
python3 scripts/store.py rank <app id> "<phrase 1>" "<phrase 2>" ...
```

Rate each phrase 1 to 5 on three things and write them in a table:

| Phrase | Relevance (does the app do exactly this?) | Demand (shows in autocomplete, many apps target it) | Winnable (top 10 has apps with under ~5,000 ratings, or weak titles) | Our rank now |

- **Relevance 5** = the app is exactly this. Below 3 = drop it, even if it's popular.
- **Demand**: autocomplete hits + how many big apps chase it. You don't have exact search volume; say so. If the user has an Apple Ads account (free to open), the search popularity bar (1 to 5) in its keyword tool is the best free signal: ask them to check your top phrases.
- **Winnable**: if every top-10 app has 100k+ ratings, a small app won't rank. Long phrases ("habit tracker for adhd") are easier.

Priority = Relevance × Winnable, then Demand breaks ties.

## Step 3: Place the words
Read the limits in `references/store-limits.md`.

**App Store:**
- **Title (30)**: Brand + the single best phrase. `Brand: Best Phrase`.
- **Subtitle (30)**: The benefit, carrying 2 or 3 more keywords.
- **Keyword field (100)**: every other good single word. Commas, no spaces. No word from the title or subtitle. Singular only. No "app". No competitor names.
  Apple combines words across all three fields, so `habit,tracker` + `routine` can rank for "habit routine tracker".

**Google Play:**
- **Title (30)**: same idea as Apple.
- **Short description (80)**: benefit + 2 keywords, reads like a sentence.
- **Full description**: use the top 5 phrases naturally 3 to 5 times each, mostly in the first and last paragraphs. Never a block of keywords.

Give 2 versions of each field and show character counts.

## Step 4: Save a tracker
Write `keyword-tracker.csv` (opens in Google Sheets or Excel):
```
date,keyword,relevance,demand,winnable,rank,field,notes
```
Tell the user: "Rerun this skill monthly and say 'update my keyword tracker'. Keep a keyword at least 4 weeks before judging it."

## Output
1. The scored keyword table (top 30).
2. Ready-to-paste fields with character counts.
3. 3 phrases to target next month once the first set ranks.

## Rules
- Never claim exact search volumes. The free data gives direction, not numbers.
- Rankings from `store.py rank` are approximate. Say so once.
- Change keywords in one update, then wait 2 to 4 weeks. Changing every week makes it impossible to tell what worked.
