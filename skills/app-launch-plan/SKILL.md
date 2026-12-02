---
name: app-launch-plan
description: Builds a day-by-day launch plan for a new mobile app or a big update, from 4 weeks before launch to 4 weeks after. Covers store listing, pre-orders, waitlist, Product Hunt, Reddit, social posts, press, Apple and Google featuring requests, and what to measure. Saves it as a checklist the user can follow or import to Google Sheets. Use when the user says "app launch plan", "launch my app", "app launch checklist", "how to launch an app", "Product Hunt launch for my app", "get featured on the App Store" or "launching a big update".
---

# App Launch Plan

A launch is a spike of attention. The job is to have everything ready so the spike turns into ratings, reviews and ranking that last after it.

## Before you start
Read `app-marketing-context.md` if it exists. Ask anything missing:
1. Launch date (or "as soon as possible").
2. New app or big update?
3. iOS, Android or both?
4. What's ready: listing, screenshots, website, waitlist, social accounts?
5. Who already knows about it? (Email list size, followers, communities they're in.)
6. Budget: $0, small (<$500), or more.
7. Are you a solo founder or is there a team?

## Build the plan
Write `launch-plan.md` and a `launch-checklist.csv` (`week,day,task,owner,done`) with these phases. Cut anything that doesn't fit the user's budget or audience, and say why.

### 4 weeks before
- Store listing finished: run `aso-audit` and `app-store-screenshots` on it before launch, not after.
- iOS: set up **pre-order** (up to 180 days before release) so day-one downloads stack. Android: **pre-registration**.
- Simple landing page with store badges and a waitlist (a Google Form + Google Sheet is enough).
- Request featuring: Apple's "Getting featured" nomination form in App Store Connect, and Google Play's Console "Featuring" options. For Apple, submit as early as you can: Apple recommends up to 3 months ahead for the widest consideration, and late nominations may not be considered. Explain what's new and who it's for.
- Pick 3 to 5 communities where the users already are (subreddits, Discord servers, Facebook groups, forums). Read their self-promo rules now. Start being helpful there today, not on launch day.
- **Google Play, new personal developer accounts:** Google requires a closed test with at least 12 testers for 14 days in a row before you can publish to production. Start this 3+ weeks before launch or the date slips.
- Line up 20 to 50 beta users (TestFlight / Play internal testing) who will leave honest reviews on day one.

### 1 week before
- Write all launch posts now: one per community, Product Hunt, X/Threads, LinkedIn, Instagram/TikTok short video, email to the waitlist.
- Each post tells the story (why you built it), not a feature list. One clear link.
- Product Hunt: schedule for 12:01 a.m. Pacific, Tuesday to Thursday. Prepare the gallery (use the screenshots), a maker comment, and tell supporters to come on the day (never ask for upvotes directly; PH penalises it).
- Prepare an In-App Event (iOS) or LiveOps/Promotional content (Play) for launch week if the app qualifies.
- Press: list 10 writers who covered similar apps in the last 6 months. Send a short, personal pitch with a link to a press kit (icon, screenshots, 2-line description, founder photo).

### Launch day
- Ship. Check the store pages are live in every country you chose.
- Send the email, post in each community (spread across the day), post on Product Hunt.
- Reply to every comment within the hour.
- Ask beta users and friends to download and leave an honest review. Never offer anything for a review.

### Weeks 1 to 4 after
- Reply to every store review (`app-review-replies`).
- Ship a quick update in week 2 with fixes from feedback. Fresh updates and good release notes help.
- Post what you learned: "We launched X, here's what happened" posts do well on Reddit, Indie Hackers, LinkedIn.
- Measure weekly, then decide what to double down on.

## What to measure
| Number | Where | Why |
|---|---|---|
| Downloads per day | App Store Connect / Play Console | Did the spike happen? |
| Store page conversion (impressions to downloads) | App Analytics / Play Console | Is the page doing its job? Compare with your category's average in App Analytics benchmarks; if you're below it, fix the page before buying traffic |
| Day-1 and day-7 retention | Same | Is the app good enough to keep people? |
| Ratings count and average | Store | Reviews from launch week carry for months |
| Where downloads came from | Campaign links (App Store Connect campaign tokens, Play's UTM-tagged referrer links) | Which channel to repeat |

Give the user campaign-tracked links for each channel so they know what worked.

## Rules
- Don't buy reviews, downloads or upvotes. Stores and Product Hunt catch it and punish the app.
- Don't post the same text in every community. Each gets its own version.
- A small launch that hits 3 communities well beats a big launch that spams 20.
