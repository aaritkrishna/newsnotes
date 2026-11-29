import json
import sys
from datetime import date
from pathlib import Path
import feedparser

FEED_URL = "https://feeds.npr.org/1001/rss.xml"
STORIES_FILE = Path(__file__).resolve().parent / "stories.json"
#.resolve() gets the absolute path of the file, .parent gets the directory of the file, and / "stories.json" appends "stories.json" to the directory path

#get the feed url from the command line arguments, or use the default feed url for npr
url = sys.argv[1] if len(sys.argv) > 1 else FEED_URL
feed = feedparser.parse(url)

#if feed is not valid, exit with an error message
if feed.get("status", 200) >= 400 or not feed.entries:
    #400 or higher is an error, 200 is for no status
    print(f"Couldn't get the feed (status {feed.get('status')}, {feed.get('bozo_exception')})")
    #haha bozo exception
    sys.exit(1)

stories = []
for entry in feed.entries:
    stories.append({
        "title": entry.get("title", ""),
        "description": entry.get("description", ""),
        "link": entry.get("link", ""),
    })

data = {
    "date": date.today().isoformat(),
    "stories": stories,
}

STORIES_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Saved {len(stories)} stories to {STORIES_FILE}")