import feedparser
from config import RSS_FEEDS, MAX_ARTICLES

def fetch_articles():
    articles = []

    for url in RSS_FEEDS:
        feed = feedparser.parse(url)

        for entry in feed.entries[:MAX_ARTICLES]:
            articles.append({
                "title": entry.title,
                "summary": entry.summary,
                "link": entry.link
            })

    return articles