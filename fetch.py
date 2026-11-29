import json
import sys
from datetime import date
from pathlib import Path
import feedparser

FEED_URL = "https://feeds.npr.org/1001/rss.xml"
STORIES_FILE = Path(__file__).resolve().parent / "stories.json"
#.resolve() gets the absolute path of the file, .parent gets the directory of the file, and / "stories.json" appends "stories.json" to the directory path

today = date.today().isoformat()

def log(message):
    #log messages to stderr so they don't get mixed up with the output of the script, which is the stories.json file
    print(message, file=sys.stderr)

# dont fetch if we already have today's stories
try:
    saved = json.loads(STORIES_FILE.read_text(encoding="utf-8"))
except (FileNotFoundError, json.JSONDecodeError):
    saved = None  # no file yet, or it's broken, just fetch

if isinstance(saved, dict) and saved.get("date") == today:
    log("Already have today's stories")
    data = saved
else:
    #get the feed url from the command line arguments, or use the default feed url for npr
    url = sys.argv[1] if len(sys.argv) > 1 else FEED_URL
    feed = feedparser.parse(url)

    #if feed is not valid, exit with an error message
    if feed.get("status", 200) >= 400 or not feed.entries:
        #400 or higher is an error, 200 is for no status
        log(f"Couldn't get the feed (status {feed.get('status')}, {feed.get('bozo_exception')})")
        #haha bozo exception
        if not isinstance(saved, dict):
            #if we don't have a saved file, exit with an error
            log("No saved stories to fall back on, exiting")
            sys.exit(1)
        log(f"Using saved stories instead,  from {saved.get('date')}")
        data = saved
    else:
        #list comprehension to get the title, description, and link for each entry in the feed
        #changed because i wanted to make it more readable
        data = {
            "date": today,
            "stories": [
                {
                    "title": entry.get("title", ""),
                    "description": entry.get("description", ""),
                    "link": entry.get("link", ""),
                }
                for entry in feed.entries
            ],
        }
        STORIES_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        log(f"Saved {len(data['stories'])} stories to {STORIES_FILE}")

print(json.dumps(data, indent=2, ensure_ascii=False))  # print the data to stdout so it can be piped to other commands
