import json
import argparse
from gnews import GNews

def collect_news(keyword, max_results=100):
    """
    Searches for news articles using the provided keyword and returns up to max_results articles.
    """
    print(f"Searching for news articles related to: '{keyword}'...")

    # Initialize GNews
    google_news = GNews(max_results=max_results)

    # Fetch news
    articles = google_news.get_news(keyword)

    print(f"Found {len(articles)} articles.")
    return articles

def save_to_json(data, filename="news_results.json"):
    """
    Saves the collected news data to a JSON file.
    """
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print(f"Results saved to {filename}")

def main():
    parser = argparse.ArgumentParser(description="Search and collect news articles by keyword.")
    parser.add_argument("keyword", help="The keyword to search for.")
    parser.add_argument("--max", type=int, default=100, help="Maximum number of articles to collect (default: 100).")
    parser.add_argument("--output", default="news_results.json", help="Output JSON file name (default: news_results.json).")

    args = parser.parse_args()

    try:
        articles = collect_news(args.keyword, max_results=args.max)
        save_to_json(articles, args.output)
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
