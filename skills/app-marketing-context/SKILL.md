---
name: app-marketing-context
description: Start here for any app marketing work. Interviews the user about their mobile app (what it does, who it is for, store links, competitors, goals, budget) and saves the answers to app-marketing-context.md so every other app marketing skill can read it instead of asking again. Use when the user says "set up my app", "app marketing context", "tell you about my app", or when another app marketing skill needs facts about the app and app-marketing-context.md does not exist yet.
---

# App Marketing Context

> **Helper script:** `scripts/store.py` is inside this skill's own folder, not the user's project. Run it by its full path: find this skill's folder (often `.claude/skills/app-marketing-context/`, `.agents/skills/app-marketing-context/` or the same under your home folder) and run `python3 <that folder>/scripts/store.py ...`. The script works for App Store data; for Google Play it reads the listing only. On Windows the command is `python` or `py` instead of `python3`. If the script fails or the store changed its page, ask the user to paste the data instead and carry on. Save every output file in the user's project folder (where they opened the agent), never inside the skill folder. Count characters with `store.py count "<text>"`, never by eye.

Every other skill in this pack works better when it knows the app. This skill collects that once and saves it to a file.

## When to run
- The user asks to set up, or describes their app for the first time.
- Another skill needs app facts and there is no `app-marketing-context.md` in the current folder.
- The user says something changed (new feature, new price, new market). Update the file, don't start over.

## Step 1: Get the store link first
Ask for the App Store and/or Google Play link. With a link you can fill half the file yourself:

```bash
python3 scripts/store.py app "<store link>"
```

If the script is not available, fetch `https://itunes.apple.com/lookup?id=<id>&country=us` for iOS, or open the Google Play page for Android.

From the result, fill in title, category, rating, rating count, price, last update and description. Do not ask the user for things the store already told you.

## Step 2: Ask only what the store cannot tell you
Ask these in one message, numbered, so the user can answer quickly. Accept short answers.

1. In one sentence, what does the app do for the person using it?
2. Who is it for? (Be specific: "busy parents who want to cook at home", not "everyone".)
3. What do people use instead today? (Another app, a spreadsheet, pen and paper, nothing.)
4. Name 2 to 5 competitor apps, or say "not sure" and you will find them.
5. How does it make money? (Free, paid, subscription with a free trial, ads.) Price?
6. Which countries matter most?
7. Roughly how many downloads a month today? ("Not sure" is fine.)
8. What is the goal for the next 90 days? (More downloads, more trials, more paying users, better rating.)
9. Monthly marketing budget, if any? ($0 is a real answer: most of this pack is free.)
10. Anything you've already tried that worked or flopped?

If the user says "not sure" to competitors, run:
```bash
python3 scripts/store.py search "<the main thing the app does>"
```
and pick the 3 to 5 closest apps.

## Step 3: Write the file
Save `app-marketing-context.md` in the current folder with this structure:

```markdown
# App Marketing Context
_Last updated: <date>_

## The app
- Name:
- App Store:
- Google Play:
- Category:
- One-liner (what it does for the user):
- Price / model:
- Rating: <x> from <n> ratings (as of <date>)

## The user
- Who it's for:
- The problem they have:
- What they use today instead:
- Words they use (from reviews or the user):

## Competitors
| App | Store link | Rating | What they do better | Where we win |

## Goals
- 90-day goal:
- Markets:
- Downloads/month now:
- Budget/month:

## History
- Worked:
- Didn't work:
```

## Step 4: Confirm
Show the user a 5-line summary of the file and ask: "Anything wrong or missing?" Fix it, then tell them which skill to run next. Usually that is `aso-audit`.

## Rules
- Never invent numbers. If you don't know, write "unknown".
- Keep the user's own words for the problem and audience. They are better than marketing words.
- This file is for the user's own use. Don't put passwords, API keys or customer data in it.
