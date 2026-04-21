import json
import argparse
import time
import random
from gnews import GNews

def collect_news(keyword, max_results=100, period=None):
    """
    Searches for news articles using the provided keyword and returns up to max_results articles.
    """
    period_msg = f" from the last {period}" if period else ""
    print(f"Searching for news articles related to: '{keyword}'{period_msg}...")

    # Initialize GNews
    google_news = GNews(max_results=max_results, period=period)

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
    parser.add_argument("keywords", nargs="+", help="One or more keywords to search for.")
    parser.add_argument("--max", type=int, default=100, help="Maximum number of articles to collect per keyword (default: 100).")
    parser.add_argument("--output", default="news_results.json", help="Output JSON file name (default: news_results.json).")
    parser.add_argument("--delay", type=float, default=2.0, help="Base delay in seconds between keyword searches to avoid blocking (default: 2.0).")
    parser.add_argument("--period", help="Fetch news from a specific period (e.g., '1h', '24h', '7d').")

    args = parser.parse_args()

    all_results = {}

    print("Warning: Making too many requests in a short time may lead to temporary blocking by Google.")

    try:
        for i, keyword in enumerate(args.keywords):
            if i > 0:
                # Add a random variation to the delay to appear more human-like
                sleep_time = args.delay + random.uniform(0, 2)
                print(f"Waiting {sleep_time:.2f} seconds before next search...")
                time.sleep(sleep_time)

            articles = collect_news(keyword, max_results=args.max, period=args.period)
            all_results[keyword] = articles

        save_to_json(all_results, args.output)
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
