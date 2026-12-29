
import feedparser

# Our first positive news source
RSS_URL = "https://www.positive.news/feed/"

# Read the news feed
feed = feedparser.parse(RSS_URL)

print("🌍 A LITTLE GOODNESS")
print("Today's positive news stories")
print("--------------------------------")

# Display the latest 10 stories
for article in feed.entries[:10]:
    print("\nHeadline:", article.title)
    print("Link:", article.link)
    print("--------------------------------")
