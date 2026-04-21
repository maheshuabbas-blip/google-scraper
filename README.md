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

You can run the script by providing a keyword to search for:

```bash
python3 collect_news.py "your keyword"
```

### Options

- `--max`: Maximum number of articles to collect (default: 100).
- `--output`: Output JSON file name (default: `news_results.json`).

### Example

To collect 100 articles about "SpaceX":

```bash
python3 collect_news.py "SpaceX" --max 100
```

The results will be saved in `news_results.json`.
