import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

POSTS = [
    (
        "posts/partial-correlation.html",
        "Partial Correlation Vs. Conditional Mutual Information",
        "9 Apr 2020",
    ),
    (
        "posts/japanese-letters.html",
        "Computer made Japanese letters through Variational Autoencoder",
        "9 Nov 2018",
    ),
    (
        "posts/spectral-clustering.html",
        "Spectral Clustering From Scratch",
        "15 Jul 2018",
    ),
    (
        "posts/graphical-models.html",
        "The uncanny resemblance — Probabilistic Graphical Models and Machine Learning",
        "1 Jul 2018",
    ),
    (
        "posts/object-detection.html",
        "A simple object detection Convolutional neural network using Tensorflow",
        "3 Apr 2018",
    ),
]


class ImportedSiteTest(unittest.TestCase):
    def test_homepage_lists_posts_newest_first(self):
        index = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn(
            "<p>I work on machine learning and computer vision, including bioacoustics with Deep Voice. With Deep Voice, I was on the team that won the jury award and placed second at BioDCASE 2026 for detecting Antarctic whale calls, and the code is open source.</p>",
            index,
        )
        self.assertIn('href="https://github.com/Z30G0D/japanese_vq_vae"', index)
        self.assertIn('href="https://github.com/Z30G0D/chicken_simulator"', index)
        positions = []
        for href, title, date in POSTS:
            needle = f'<a href="{href}">{title}</a> {date}'
            self.assertIn(needle, index)
            positions.append(index.index(needle))
        self.assertEqual(positions, sorted(positions))

    def test_posts_use_local_images(self):
        for href, title, date in POSTS:
            page = (ROOT / href).read_text(encoding="utf-8")
            self.assertIn(f"<h1>{title}</h1>", page)
            self.assertIn(f"<p>{date}</p>", page)
            self.assertIn('<a href="../index.html">Tomer Nahshon</a>', page)
            self.assertIn('<a href="https://github.com/Z30G0D">GitHub</a>', page)
            self.assertIn('href="../css/site.css"', page)
            self.assertIn("<img ", page)
            for src in re.findall(r'<img[^>]+src="([^"]+)"', page):
                self.assertTrue(src.startswith("../images/"))
                self.assertNotIn("medium.com", src)
                self.assertTrue((ROOT / href).parent.joinpath(src).is_file())


if __name__ == "__main__":
    unittest.main()
