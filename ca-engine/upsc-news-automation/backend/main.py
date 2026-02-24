from fetch_news import fetch_articles
from filter_relevant import classify_article
from generate_notes import generate_notes
from save_output import save_data

def run():

    raw_articles = fetch_articles()
    processed = []

    for article in raw_articles:
        relevance = classify_article(article["summary"])

        if "Not" not in relevance:
            notes = generate_notes(article)

            processed.append({
                "title": article["title"],
                "link": article["link"],
                "notes": notes
            })

    save_data(processed)

if __name__ == "__main__":
    run()