from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

CONTENT = "{http://purl.org/rss/1.0/modules/content/}encoded"

SLUG_BY_TITLE = {
    "Partial Correlation Vs. Conditional Mutual Information": "partial-correlation",
    "Computer made Japanese letters through Variational Autoencoder": "japanese-letters",
    "Spectral Clustering From Scratch": "spectral-clustering",
    "The uncanny resemblance — Probabilistic Graphical Models and Machine Learning": "graphical-models",
    "A simple object detection Convolutional neural network using Tensorflow": "object-detection",
}


class FeedImportError(Exception):
    pass


@dataclass(frozen=True)
class Post:
    title: str
    published: datetime
    slug: str
    html: str


def format_date(published: datetime) -> str:
    utc = published.astimezone(timezone.utc)
    return f"{utc.day} {utc.strftime('%b')} {utc.year}"


def parse_feed(xml_text: str) -> list[Post]:
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        raise FeedImportError("feed could not be read") from exc
    found: dict[str, Post] = {}
    for item in root.iter("item"):
        title_el = item.find("title")
        date_el = item.find("pubDate")
        body_el = item.find(CONTENT)
        title = (title_el.text or "").strip() if title_el is not None else ""
        if title not in SLUG_BY_TITLE:
            continue
        if date_el is None or not (date_el.text or "").strip():
            raise FeedImportError(f"missing date for {title}")
        body = body_el.text if body_el is not None and body_el.text else ""
        if not body.strip():
            raise FeedImportError(f"missing body for {title}")
        published = parsedate_to_datetime(date_el.text)
        if published.tzinfo is None:
            published = published.replace(tzinfo=timezone.utc)
        found[title] = Post(title, published, SLUG_BY_TITLE[title], body)
    missing = [title for title in SLUG_BY_TITLE if title not in found]
    if missing:
        raise FeedImportError(f"missing title: {missing[0]}")
    posts = list(found.values())
    posts.sort(key=lambda post: post.published, reverse=True)
    return posts
