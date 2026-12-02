# App Marketing Skills for Claude Code, Codex and AI agents

**Free app marketing skills that turn your AI agent into an app marketer.** ASO audits, App Store keywords, screenshots, review replies, launch plans, Apple Search Ads, UGC reels and competitor analysis for iOS and Android apps.

Built by [ApsteQ](https://apsteq.com), an app marketing agency, from the playbook we use with app clients. Made by [Arsh Singh](https://github.com/Arsh-Singh1).

![License: MIT](https://img.shields.io/badge/license-MIT-blue) ![Skills: 9](https://img.shields.io/badge/skills-9-green) ![No API keys](https://img.shields.io/badge/API%20keys-none-brightgreen) ![By ApsteQ](https://img.shields.io/badge/by-ApsteQ-black)

- **No accounts, no API keys, no paid tools.** Store data comes from free public sources.
- **Works with** Claude Code, OpenAI Codex, Cursor, Gemini CLI and any agent that reads `SKILL.md` files.
- **Made for founders, not just marketers.** Paste your store link and talk in plain English.

---

## Install

**Any agent (recommended):**
```bash
npx skills add Arsh-Singh1/app-marketing-skills
```

**Claude Code plugin:**
```
/plugin marketplace add Arsh-Singh1/app-marketing-skills
/plugin install app-marketing-skills@app-marketing-skills
```

**By hand:** copy the folders inside `skills/` into your agent's skills folder (for Claude Code: `~/.claude/skills/`).

The only requirement is Python 3 (already on macOS and most Linux). Windows: install Python from python.org (the command there is `python` or `py`). No packages to install.

Installed as a Claude Code plugin, the skills show up as `/app-marketing-skills:aso-audit` and so on. You don't need the slash command: just ask in plain English.

## Start here

Open your agent in any folder and say:

> Set up my app for marketing: https://apps.apple.com/us/app/your-app/id123456789

That runs `app-marketing-context`, which reads your store page, asks you 10 quick questions and saves `app-marketing-context.md`. Every other skill reads that file, so you only explain your app once.

Then try:

> Run an ASO audit on my app

---

## The skills

| Skill | What it does | Say something like |
|---|---|---|
| [app-marketing-context](skills/app-marketing-context) | Learns your app once, saves it for every other skill | "Set up my app" |
| [aso-audit](skills/aso-audit) | Scores your store page out of 100 and gives the 5 fixes with copy ready to paste | "Audit my App Store listing" |
| [app-store-keywords](skills/app-store-keywords) | Finds keywords people search, checks your rank, writes title, subtitle and the 100-character keyword field | "What keywords should my app rank for?" |
| [app-store-screenshots](skills/app-store-screenshots) | Plans the screenshot story, writes every caption, gives exact sizes, can build the images | "Redo my App Store screenshots" |
| [app-review-replies](skills/app-review-replies) | Sorts reviews into bugs, requests and praise, drafts a reply for each | "Reply to my app reviews" |
| [app-launch-plan](skills/app-launch-plan) | Day-by-day launch checklist from 4 weeks before to 4 weeks after | "Plan my app launch" |
| [apple-search-ads](skills/apple-search-ads) | Sets up Apple Ads (Search Ads) campaigns and cuts wasted spend | "Set up Apple Search Ads" |
| [app-ugc-reels](skills/app-ugc-reels) | TikTok, Reels and Shorts scripts in formats that sell apps | "Write TikTok scripts for my app" |
| [app-competitor-analysis](skills/app-competitor-analysis) | Compares you to competitors on listing, keywords, reviews and price | "Analyze my app's competitors" |

## Where the data comes from

All free and public. Nothing is sent anywhere except the store lookups.

| Data | Source |
|---|---|
| App Store listing, rating, screenshots | Apple's public iTunes Search API |
| App Store search results and approximate ranks | Apple's public iTunes Search API |
| App Store reviews | The public App Store page (about 10 most helpful) |
| Google Play listing and rating | The public Google Play page |
| Keyword ideas | Google autocomplete |

What free data **can't** see: exact search volumes, downloads and revenue. The skills say so instead of guessing. If you export data from App Store Connect, Play Console or Apple Ads, paste it in and the skills use it.

The helper script is one file, [`scripts/store.py`](scripts/store.py), Python standard library only. Read it before you run it; it's short. Stores change their pages: if the script errors, paste the data in and the skills carry on.

## FAQ

**Do I need to be technical?** No. If you can paste a link and answer questions, you can use these.

**Does it change my store listing?** Never. It writes suggestions and files on your computer. You decide what to paste into App Store Connect or Play Console.

**Is my data shared?** The skills run inside your own agent. Your context file stays on your computer.

**Android?** Yes for audits, keywords, screenshots, launch and competitors. The helper reads Google Play listings, but Play reviews and Play search ranks have no free public source, so you paste those in. `apple-search-ads` is iOS only.

## More from ApsteQ

- [content-marketing-skills](https://github.com/Arsh-Singh1/content-marketing-skills): viral hooks, reel scripts, an AI reel generator, YouTube transcripts and more.
- [lead-generation-skills](https://github.com/Arsh-Singh1/lead-generation-skills): find B2B leads from free data, cold email that gets replies, deliverability.
- [local-business-marketing-skills](https://github.com/Arsh-Singh1/local-business-marketing-skills): Google Business Profile, Google reviews, local SEO and a mobile landing page test for local businesses.
- [job-search-skills](https://github.com/Arsh-Singh1/job-search-skills): find and score jobs, tailor your resume, interview prep and salary negotiation.
- ⭐ Star this repo to hear about new packs.

You built the app. Now it needs a marketing team, and that's what we built [HypeMyApp](https://hypemyapp.com) to be. Want people to run it for you? [ApsteQ](https://apsteq.com) does app marketing for growing apps.

## Contributing

Found a wrong limit, a broken source, or have a better prompt? Open an issue or a pull request. Keep skills free of paid tools and API keys.

## Disclaimer

Not affiliated with or endorsed by Apple, Google, TikTok or Product Hunt. App Store, Apple Ads and Google Play are trademarks of their owners.

## License

MIT. Use it, change it, ship it. A link back to this repo is appreciated.
