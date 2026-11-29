import json
import sys
from datetime import date
from pathlib import Path
import feedparser

FEED_URL = "https://feeds.npr.org/1001/rss.xml"
STORIES_FILE = Path(__file__).resolve().parent / "stories.json"
#.resolve() gets the absolute path of the file, .parent gets the directory of the file, and / "stories.json" appends "stories.json" to the directory path

today = date.today().isoformat()


# dont fetch if we already have today's stories
try:
    saved = json.loads(STORIES_FILE.read_text(encoding="utf-8"))
except (FileNotFoundError, json.JSONDecodeError):
    saved = None  # no file yet, or it's broken, just fetch

if isinstance(saved, dict) and saved.get("date") == today:
    data = saved
else:
    #get the feed url from the command line arguments, or use the default feed url for npr
    url = sys.argv[1] if len(sys.argv) > 1 else FEED_URL
    feed = feedparser.parse(url)

    #if feed is not valid, fall back to saved stories, or an empty list if there aren't any
    if feed.get("status", 200) >= 400 or not feed.entries:
        #400 or higher is an error, 200 is for no status
        if isinstance(saved, dict):
            #offline but we have old stories
            data = saved
        else:
            #no file + offline: say what happened and why there's nothing to show
            print(
                f"Couldn't get the feed and there are no saved stories yet "
                f"(status {feed.get('status')}, {feed.get('bozo_exception')})",
                file=sys.stderr,
            )
            #haha bozo exception
            data = {"date": None, "stories": []}
    else:
        #cleaned up titles from the last saved day, so we can skip repeats
        seen = set()
        if isinstance(saved, dict):
            seen = {(s.get("title", "").strip().casefold()) for s in saved.get("stories", [])}

        #list comprehension but only keep stories we haven't seen
        data = {
            "date": today,
            "stories": [
                {
                    "title": entry.get("title", ""),
                    "description": entry.get("description", ""),
                    "link": entry.get("link", ""),
                }
                for entry in feed.entries
                if (entry.get("title", "").strip().casefold()) not in seen
            ],
        }
        STORIES_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

print(json.dumps(data, indent=2, ensure_ascii=False))  # print the data to stdout so it can be piped to other commands
