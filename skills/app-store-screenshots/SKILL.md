---
name: app-store-screenshots
description: Plans and writes App Store and Google Play screenshots that convert. Reviews current screenshots against competitors, writes the caption for every slot, picks which app screen goes in each, gives exact sizes, and can build the screenshot images as HTML you export to PNG. Use when the user says "app store screenshots", "app screenshots", "screenshot captions", "redesign my store screenshots", "app preview images" or "Play Store graphics".
---

# App Store Screenshots

> **Helper script:** `scripts/store.py` is inside this skill's own folder, not the user's project. Run it by its full path: find this skill's folder (often `.claude/skills/app-store-screenshots/`, `.agents/skills/app-store-screenshots/` or the same under your home folder) and run `python3 <that folder>/scripts/store.py ...`. The script works for App Store data; for Google Play it reads the listing only. On Windows the command is `python` or `py` instead of `python3`. If the script fails or the store changed its page, ask the user to paste the data instead and carry on. Save every output file in the user's project folder (where they opened the agent), never inside the skill folder. Count characters with `store.py count "<text>"`, never by eye.

Most people decide in a few seconds, from the first 2 or 3 screenshots, without reading the description. This skill makes those count.

## Before you start
- Read `app-marketing-context.md` if it exists.
- Pull current screenshots and competitors':
  ```bash
  python3 scripts/store.py app "<link>"          # screenshot_urls
  python3 scripts/store.py search "<main use case>" --limit 5
  ```
  Open the screenshot URLs and look at them. If you can't view images, ask the user to describe or attach them.
- Ask the user for raw screen captures of the app (the actual screens). Without them you can still write the plan and captions.

## Step 1: Review what's there
For the app and 3 competitors, note per screenshot: the caption, which screen it shows, and whether you'd understand the app from the first 2 alone. Point out what competitors do that the app doesn't.

## Step 2: Write the story (one caption per slot)
Use the best free order:

| Slot | Job | Caption pattern |
|---|---|---|
| 1 | The main promise | The result the user gets, 3 to 6 words. "Build habits that stick" |
| 2 | How it works / the key feature | "Check in with one tap" |
| 3 | Proof | "Loved by 50,000 runners" or a 5-star review quote. Only use real numbers |
| 4 to 6 | One feature each | Benefit first, feature second |
| 7+ | Objections | "Works offline", "No account needed", "Private by default" |

Caption rules:
- Big: readable on a phone search result, so 3 to 6 words, top of the image.
- Benefits in the user's words (pull from reviews: `python3 scripts/store.py reviews "<link>"`).
- One idea per screenshot.
- Never claim awards, numbers or reviews you can't prove.

## Step 3: Specs
Check Apple's and Google's current requirements before export; they change.
- **iPhone**: if the app runs on iPhone, Apple requires the 6.9" size (1320 x 2868, or 1290 x 2796 / 1260 x 2736 portrait); it scales down for smaller phones. Up to 10.
- **iPad**: 13" (2064 x 2752) if the app supports iPad.
- **Google Play phone**: 2 to 8 screenshots, 16:9 or 9:16, between 320 and 3840 px. 1080 x 1920 works.
- **Play feature graphic**: 1024 x 500, needed to be featured.

## Step 4 (optional): Build them
If the user wants the images, make one HTML file per screenshot at the exact pixel size:
- Background colour from the app's brand, caption in a heavy font at the top, the user's raw screen capture inside a simple phone frame (a rounded rectangle is fine).
- Export to PNG at the exact size. If your agent can run a headless browser (Playwright, Puppeteer), use it with the viewport set to the screenshot size. If not, the simplest route for a non-technical user is to rebuild the layout in a free design tool (Figma, Canva) using your captions and plan: don't fight with browser screenshots.
- Keep all sources in a `screenshots/` folder so they can edit captions later.

## Output
1. Review of current screenshots (what to keep, what to cut).
2. The slot-by-slot plan table: slot, caption, which app screen, why.
3. 2 alternative captions for slot 1 to A/B test.
4. Specs checklist.

## Testing
- Google Play: Store listing experiments in Play Console are free. Test slot 1 first.
- App Store: Product Page Optimization in App Store Connect tests up to 3 versions.
- Run a test at least 7 days and until the console says it's done. Change one thing at a time.
