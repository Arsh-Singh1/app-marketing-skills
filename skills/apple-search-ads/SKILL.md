---
name: apple-search-ads
description: Plans, sets up and reviews Apple Ads (formerly Apple Search Ads) campaigns for an iOS app. Builds the standard 4-campaign structure (brand, competitor, category, discovery), picks keywords and match types, sets bids and budget, writes negative keywords, and reviews results to cut waste. Works from a CSV export, so no API setup is needed. Use when the user says "Apple Search Ads", "Apple Ads", "search ads for my app", "app store ads", "ASA campaign", "CPT bids" or "my Apple Ads are too expensive".
---

# Apple Search Ads (Apple Ads)

Ads at the top of App Store search. They reach people at the moment they search, which makes them the most reliable paid channel for most iOS apps.

## Before you start
Read `app-marketing-context.md`. You need: the app, price model, main country, competitors, monthly budget.

Ask:
1. Do you already run Apple Ads? If yes, export the campaign, ad group and **search terms** reports as CSV (Apple Ads > Reports) and share them. Skip to "Review".
2. What's a download or a trial worth to you? (If they don't know: price × % of downloads that pay. "Unknown" is OK, start small.)
3. Daily budget to start. $10 to $30/day is enough to learn.

Everything below needs **Apple Ads Advanced**. Apple Ads Basic has no keyword control: you only set a budget and a cost per install. Basic is fine for a first test, but switch to Advanced to use this structure.

## Setup: the 4-campaign structure
One campaign per job so you can see what works and set budgets separately.

| Campaign | Keywords | Match type | Starting bid (cost per tap) |
|---|---|---|---|
| **Brand** | Your app name and misspellings | Exact | Low. You should win these cheaply. Protects you from competitors bidding on your name |
| **Competitor** | Competitor app names | Exact | Medium. Usually lower conversion; test |
| **Category** | What the app does: "habit tracker", "budget planner" (from `app-store-keywords`) | Exact | Medium to high: these are the money keywords |
| **Discovery** | Same category seeds | Broad match + **Search Match** on | Low. Finds new search terms for you |

Rules that save money:
- Add every exact keyword from Brand, Competitor and Category as a **negative exact** in Discovery, so campaigns don't bid against each other.
- Start bids at Apple's suggested range or a bit under. Raise slowly (10 to 20% at a time).
- Countries are set per **campaign**, so run a separate campaign per country (or group of similar countries) if you advertise in more than one.
- Use a **custom product page** whose screenshots match each campaign's keywords if you have one.
- Turn on the **Apple Ads attribution** in your app or use App Store Connect's numbers. Don't judge by taps alone.

Write the setup as a table the user can follow click by click, and a `keywords.csv` they can upload: `campaign,ad_group,keyword,match_type,bid`.

## Review (weekly, once you have data)
From the search terms report:
1. **Harvest**: search terms in Discovery with 2+ installs at a good cost → add as exact in Category, and as negative in Discovery.
2. **Cut**: terms with 20+ taps and 0 installs, or that aren't relevant → negative keyword.
3. **Bid**: keywords with cost per install well under target → raise 10 to 20%. Well over target with 30+ taps → lower or pause.
4. **Check tap-through rate**: under ~5% on a relevant keyword usually means the store page or screenshots don't match the search. Fix the page (or use a custom product page), not the bid.

Output a short table: keyword, spend, installs, cost per install, action, reason.

## Rules
- Never promise a cost per install. It varies by country, category and season.
- Judge on installs and, better, trials or purchases, not taps.
- Give a keyword 7 days and at least ~50 impressions before judging it.
- The search popularity bar (1 to 5) in the Apple Ads keyword tool is the best free demand signal on iOS. Share it with `app-store-keywords`.
