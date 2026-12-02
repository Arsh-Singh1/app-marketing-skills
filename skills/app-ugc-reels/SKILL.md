---
name: app-ugc-reels
description: Writes short-form video scripts that sell a mobile app on TikTok, Instagram Reels and YouTube Shorts, in the formats that work for apps right now (problem/solution, "apps you need", POV, reaction, demo, before/after, green screen). Gives the hook, shot list, on-screen text, caption and posting plan, for founders filming themselves or for UGC creators. Use when the user says "app UGC", "TikTok for my app", "reels for my app", "app marketing videos", "UGC scripts", "short form video for app" or "how do I get downloads from TikTok".
---

# App UGC Reels

> **Helper script:** `scripts/store.py` is inside this skill's own folder, not the user's project. Run it by its full path: find this skill's folder (often `.claude/skills/app-ugc-reels/`, `.agents/skills/app-ugc-reels/` or the same under your home folder) and run `python3 <that folder>/scripts/store.py ...`. The script works for App Store data; for Google Play it reads the listing only. On Windows the command is `python` or `py` instead of `python3`. If the script fails or the store changed its page, ask the user to paste the data instead and carry on. Save every output file in the user's project folder (where they opened the agent), never inside the skill folder. Count characters with `store.py count "<text>"`, never by eye.

Short video is the biggest free download channel for consumer apps. Most app videos fail in the first 2 seconds, so this skill obsesses over the hook.

## Before you start
- Read `app-marketing-context.md`.
- Ask: who will be on camera (founder, a creator, nobody/screen-only)? Which platforms? How many videos a week can they make? (3 a week for 4 weeks is a good test.)
- Read reviews for hooks: `python3 scripts/store.py reviews "<link>"`. The best hooks are things users actually said.

## The formats (pick 3 to test, then double down on the winner)

| Format | How it goes | Best for |
|---|---|---|
| **Problem → app** | Show the pain in the first second ("I forgot to drink water again"), then the app fixing it | Utility apps |
| **"Apps you need"** | List of 3 to 5 apps, yours is #1 or #3 (not always first: it feels honest) | Any app with a clear use |
| **POV** | "POV: you finally found an app that..." with on-screen text, app on screen | Lifestyle, wellness, finance |
| **Reaction / silent UGC** | Creator's face reacting to the app on screen, text tells the story, no talking | Visual apps, fast to make |
| **Demo in 10 seconds** | Screen recording, one feature, a big result | Apps with a "wow" moment |
| **Before / after** | Messy life before, clean after (budget, closet, photos, plans) | Organising, productivity, finance |
| **Green screen** | Creator in front of the app's screenshot or a review, explains | Founders, story-driven apps |

## For every script, write
```
Format:
Hook (0-2s): <what is said> | On-screen text: <max 8 words> | Visual: <what's on screen>
Body (2-15s): 3 beats, one line each, each with a visual
Payoff (15-25s): the result, shown in the app
CTA: soft. "Link in bio" or "It's called <App>". Never "download now!!!"
Caption: line 1 repeats the hook, then one line of story, 3-5 hashtags
Length: 15-30s
```
Give 3 hook variations per script. The hook is 80% of the result.

## Hook rules
- Start mid-action. No "Hey guys", no logo intro.
- Say the problem in the viewer's words, or a surprising specific number ("I saved $412 in a month by...").
- On-screen text in the first frame, big, centred. Many people watch muted.
- Show the app on screen within 3 seconds.

## Posting plan
- Same video can go to TikTok, Reels and Shorts. Export a clean copy without another platform's watermark (Instagram limits reach on watermarked videos), and only repost videos you own or have rights to.
- Post at least 3 a week for 4 weeks before judging. One video tells you nothing.
- Track per video: views, average watch time, profile visits, and downloads that week. Keep a simple sheet: `date,platform,format,hook,views,watch_time,notes`.
- When a video does 3x your normal views, make 3 more with the same format and a new hook.
- If using paid UGC creators: give them the hook and beats, not a word-for-word script. They know how to sound natural.

## Rules
- Never claim results, ratings or user counts that aren't real.
- Show the real app. Fake UI gets called out in comments.
- Follow each platform's rules on paid partnerships: creators must tag paid posts.
