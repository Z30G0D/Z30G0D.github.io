import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from import_medium import (
    FeedImportError,
    Post,
    clean_article,
    format_date,
    image_sources,
    parse_feed,
    render_post,
    replace_writing_list,
)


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


class CleanArticleTest(unittest.TestCase):
    def test_unwraps_unknown_tags_and_drops_script(self):
        raw = '<div><p>Hello <strong>there</strong></p><script>alert(1)</script><p class="x">Next</p></div>'
        self.assertEqual(
            clean_article(raw, {}),
            "<p>Hello <strong>there</strong></p><p>Next</p>",
        )

    def test_strips_tracking_and_keeps_other_query_keys(self):
        raw = '<a href="https://example.com/post?source=rss-1&keep=2">Link</a>'
        self.assertEqual(
            clean_article(raw, {}),
            '<a href="https://example.com/post?keep=2">Link</a>',
        )

    def test_drops_source_when_it_is_the_only_query_key(self):
        raw = '<a href="https://example.com/post?source=rss-1">Link</a>'
        self.assertEqual(
            clean_article(raw, {}),
            '<a href="https://example.com/post">Link</a>',
        )

    def test_rewrites_figure_image(self):
        raw = '<figure><img src="https://cdn.example/a.png" alt="chart"><figcaption>Cap</figcaption></figure>'
        got = clean_article(raw, {"https://cdn.example/a.png": "../images/partial-correlation/01.png"})
        self.assertEqual(
            got,
            '<figure><img src="../images/partial-correlation/01.png" alt="chart"><figcaption>Cap</figcaption></figure>',
        )

    def test_missing_image_mapping_raises(self):
        with self.assertRaises(FeedImportError):
            clean_article('<img src="https://cdn.example/a.png">', {})

    def test_keeps_code_lists_and_headings(self):
        raw = "<ol><li>One</li></ol><pre>x = 1</pre><hr><br><h3>H</h3><h4>S</h4><em>e</em>"
        self.assertEqual(clean_article(raw, {}), raw)

    def test_image_sources_keep_document_order_and_repeats(self):
        raw = '<p><img src="https://cdn.example/a.png"></p><img src="https://cdn.example/a.png"><img src="https://cdn.example/b">'
        self.assertEqual(
            image_sources(raw),
            ["https://cdn.example/a.png", "https://cdn.example/a.png", "https://cdn.example/b"],
        )


class RenderTest(unittest.TestCase):
    def post(self):
        return Post(
            "Partial Correlation Vs. Conditional Mutual Information",
            datetime(2020, 4, 9, tzinfo=timezone.utc),
            "partial-correlation",
            "<p>ok</p>",
        )

    def test_render_post_document(self):
        page = render_post(self.post(), "<p>Hello</p>")
        self.assertIn("<title>Partial Correlation Vs. Conditional Mutual Information</title>", page)
        self.assertIn('href="../css/site.css"', page)
        self.assertIn('<a href="../index.html">Tomer Nahshon</a>', page)
        self.assertIn('<a href="https://github.com/Z30G0D">GitHub</a>', page)
        self.assertLess(
            page.index('<a href="../index.html">Tomer Nahshon</a>'),
            page.index('<a href="https://github.com/Z30G0D">GitHub</a>'),
        )
        self.assertIn("<h1>Partial Correlation Vs. Conditional Mutual Information</h1>", page)
        self.assertIn("<p>9 Apr 2020</p>", page)
        self.assertIn("<article>\n<p>Hello</p>\n    </article>", page)

    def test_replace_writing_list(self):
        index = """<section id="bio"><p>Tomer Nahshon. This paragraph is a placeholder.</p></section>
    <section id="writing">
      <h2>Writing</h2>
      <ul>
      </ul>
    </section>"""
        updated = replace_writing_list(index, [self.post()])
        self.assertIn("Tomer Nahshon. This paragraph is a placeholder.", updated)
        self.assertIn("<h2>Writing</h2>", updated)
        self.assertIn(
            '<li><a href="posts/partial-correlation.html">Partial Correlation Vs. Conditional Mutual Information</a> 9 Apr 2020</li>',
            updated,
        )
        self.assertNotIn("<ul>\n      </ul>", updated)

    def test_missing_writing_list_raises(self):
        with self.assertRaises(FeedImportError):
            replace_writing_list("<p>no list</p>", [self.post()])


if __name__ == "__main__":
    unittest.main()
