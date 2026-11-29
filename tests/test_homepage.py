import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class HomepageTest(unittest.TestCase):
    def test_shell(self):
        text = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("<title>Tomer Nahshon</title>", text)
        self.assertIn('href="css/site.css"', text)
        self.assertIn('<a href="index.html">Tomer Nahshon</a>', text)
        self.assertIn('<a href="https://github.com/Z30G0D">GitHub</a>', text)
        self.assertLess(
            text.index('<a href="index.html">Tomer Nahshon</a>'),
            text.index('<a href="https://github.com/Z30G0D">GitHub</a>'),
        )
        self.assertIn("<h2>Bio</h2>", text)
        bio = (
            "<p>I work on machine learning and computer vision, including bioacoustics with Deep Voice. "
            "With Deep Voice, I was on the team that won the jury award and placed second at BioDCASE 2026 "
            "for detecting Antarctic whale calls, and the code is open source.</p>"
        )
        self.assertIn(bio, text)
        self.assertNotIn("This paragraph is a placeholder.", text)
        contact = (
            '<p><a href="https://github.com/Z30G0D">GitHub</a> '
            '<a href="https://www.linkedin.com/in/tomer-nahshon-152030144/">LinkedIn</a></p>'
        )
        self.assertIn(contact, text)
        self.assertLess(text.index(bio), text.index(contact))
        self.assertIn("<h2>Projects</h2>", text)
        self.assertIn(
            '<a href="https://github.com/Z30G0D/japanese_vq_vae">japanese_vq_vae</a>',
            text,
        )
        self.assertIn(
            "<p>rebuilding a 2018 VAE project on handwritten hiragana as a VQ-VAE with a class-conditional transformer prior.</p>",
            text,
        )
        self.assertIn(
            '<a href="https://github.com/Z30G0D/chicken_simulator">chicken_simulator</a>',
            text,
        )
        self.assertIn(
            "<p>an interactive explainer of why salting a chicken breast from height gives even coverage.</p>",
            text,
        )
        self.assertIn('id="writing"', text)
        self.assertIn("<h2>Writing</h2>", text)
        self.assertIn("<ul>", text)

    def test_css(self):
        css = (ROOT / "css/site.css").read_text(encoding="utf-8")
        self.assertIn("background: #ffffff;", css)
        self.assertIn("color: #000000;", css)
        self.assertIn(
            'font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;',
            css,
        )
        self.assertIn("font-size: 1rem;", css)
        self.assertIn("line-height: 1.6;", css)
        self.assertIn("max-width: 40rem;", css)
        self.assertIn("padding: 1.25rem;", css)
        self.assertIn("margin: 0 auto;", css)
        self.assertIn("overflow-wrap: break-word;", css)
        self.assertIn("text-decoration: underline;", css)
        self.assertIn("h1 {\n  font-size: 1.5rem;\n}", css)
        self.assertIn("h2 {\n  font-size: 1.25rem;\n}", css)
        self.assertIn(
            "pre {\n  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;\n  background: #f4f4f4;\n  overflow-x: auto;\n}",
            css,
        )
        self.assertIn("img {\n  max-width: 100%;\n  height: auto;\n}", css)


if __name__ == "__main__":
    unittest.main()
