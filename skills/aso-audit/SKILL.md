---
name: aso-audit
description: App Store Optimization (ASO) audit for any iOS or Android app. Scores the store listing out of 100 (title, subtitle, keywords, description, screenshots, ratings, freshness), compares it to competitors and returns the 5 fixes that will lift downloads most, with rewritten copy ready to paste. Use when the user shares an App Store or Google Play link, or says "ASO audit", "audit my app listing", "app store optimization", "why aren't people downloading my app", "improve my store page" or "review my app listing".
---

# ASO Audit

> **Helper script:** `scripts/store.py` is inside this skill's own folder, not the user's project. Run it by its full path: find this skill's folder (often `.claude/skills/aso-audit/`, `.agents/skills/aso-audit/` or the same under your home folder) and run `python3 <that folder>/scripts/store.py ...`. The script works for App Store data; for Google Play it reads the listing only. On Windows the command is `python` or `py` instead of `python3`. If the script fails or the store changed its page, ask the user to paste the data instead and carry on. Save every output file in the user's project folder (where they opened the agent), never inside the skill folder. Count characters with `store.py count "<text>"`, never by eye.

Score an app's store page the way a downloader sees it, then hand back fixes the user can paste in today.

## Before you start
1. If `app-marketing-context.md` exists, read it.
2. Get the store link. If there is none, ask for it.
3. Pull the listing:
   ```bash
   python3 scripts/store.py app "<link>"
   python3 scripts/store.py reviews "<link>"        # App Store only
   ```
   Without the script: `https://itunes.apple.com/lookup?id=<id>&country=us` (iOS) or open the Google Play page.
4. Apple's API does not return the **subtitle** or the **keyword field**. Ask the user to paste both (App Store Connect > your app > the current version page, under "App Information" for the subtitle and the version page for Keywords), or read the subtitle off the store page. Say so if you are scoring without them.
5. Pull 3 competitors (from the context file, or `python3 scripts/store.py search "<main use case>"`) and look them up too.

## The scorecard (100 points)
Read `references/store-limits.md` for every character limit before you score.

| Area | Points | Full marks when |
|---|---|---|
| Title | 15 | Brand + the #1 keyword, uses most of the 30 characters, reads naturally |
| Subtitle (iOS) / Short description (Play) | 10 | Says the benefit in plain words, adds keywords not already in the title |
| Keyword field (iOS) | 10 | Close to 100 characters, commas no spaces, no words repeated from title/subtitle, singular forms |
| Description | 10 | First 3 lines sell the outcome (that's all people see before "more"); on Play, keywords appear naturally 3 to 5 times |
| Screenshots | 20 | First 2 shots say the main benefit in big words; every shot has a caption; shows the app, not stock photos; all slots used |
| App preview video | 5 | Exists, first 3 seconds show the app doing the main thing |
| Ratings | 15 | 4.5+ and enough volume vs competitors; current-version rating is not much lower than all-time |
| Freshness | 5 | Updated in the last 30 days, release notes say what changed for the user |
| Localization | 5 | Listing translated for the top markets in the context file |
| Icon | 5 | Simple, readable at small size, stands out next to the competitors' icons |

Score honestly. A typical small-team app lands 45 to 65.

The script can't see screenshot captions, the icon's look or whether there's a preview video. If you can view images, open `screenshot_urls` and `icon` and judge them. If not, ask the user, or mark those rows **"not checked"** and leave them out of the total (say the score is out of the points you could check).

## Output
Write this to `aso-audit-<app>-<date>.md` and show it in chat:

1. **Score: X/100** with one line on the biggest problem.
2. **Scorecard table**: area, score, what's wrong in one sentence.
3. **Top 5 fixes, ordered by impact on downloads.** For each:
   - What to change
   - Why (with the competitor or review that proves it)
   - **Ready-to-paste copy** when it's a text fix, with the character count, e.g. `Habit Tracker: Daily Routine (28/30)`
4. **Competitor snapshot**: for each competitor, title, rating, rating count, and one thing they do better.
5. **What reviews say**: 3 things users love (use in screenshots) and 3 complaints (fix in the app or answer in replies).

## Rules for the rewrite
- Never go over a character limit. Count every time. Show the count.
- Apple: words in the title, subtitle and keyword field all count for search. Don't repeat a word across them.
- Apple: never use competitor or trademarked names or prices in title/subtitle/keywords (Apple's guidelines ban them). Avoid "free", "best" and "#1" too: Apple often rejects them and they rarely help.
- Google Play: no keyword field. Play reads the title, short and full description. Keywords must appear naturally, never stuffed.
- Google Play: no "best", "#1", "free", "top" or emojis in the title.
- Write like the user's reviewers talk. Their words are what people type into search.
- Don't promise rankings or download numbers. Say what will most likely help and why.

## Next step
Suggest `app-store-keywords` for a full keyword plan or `app-store-screenshots` if screenshots scored under 12.
