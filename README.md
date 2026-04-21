# News Collector

A simple Python script to collect news articles from Google News using the `gnews` library.

## Prerequisites

- Python 3.x
- `gnews` library

## Installation

```bash
pip install gnews
```

## Usage

You can run the script by providing one or more keywords to search for:

```bash
python3 collect_news.py "keyword1" "keyword2"
```

### Options

- `--max`: Maximum number of articles to collect per keyword (default: 100).
- `--output`: Output JSON file name (default: `news_results.json`).
- `--delay`: Base delay in seconds between keyword searches to avoid blocking (default: 2.0).
- `--period`: Fetch news from a specific period (e.g., '1h' for the last hour, '24h' for the last day, '7d' for the last week).

### Example

To collect 10 articles each about "SpaceX" and "Tesla" from the last 24 hours:

```bash
python3 collect_news.py "SpaceX" "Tesla" --max 10 --period 24h
```

The results will be saved in `news_results.json`, organized by keyword.

## Important Note on Rate Limiting

This script scrapes Google News RSS feeds. While it does not require an API key, **it is not designed for "unlimited" searching**.

- **Blocking:** Making too many requests in a short period (e.g., hundreds of keywords or thousands of articles) may result in your IP being temporarily blocked or "rate limited" by Google.
- **Mitigation:** The script includes a `--delay` option and adds a random jitter to searches to appear more human-like. If you are scraping a large number of keywords, increase the `--delay` value.
- **Max Results:** The `gnews` library typically returns up to 100 results per keyword as per Google News RSS limitations.
