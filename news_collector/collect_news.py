
import feedparser

RSS_URL = "https://www.positive.news/feed/"

print("🌍 A LITTLE GOODNESS")
print("Connecting to Positive News...")
print("--------------------------------")

feed = feedparser.parse(RSS_URL)

# Check whether the feed has any errors
print("HTTP Status:", feed.get("status", "Not available"))
print("Feed errors:", feed.get("bozo", False))
print("Articles found:", len(feed.entries))

if feed.entries:
    print("\nToday's positive news stories")

    for article in feed.entries[:10]:
        print("\nHeadline:", article.get("title", "No title"))
        print("Link:", article.get("link", "No link"))
        print("--------------------------------")
else:
    print("\nNo articles received.")
    print("Error details:", feed.get("bozo_exception", "No error details"))
    print("Please check the RSS connection.")
