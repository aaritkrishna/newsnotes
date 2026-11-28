import sys
import feedparser as fp

FEED_URL = "https://feeds.npr.org/1001/rss.xml"

#get the feed url from the command line arguments, or use the default feed url for npr
url = sys.argv[1] if len(sys.argv) > 1 else FEED_URL
#TODO: Add Hacker News
feed = fp.parse(url)

#if feed is not valid, exit with an error message
if feed.get("status", 200) >= 400 or not feed.entries:
    #400 or higher is an error, 200 is for no status
    print(f"Couldn't get the feed (status {feed.get('status')}, {feed.get('bozo_exception')})")
    #haha bozo exception
    sys.exit(1)

for entry in feed.entries:
    print(entry.get("title", ""))
    print(entry.get("description", ""))
    print(entry.get("link", ""))
    print()
