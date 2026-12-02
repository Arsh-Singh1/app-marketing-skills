---
name: app-review-replies
description: Reads an app's App Store and Google Play reviews, sorts them into what users love, bugs, feature requests and churn reasons, and drafts a short, human reply to each one ready to paste into App Store Connect or Play Console. Also writes a monthly review summary for the team. Use when the user says "reply to app reviews", "respond to reviews", "review responses", "analyze my app reviews", "what are users saying", "bad reviews" or "improve my app rating".
---

# App Review Replies

> **Helper script:** `scripts/store.py` is inside this skill's own folder, not the user's project. Run it by its full path: find this skill's folder (often `.claude/skills/app-review-replies/`, `.agents/skills/app-review-replies/` or the same under your home folder) and run `python3 <that folder>/scripts/store.py ...`. The script works for App Store data; for Google Play it reads the listing only. On Windows the command is `python` or `py` instead of `python3`. If the script fails or the store changed its page, ask the user to paste the data instead and carry on. Save every output file in the user's project folder (where they opened the agent), never inside the skill folder. Count characters with `store.py count "<text>"`, never by eye.

Replies change ratings: people who get a helpful answer often update their stars. The reviews themselves are also free product research.

## Get the reviews
In order of preference:
1. The user exports or pastes them (App Store Connect > Ratings and Reviews, or Play Console > Ratings and reviews). This gets all of them.
2. Free public sample (App Store, about 10 most helpful):
   ```bash
   python3 scripts/store.py reviews "<app store link>"
   ```
3. For Google Play, ask the user to paste them. Play Console can also download reviews as a CSV.

Read `app-marketing-context.md` if it exists, so replies use the right app name and features.

## Step 1: Sort every review
Label each one:
- **Love**: what they like, in their words. Gold for screenshots and ads.
- **Bug**: something broken. Note device or version if given.
- **Request**: a feature they want.
- **Confused**: they didn't find something the app already does. This is an onboarding problem.
- **Price**: complaining about cost or the paywall.
- **Angry/churned**: left or about to.
- **Spam/off-topic**: no reply needed.

## Step 2: Draft replies
Skip reviews older than about 12 months unless the user asks: a reply years later reads oddly. Still use them in the Step 3 summary.

Rules for every reply:
- Under 350 characters when possible. App Store allows up to 5,970; Play allows 350. Write for Play's limit and you're safe for both.
- Use their words back to them. Show you read it.
- One specific next step: "Update to version 3.2, it's fixed", "Tap Settings > Backup", "Email us at <support email>". Never invent an email or a fix. Leave `<support email>` or `[fix status?]` for the user to fill.
- Don't argue. Don't blame the user. Don't copy-paste the same reply to many people.
- Don't offer money, gifts or rewards for changing a rating. Both stores ban it.
- Thank 5-star reviews briefly. One line, and mention the thing they liked.
- Never say a bug is fixed unless the user confirms it is.

Format:
```
⭐⭐ "Keeps logging me out" (2026-05-04)
Label: Bug
Reply (212 chars): Sorry about that, ... 
Needs from you: is the logout fix in the next release?
```

## Step 3: Summary for the team
At the end, write:
- Counts per label.
- Top 3 bugs and top 3 requests, ranked by how many people mention them.
- 5 quotes to use in marketing (with the user's OK, and only if the reviewer isn't named).
- One "confused" pattern to fix in onboarding.

Save as `review-report-<date>.md`.

## Ask for reviews the right way (tell the user)
- Use the built-in prompts only: `SKStoreReviewController` / `RequestReviewAction` (iOS) and the In-App Review API (Android). Custom popups that ask "Do you like us?" first and send only happy users to the store break Apple's rules.
- Ask after a win (finished a workout, saved money, completed a lesson), not on first launch.
- iOS shows the prompt at most 3 times a year per user, so pick the moment carefully.
