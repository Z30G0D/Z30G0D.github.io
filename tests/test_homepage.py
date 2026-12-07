import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class HomepageTest(unittest.TestCase):
    def test_shell(self):
        text = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("<title>Tomer Nahshon</title>", text)
        self.assertIn('href="css/site.css?v=3"', text)
        self.assertIn('<a href="index.html">Tomer Nahshon</a>', text)
        self.assertIn('<a href="https://github.com/Z30G0D">GitHub</a>', text)
        self.assertLess(
            text.index('<a href="index.html">Tomer Nahshon</a>'),
            text.index('<a href="https://github.com/Z30G0D">GitHub</a>'),
        )
        self.assertIn('<img class="portrait" src="images/tomer.jpg" alt="Tomer Nahshon">', text)
        self.assertIn("<h2>Bio</h2>", text)
        self.assertLess(
            text.index('<img class="portrait" src="images/tomer.jpg" alt="Tomer Nahshon">'),
            text.index("<h2>Bio</h2>"),
        )
        bio = (
            "<p>I work on machine learning and computer vision, including bioacoustics with Deep Voice. "
            "With Deep Voice, I was on the team that won the jury award and placed second at BioDCASE 2026 "
            "for detecting Antarctic whale calls, and the code is open source.</p>"
        )
        self.assertIn(bio, text)
        self.assertNotIn("This paragraph is a placeholder.", text)
        self.assertIn('<p>Computer vision and algorithm developer<br>習うより慣れ<a href="#note">*</a></p>', text)
        self.assertNotIn("The Institute", text)
        self.assertIn('<p id="note">* 習うより慣れ, narau yori nare: practice is better than study.</p>', text)
        self.assertGreater(text.index('id="note"'), text.index('id="talks"'))
        self.assertIn('<a href="mailto:tomer@nahshon.net">tomer@nahshon.net</a>', text)
        self.assertIn(
            '<p><a href="https://github.com/Z30G0D">GitHub</a> / '
            '<a href="https://www.linkedin.com/in/tomer-nahshon-152030144/">LinkedIn</a></p>',
            text,
        )
        self.assertLess(text.index('class="intro"'), text.index(bio))
        self.assertIn('id="blog"', text)
        self.assertIn("<h2>Blog</h2>", text)
        self.assertNotIn("<h2>Projects</h2>", text)
        self.assertNotIn("<h2>Writing</h2>", text)
        self.assertIn(
            '<li><a href="https://github.com/Z30G0D/japanese_vq_vae">japanese_vq_vae</a> rebuilding a 2018 VAE project on handwritten hiragana as a VQ-VAE with a class-conditional transformer prior. 9 Nov 2026</li>',
            text,
        )
        self.assertIn(
            '<li><a href="https://github.com/Z30G0D/chicken_simulator">chicken_simulator</a> an interactive explainer of why salting a chicken breast from height gives even coverage. 22 Jun 2026</li>',
            text,
        )
        self.assertIn(
            '<p>Noam Bressler, Michael Faran, Amit Galor, Michael Moshe Michelashvili, Tomer Nachshon, and Noa Weiss. <a href="https://arxiv.org/abs/2311.04343">Soundbay: Deep Learning Framework for Marine Mammals and Bioacoustic Research</a>. arXiv:2311.04343, 2023.</p>',
            text,
        )
        self.assertIn('id="talks"', text)
        self.assertIn("<h2>Talks and articles</h2>", text)
        self.assertLess(text.index('id="talks"'), text.index("arxiv.org/abs/2311.04343"))
        self.assertLess(text.index("arxiv.org/abs/2311.04343"), text.index('id="note"'))
        self.assertIn(
            '<a href="https://biodcase.github.io/workshop2026/">Drawing Boxes in the Deep - Spectrogram Object detection for Antarctic Whale Calls</a>',
            text,
        )
        self.assertIn("<p>poster at the BioDCASE Workshop, 23 Oct 2026.</p>", text)
        self.assertIn(
            '<p>With Deep Voice we placed second overall and won the jury award for the technical report. <a href="https://biodcase.github.io/challenge2026/task2-results">Task 2 results</a>.</p>',
            text,
        )
        self.assertLess(text.index('id="talks"'), text.index("challenge2026/task2-results"))
        self.assertLess(text.index('id="blog"'), text.index('id="talks"'))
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
        self.assertIn("video {\n  max-width: 100%;\n  height: auto;\n}", css)

    def test_so101_post(self):
        index = (ROOT / "index.html").read_text(encoding="utf-8")
        line = '<li><a href="posts/so-101.html">Building an SO-101</a> 6 Dec 2026</li>'
        self.assertIn(line, index)
        self.assertLess(index.index(line), index.index("japanese_vq_vae"))
        self.assertLess(index.index("japanese_vq_vae"), index.index("chicken_simulator"))
        self.assertLess(index.index("chicken_simulator"), index.index("posts/partial-correlation.html"))
        self.assertIn('href="mailto:tomer@nahshon.net"', index)
        page = (ROOT / "posts" / "so-101.html").read_text(encoding="utf-8")
        self.assertIn("<title>Building an SO-101</title>", page)
        self.assertIn("<h1>Building an SO-101</h1>", page)
        self.assertIn("<p>6 Dec 2026</p>", page)
        self.assertIn('href="../css/site.css"', page)
        self.assertIn('<a href="../index.html">Tomer Nahshon</a>', page)
        photos = [
            ("01.jpg", "Printed parts"),
            ("02.jpg", "Table clamps"),
            ("03.jpg", "12V power supply"),
            ("04.jpg", "USB webcam"),
            ("05.jpg", "Camera board"),
        ]
        last = 0
        for name, caption in photos:
            needle = f'<img src="../images/so-101/{name}" alt="{caption}"><figcaption>{caption}</figcaption>'
            self.assertIn(needle, page)
            self.assertLess(last, page.index(needle))
            last = page.index(needle)
            self.assertTrue((ROOT / "images" / "so-101" / name).is_file())
        stills = [
            ("06.jpg", "Phone clip, 30 Aug 2026"),
            ("07.jpg", "Phone clip, 8 Nov 2026"),
            ("08.jpg", "Wrist teleop"),
        ]
        for name, caption in stills:
            needle = f'<img src="../images/so-101/{name}" alt="{caption}"><figcaption>{caption}</figcaption>'
            self.assertIn(needle, page)
            self.assertLess(last, page.index(needle))
            last = page.index(needle)
            self.assertTrue((ROOT / "images" / "so-101" / name).is_file())
        self.assertNotIn("<video", page)
        self.assertNotIn("github.com/Z30G0D/ethz-robotics-ml-2026/assets", page)
        self.assertIn('href="https://huggingface.co/docs/lerobot/so101"', page)
        self.assertIn('href="https://github.com/Z30G0D/ethz-robotics-ml-2026"', page)
        self.assertIn('href="https://github.com/Z30G0D/ethz-robotics-ml-2026-notes"', page)
        self.assertIn('href="https://cvg.ethz.ch/lectures/Robot-Learning/"', page)
        self.assertIn("<p>For comments: zeogod@gmail.com</p>", page)
        self.assertNotIn("Homework 1", page)

    def test_gaussian_splatting_post(self):
        index = (ROOT / "index.html").read_text(encoding="utf-8")
        line = '<li><a href="posts/gaussian-splatting.html">Gaussian splatting</a> May 2024</li>'
        self.assertIn(line, index)
        self.assertLess(index.index("chicken_simulator"), index.index("posts/diffusion-blocks.html"))
        self.assertLess(index.index("posts/diffusion-blocks.html"), index.index(line))
        self.assertLess(index.index(line), index.index("posts/partial-correlation.html"))
        page = (ROOT / "posts" / "gaussian-splatting.html").read_text(encoding="utf-8")
        self.assertIn("<title>Gaussian splatting</title>", page)
        self.assertIn("<h1>Gaussian splatting</h1>", page)
        self.assertIn("<p>May 2024</p>", page)
        self.assertIn("I went to Japan — my fourth time, not that I'm counting — and filmed this lantern, a 灯篭 (tōrō), in Nara.", page)
        self.assertIn('href="https://github.com/graphdeco-inria/gaussian-splatting"', page)
        self.assertIn('href="https://github.com/Z30G0D/gaussian-splatting"', page)
        self.assertIn("It could be better, but I'm happy with the result.", page)
        videos = [
            ("shortest-clip.mp4", "The clip"),
            ("point-cloud.mp4", "Point cloud"),
        ]
        last = 0
        for name, caption in videos:
            needle = f'<video controls src="../videos/gaussian-splatting/{name}"></video><figcaption>{caption}</figcaption>'
            self.assertIn(needle, page)
            self.assertLess(last, page.index(needle))
            last = page.index(needle)
            self.assertTrue((ROOT / "videos" / "gaussian-splatting" / name).is_file())
        self.assertNotIn("autoplay", page)
        self.assertIn("<p>For comments: zeogod@gmail.com</p>", page)

    def test_diffusion_blocks_post(self):
        index = (ROOT / "index.html").read_text(encoding="utf-8")
        line = '<li><a href="posts/diffusion-blocks.html">DiffusionBlocks</a> 2 Jun 2026</li>'
        self.assertIn(line, index)
        self.assertLess(index.index("chicken_simulator"), index.index(line))
        self.assertLess(index.index(line), index.index("posts/gaussian-splatting.html"))
        page = (ROOT / "posts" / "diffusion-blocks.html").read_text(encoding="utf-8")
        self.assertIn("<title>DiffusionBlocks</title>", page)
        self.assertIn("<h1>DiffusionBlocks</h1>", page)
        self.assertIn("<p>2 Jun 2026</p>", page)
        self.assertIn('href="https://arxiv.org/abs/2506.14202"', page)
        self.assertIn('href="https://github.com/Z30G0D/DiffusionBlocks/tree/main/mini_example"', page)
        self.assertIn("The agent did about 90% of the work.", page)
        figures = [
            ("01.png", "A standard network needs backpropagation through every layer. DiffusionBlocks trains each block on its own noise range."),
            ("02.png", "Training and inference, for a standard network and for DiffusionBlocks."),
            ("03.png", "On the MNIST MLP, accuracy rises and per-step memory falls as the number of blocks grows."),
        ]
        last = 0
        for name, caption in figures:
            needle = f'<img src="../images/diffusion-blocks/{name}" alt="'
            self.assertIn(needle, page)
            self.assertIn(f"<figcaption>{caption}</figcaption>", page)
            self.assertLess(last, page.index(needle))
            last = page.index(needle)
            self.assertTrue((ROOT / "images" / "diffusion-blocks" / name).is_file())
        self.assertIn("<p>For comments: zeogod@gmail.com</p>", page)


if __name__ == "__main__":
    unittest.main()
