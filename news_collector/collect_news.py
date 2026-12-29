
import feedparser
from bs4 import BeautifulSoup

from ai_engine.positive_score import score_story

RSS_URL = "https://www.goodnewsnetwork.org/category/news/feed/"

print("🌍 A LITTLE GOODNESS")
print("Collecting and ranking positive news...")
print("--------------------------------")

feed = feedparser.parse(RSS_URL)

stories = []

for article in feed.entries:

    headline = article.get("title", "No headline")
    link = article.get("link", "No link")
    published = article.get("published", "Date unavailable")

    raw_summary = article.get("summary", "")
    summary = BeautifulSoup(raw_summary, "html.parser").get_text(" ", strip=True)

if "The post" in summary:
    summary = summary.split("The post")[0].strip()

summary = summary.replace("[…]", "").strip()

    # Score each news story
    scores = score_story(headline, summary)

    # Store the story and its score
    stories.append({
        "headline": headline,
        "link": link,
        "published": published,
        "summary": summary,
        "score": scores["total_score"]
    })

# Sort stories from highest score to lowest
stories.sort(
    key=lambda story: story["score"],
    reverse=True
)

print("Total stories collected:", len(stories))
print("\n🏆 TOP 10 GOODNESS STORIES")
print("--------------------------------")

for story in stories[:10]:

    print("\n📰 HEADLINE:", story["headline"])
    print("⭐ GOODNESS SCORE:", story["score"])
    print("📅 PUBLISHED:", story["published"])
    print("📝 SUMMARY:", story["summary"])
    print("🔗 LINK:", story["link"])
    print("--------------------------------")
