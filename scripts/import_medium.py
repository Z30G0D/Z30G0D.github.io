from __future__ import annotations

import html
import re
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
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


ALLOWED = {
    "p",
    "br",
    "strong",
    "em",
    "a",
    "ol",
    "li",
    "h3",
    "h4",
    "hr",
    "pre",
    "figure",
    "figcaption",
    "img",
}
VOID = {"br", "hr", "img"}
SKIP_CONTENT = {"script", "style"}
TRACKING_PARAMS = {
    "source",
    "utm_source",
    "utm_medium",
    "utm_campaign",
    "utm_content",
    "utm_term",
}


def strip_tracking(href: str) -> str:
    parts = urlsplit(href)
    query = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if key not in TRACKING_PARAMS
    ]
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment))


def image_sources(html_text: str) -> list[str]:
    found: list[str] = []

    class Collector(HTMLParser):
        def handle_starttag(self, tag, attrs):
            if tag.lower() != "img":
                return
            for key, value in attrs:
                if key.lower() == "src" and value:
                    found.append(value)

    Collector(convert_charrefs=True).feed(html_text)
    return found


class _Cleaner(HTMLParser):
    def __init__(self, image_srcs: dict[str, str]) -> None:
        super().__init__(convert_charrefs=True)
        self.image_srcs = image_srcs
        self.parts: list[str] = []
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if self.skip_depth:
            if tag in SKIP_CONTENT:
                self.skip_depth += 1
            return
        if tag in SKIP_CONTENT:
            self.skip_depth = 1
            return
        if tag not in ALLOWED:
            return
        attr_map = {key.lower(): value for key, value in attrs}
        if tag == "a":
            href = strip_tracking(attr_map.get("href", ""))
            self.parts.append(f'<a href="{html.escape(href, quote=True)}">')
            return
        if tag == "img":
            src = attr_map.get("src", "")
            if src not in self.image_srcs:
                raise FeedImportError(f"missing image mapping for {src}")
            new_src = self.image_srcs[src]
            alt = attr_map.get("alt")
            if alt is None:
                self.parts.append(f'<img src="{html.escape(new_src, quote=True)}">')
            else:
                self.parts.append(
                    f'<img src="{html.escape(new_src, quote=True)}" alt="{html.escape(alt, quote=True)}">'
                )
            return
        self.parts.append(f"<{tag}>")

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in SKIP_CONTENT and self.skip_depth:
            self.skip_depth -= 1
            return
        if self.skip_depth or tag in VOID or tag not in ALLOWED:
            return
        self.parts.append(f"</{tag}>")

    def handle_data(self, data):
        if self.skip_depth:
            return
        self.parts.append(html.escape(data))


def clean_article(html_text: str, image_srcs: dict[str, str]) -> str:
    cleaner = _Cleaner(image_srcs)
    cleaner.feed(html_text)
    cleaner.close()
    return "".join(cleaner.parts)


def render_post(post: Post, article_html: str) -> str:
    title = html.escape(post.title)
    date = html.escape(format_date(post.published))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link rel="stylesheet" href="../css/site.css">
</head>
<body>
  <header>
    <a href="../index.html">Tomer Nahshon</a>
    <a href="https://github.com/Z30G0D">GitHub</a>
  </header>
  <main>
    <h1>{title}</h1>
    <p>{date}</p>
    <article>
{article_html}
    </article>
  </main>
</body>
</html>
"""


def replace_writing_list(index_html: str, posts: list[Post]) -> str:
    lines = ["<ul>"]
    for post in posts:
        title = html.escape(post.title)
        lines.append(
            f'<li><a href="posts/{post.slug}.html">{title}</a> {format_date(post.published)}</li>'
        )
    lines.append("</ul>")
    replacement = "\n".join(lines)
    pattern = r'(<section id="writing">.*?<h2>Writing</h2>\s*)<ul>.*?</ul>'
    updated, count = re.subn(pattern, lambda match: match.group(1) + replacement, index_html, count=1, flags=re.S)
    if count != 1:
        raise FeedImportError("writing list not found")
    return updated
