#!/usr/bin/env python3
"""
store.py - free, no-key App Store / Google Play data for the app-marketing-skills.

Uses only the Python standard library. No accounts, no API keys, nothing to install.

  python3 store.py app <app store url | app store id | play url | play package>
  python3 store.py search "habit tracker" [--country us] [--limit 25]
  python3 store.py rank <app store id> "keyword one" "keyword two" [--country us]
  python3 store.py reviews <app store url | id> [--country us]
  python3 store.py suggest "habit tracker"
  python3 store.py count "Streaks: Habit Tracker" "Daily Routine & Goal Planner"

Every command prints JSON, so your AI agent can read it.
  app      -> one object (title, rating, screenshot_urls, description, ...)
  search   -> a list of {position, id, title, developer, rating, rating_count, price, url}
  rank     -> {app_id, country, ranks: [{keyword, position, top_3}]}
  reviews  -> {count, reviews: [{rating, title, text, date}]}
  suggest  -> a list of phrases
  count    -> a list of {text, characters}. Use this for every character limit; never count by eye.
"""
import json
import re
import sys
import urllib.parse
import urllib.error
import urllib.request

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"


MAX_BYTES = 8 * 1024 * 1024


class StoreError(Exception):
    pass


def get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read(MAX_BYTES).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        if e.code == 429:
            raise StoreError("The store is limiting requests right now. Wait a few minutes and try again, or paste the data in.")
        if e.code == 404:
            raise StoreError("The store says this page doesn't exist. Check the link, the app id and the country.")
        raise StoreError(f"The store returned an error ({e.code}). Try again later, or paste the data in.")
    except (urllib.error.URLError, TimeoutError) as e:
        raise StoreError(f"Couldn't reach the store ({e}). Check your internet connection.")


def out(obj):
    print(json.dumps(obj, indent=2, ensure_ascii=False))


def arg_value(args, flag, default):
    if flag in args:
        i = args.index(flag)
        if i + 1 >= len(args):
            raise StoreError(f"{flag} needs a value, e.g. {flag} {default}")
        val = args[i + 1]
        del args[i:i + 2]
        return val
    return default


# ---------- parsing what the user pasted ----------

def parse_target(s):
    """Return ("ios", id) or ("android", package)."""
    s = s.strip()
    if "play.google.com" in s:
        q = urllib.parse.parse_qs(urllib.parse.urlparse(s).query)
        pkg = (q.get("id") or [""])[0]
        if not re.match(r"^[A-Za-z][\w]*(\.[\w]+)+$", pkg):
            raise StoreError("That Google Play link has no app id. It should look like play.google.com/store/apps/details?id=com.example.app")
        return "android", pkg
    m = re.search(r"id(\d{6,})", s)
    if m:
        return "ios", m.group(1)
    if s.isdigit():
        return "ios", s
    if re.match(r"^[a-zA-Z][\w]*(\.[\w]+)+$", s):
        return "android", s
    raise StoreError("Could not tell which store this is. Paste the full App Store or Google Play link.")


# ---------- App Store ----------

def ios_lookup(app_id, country="us"):
    data = json.loads(get(f"https://itunes.apple.com/lookup?id={app_id}&country={country}"))
    if not data.get("results"):
        raise StoreError(f"No App Store app with id {app_id} in country '{country}'.")
    r = data["results"][0]
    return {
        "store": "app_store",
        "id": r["trackId"],
        "url": r.get("trackViewUrl"),
        "title": r.get("trackName"),
        "title_length": len(r.get("trackName", "")),
        "developer": r.get("artistName"),
        "category": r.get("primaryGenreName"),
        "price": r.get("formattedPrice"),
        "rating": round(r.get("averageUserRating", 0), 2),
        "rating_count": r.get("userRatingCount"),
        "rating_current_version": r.get("averageUserRatingForCurrentVersion"),
        "version": r.get("version"),
        "last_update": r.get("currentVersionReleaseDate"),
        "first_release": r.get("releaseDate"),
        "release_notes": r.get("releaseNotes"),
        "languages": r.get("languageCodesISO2A"),
        "screenshot_count_iphone": len(r.get("screenshotUrls", [])),
        "screenshot_count_ipad": len(r.get("ipadScreenshotUrls", [])),
        "screenshot_urls": r.get("screenshotUrls", []),
        "icon": r.get("artworkUrl512"),
        "description": r.get("description"),
        "note": "Apple's public API does not return the subtitle, keyword field or promotional text. Ask the user for the subtitle, or read it from the store page.",
    }


def ios_search(term, country="us", limit=25):
    q = urllib.parse.quote(term)
    data = json.loads(get(f"https://itunes.apple.com/search?term={q}&entity=software&country={country}&limit={limit}"))
    return [
        {
            "position": i + 1,
            "id": r["trackId"],
            "title": r.get("trackName"),
            "developer": r.get("artistName"),
            "rating": round(r.get("averageUserRating", 0), 2),
            "rating_count": r.get("userRatingCount"),
            "price": r.get("formattedPrice"),
            "url": r.get("trackViewUrl"),
        }
        for i, r in enumerate(data.get("results", []))
    ]


