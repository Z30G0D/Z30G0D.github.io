import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from import_medium import FeedImportError, format_date, parse_feed


TITLES = {
    "partial-correlation": (
        "Partial Correlation Vs. Conditional Mutual Information",
        "Thu, 09 Apr 2020 09:14:09 GMT",
        "9 Apr 2020",
    ),
    "japanese-letters": (
        "Computer made Japanese letters through Variational Autoencoder",
        "Fri, 09 Nov 2018 15:35:17 GMT",
        "9 Nov 2018",
    ),
    "spectral-clustering": (
        "Spectral Clustering From Scratch",
        "Sun, 15 Jul 2018 09:43:13 GMT",
        "15 Jul 2018",
    ),
    "graphical-models": (
        "The uncanny resemblance — Probabilistic Graphical Models and Machine Learning",
        "Sun, 01 Jul 2018 08:22:54 GMT",
        "1 Jul 2018",
    ),
    "object-detection": (
        "A simple object detection Convolutional neural network using Tensorflow",
        "Tue, 03 Apr 2018 14:57:56 GMT",
        "3 Apr 2018",
    ),
}


def item(title, pub_date, body):
    return (
        "<item>"
        f"<title>{title}</title>"
        f"<pubDate>{pub_date}</pubDate>"
        f"<content:encoded><![CDATA[{body}]]></content:encoded>"
        "</item>"
    )


def feed_xml(items):
    body = "".join(items)
    return (
        '<?xml version="1.0"?>'
        '<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/">'
        f"<channel>{body}</channel></rss>"
    )


def five_items(body="<p>ok</p>"):
    return [
        item(title, pub_date, body)
        for _slug, (title, pub_date, _date) in TITLES.items()
    ]


class ParseFeedTest(unittest.TestCase):
    def test_returns_five_posts_newest_first(self):
        xml = feed_xml(
            list(reversed(five_items()))
            + [item("Not on the site", "Mon, 01 Jan 2024 00:00:00 GMT", "<p>nope</p>")]
        )
        posts = parse_feed(xml)
        self.assertEqual([post.slug for post in posts], list(TITLES))
        for post, (title, _pub, date) in zip(posts, TITLES.values()):
            self.assertEqual(post.title, title)
            self.assertEqual(post.html, "<p>ok</p>")
            self.assertEqual(format_date(post.published), date)

    def test_missing_title_raises(self):
        xml = feed_xml(five_items()[:-1])
        with self.assertRaises(FeedImportError):
            parse_feed(xml)

    def test_empty_body_raises(self):
        items = five_items()
        items[0] = item(TITLES["partial-correlation"][0], TITLES["partial-correlation"][1], "   ")
        with self.assertRaises(FeedImportError):
            parse_feed(feed_xml(items))

    def test_malformed_xml_raises(self):
        with self.assertRaises(FeedImportError):
            parse_feed("<rss")


if __name__ == "__main__":
    unittest.main()
