"""Tier 0 zero-cost signal collectors."""

from ghostlsd.collectors.base import BaseCollector, CollectorResult, persist_collector_result
from ghostlsd.collectors.bing_suggest import BingSuggestCollector
from ghostlsd.collectors.google_suggest import GoogleSuggestCollector
from ghostlsd.collectors.hn_algolia import HnAlgoliaCollector
from ghostlsd.collectors.modifiers import (
    ALPHABET_MODIFIERS,
    EDITORIAL_MODIFIERS,
    expand_seed_queries,
)
from ghostlsd.collectors.trends_rss import TrendsRssCollector
from ghostlsd.collectors.wikimedia import WikimediaCollector

__all__ = [
    "ALPHABET_MODIFIERS",
    "BaseCollector",
    "BingSuggestCollector",
    "CollectorResult",
    "EDITORIAL_MODIFIERS",
    "GoogleSuggestCollector",
    "HnAlgoliaCollector",
    "TrendsRssCollector",
    "WikimediaCollector",
    "expand_seed_queries",
    "persist_collector_result",
]