def ios_reviews(app_id, country="us"):
    html = get(f"https://apps.apple.com/{country}/app/id{app_id}?see-all=reviews")
    m = re.search(r'<script type="application/json" id="serialized-server-data">(.*?)</script>', html, re.S)
    if not m:
        return []
    found = []

    def walk(o):
        if isinstance(o, dict):
            if o.get("$kind") == "Review":
                found.append({
                    "rating": o.get("rating"),
                    "title": o.get("title"),
                    "text": o.get("contents"),
                    "date": (o.get("date") or "")[:10],
                })
                return
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(json.loads(m.group(1)))
    seen, unique = set(), []
    for r in found:
        key = (r["title"], r["date"])
        if key not in seen:
            seen.add(key)
            unique.append(r)
    return unique


# ---------- Google Play ----------

def play_lookup(package, country="us"):
    html = get(f"https://play.google.com/store/apps/details?id={package}&hl=en_US&gl={country.upper()}")

    def meta(prop):
        m = (re.search(rf'<meta[^>]*(?:property|name|itemprop)="{prop}"[^>]*content="([^"]*)"', html)
             or re.search(rf'<meta[^>]*content="([^"]*)"[^>]*(?:property|name|itemprop)="{prop}"', html))
        return m.group(1) if m else None

    import html as h
    title = meta("og:title") or ""
    title = h.unescape(title.replace(" - Apps on Google Play", ""))
    rating = re.search(r'"ratingValue":"([\d.]+)"', html)
    count = re.search(r'"ratingCount":"(\d+)"', html)
    return {
        "store": "google_play",
        "id": package,
        "url": f"https://play.google.com/store/apps/details?id={package}",
        "title": title,
        "title_length": len(title),
        "short_description_guess": h.unescape(meta("description") or ""),
        "rating": round(float(rating.group(1)), 2) if rating else None,
        "rating_count": int(count.group(1)) if count else None,
        "note": "Google Play has no public API. Title and rating come from the page. If the short or full description looks cut off, ask the user to paste it from Play Console.",
    }


# ---------- keyword demand ----------

JUNK = ("pc", "laptop", "windows", "mac", "chromebook", "pdf", "template", "printable", "excel", "meaning", "word", "notion", "free download",
        "in hindi", "in punjabi", "in tamil", "in telugu", "drawing", "ideas", "github", "reddit", "ui")


def suggest(term):
    """Google autocomplete for the term + 'app', with obvious non-app phrases removed.
    Shows that people type a phrase. It is NOT a search volume."""
    out_terms = []
    for q in (term + " app", term + " for", term + " with", "best " + term + " app"):
        url = "https://suggestqueries.google.com/complete/search?client=firefox&hl=en&q=" + urllib.parse.quote(q)
        try:
            out_terms += json.loads(get(url))[1]
        except Exception:
            pass
    seen, uniq = set(), []
    for t in out_terms:
        if not t.isascii() or any(j in t.lower().split() or j in t.lower() for j in JUNK if " " in j) \
                or any(j in t.lower().split() for j in JUNK):
            continue
        if t not in seen:
            seen.add(t)
            uniq.append(t)
    return uniq


def need(rest, what):
    if not rest or not rest[0].strip():
        raise StoreError(f"Missing {what}. Run: python3 store.py --help")


def ios_only(store, cmd):
    if store != "ios":
        raise StoreError(f"'{cmd}' works for App Store apps only. Google Play has no free public source for this: paste the data in instead.")


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return
    country = arg_value(args, "--country", "us").lower()
    if not re.match(r"^[a-z]{2}$", country):
        raise StoreError("--country must be a 2-letter country code, like us, gb, in, de.")
    limit_s = arg_value(args, "--limit", "25")
    if not limit_s.isdigit() or not 1 <= int(limit_s) <= 200:
        raise StoreError("--limit must be a number from 1 to 200.")
    limit = int(limit_s)
    cmd, rest = args[0], args[1:]

    if cmd == "app":
        need(rest, "an App Store or Google Play link")
        store, ident = parse_target(rest[0])
        out(ios_lookup(ident, country) if store == "ios" else play_lookup(ident, country))
    elif cmd == "search":
        need(rest, "a search phrase")
        out(ios_search(" ".join(rest), country, limit))
    elif cmd == "rank":
        need(rest, "an App Store link or id, then keywords")
        store, app_id = parse_target(rest[0])
        ios_only(store, "rank")
        if len(rest) < 2:
            raise StoreError("Add at least one keyword after the app, in quotes.")
        rows = []
        for kw in rest[1:]:
            results = ios_search(kw, country, 200)
            pos = next((r["position"] for r in results if str(r["id"]) == str(app_id)), None)
            rows.append({"keyword": kw, "position": pos or "not in top 200",
                         "top_3": [r["title"] for r in results[:3]]})
        out({"app_id": app_id, "country": country,
             "note": "Approximate. Apple's search API is close to, but not the same as, live App Store search.",
             "ranks": rows})
    elif cmd == "reviews":
        need(rest, "an App Store link or id")
        store, app_id = parse_target(rest[0])
        ios_only(store, "reviews")
        reviews = ios_reviews(app_id, country)
        out({"count": len(reviews),
             "note": "These are the reviews Apple shows on the public page (usually the 10 most helpful). For more, export from App Store Connect or paste them in.",
             "reviews": reviews})
    elif cmd == "suggest":
        need(rest, "a phrase")
        out(suggest(" ".join(rest)))
    elif cmd == "count":
        out([{"text": t, "characters": len(t)} for t in rest])
    else:
        raise StoreError(f"Unknown command '{cmd}'. Run: python3 store.py --help")


if __name__ == "__main__":
    try:
        main()
    except StoreError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(130)
