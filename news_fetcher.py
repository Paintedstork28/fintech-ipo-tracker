"""Google News RSS client for fintech news updates — free, no API key needed."""
import requests
import xml.etree.ElementTree as ET
import streamlit as st
from html import unescape
from email.utils import parsedate_to_datetime
from collections import OrderedDict

INDIA_QUERIES = [
    "India fintech funding round",
    "India fintech acquisition",
    "India fintech revenue IPO",
]

GLOBAL_QUERIES = [
    "fintech funding round valuation",
    "fintech acquisition merger",
    "fintech revenue IPO annual letter",
]

CATEGORY_KEYWORDS = {
    "Funding": ["funding", "raise", "round", "valuation", "series", "invest"],
    "M&A": ["acquire", "acquisition", "merger", "buyout", "talks", "deal"],
    "Disclosure": ["revenue", "annual", "letter", "earnings", "profit", "ipo"],
}


def _categorize(title, description):
    """Auto-tag category based on keywords in title + description."""
    text = ("%s %s" % (title, description)).lower()
    for cat, keywords in CATEGORY_KEYWORDS.items():
        if any(kw in text for kw in keywords):
            return cat
    return "General"


def _parse_date(pub_date_str):
    """Parse RSS pubDate to date string (YYYY-MM-DD). Returns '' on failure."""
    if not pub_date_str:
        return ""
    try:
        dt = parsedate_to_datetime(pub_date_str)
        return dt.strftime("%Y-%m-%d")
    except Exception:
        return pub_date_str[:10] if len(pub_date_str) >= 10 else ""


def _fetch_rss(queries, geo_params):
    """Fetch articles from Google News RSS for given queries and geo params."""
    seen_urls = set()
    articles = []

    for query in queries:
        try:
            params = {"q": query}
            params.update(geo_params)
            resp = requests.get(
                "https://news.google.com/rss/search",
                params=params,
                timeout=10,
            )
            if resp.status_code != 200:
                continue
            root = ET.fromstring(resp.content)
            for item in root.findall(".//item"):
                link = item.findtext("link", "")
                if link in seen_urls:
                    continue
                seen_urls.add(link)
                title = unescape(item.findtext("title", ""))
                desc = unescape(item.findtext("description", ""))
                source = item.findtext("source", "Unknown")
                pub_date = item.findtext("pubDate", "")
                articles.append({
                    "title": title,
                    "description": desc,
                    "source": source,
                    "url": link,
                    "published_at": pub_date,
                    "date": _parse_date(pub_date),
                    "category": _categorize(title, desc),
                })
        except Exception:
            continue

    # Sort newest first
    articles.sort(key=lambda a: a["date"], reverse=True)
    return articles


def _group_by_date(articles, top_n=5):
    """Group articles by date, keep top N per date. Returns OrderedDict."""
    by_date = OrderedDict()
    for a in articles:
        d = a["date"] or "Unknown"
        if d not in by_date:
            by_date[d] = []
        if len(by_date[d]) < top_n:
            by_date[d].append(a)
    return by_date


@st.cache_data(ttl=3600)
def fetch_india_news():
    """Fetch India fintech news. Returns OrderedDict of date -> top 5 articles."""
    articles = _fetch_rss(INDIA_QUERIES, {"hl": "en-IN", "gl": "IN", "ceid": "IN:en"})
    return _group_by_date(articles, top_n=5)


@st.cache_data(ttl=3600)
def fetch_global_news():
    """Fetch Global fintech news. Returns OrderedDict of date -> top 5 articles."""
    articles = _fetch_rss(GLOBAL_QUERIES, {"hl": "en", "gl": "US", "ceid": "US:en"})
    return _group_by_date(articles, top_n=5)
