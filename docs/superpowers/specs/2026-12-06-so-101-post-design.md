# SO-101 post

Add one first-person post about building an SO-101 and taking the 2026 ETH Zurich Robot Learning course. The homepage gains one title-and-date line in the existing blog list.

## Homepage

The blog list keeps the two project lines first. The new line is the first dated item, before Partial Correlation:

```html
<li><a href="posts/so-101.html">Building an SO-101</a> 6 Dec 2026</li>
```

No new homepage section. No one-line description on the homepage. The homepage email stays `tomer@nahshon.net`.

## Post

`posts/so-101.html` uses the same header, `h1`, date line, and `article` as the existing posts. The stylesheet link is `../css/site.css`.

Title: **Building an SO-101**. Date line: **6 Dec 2026**.

The article is these paragraphs, in this order. Photo and video figures sit where marked.

> I started in computer vision, then worked through the 2026 ETH Zurich Robot Learning course, and then built the hardware. Collecting my own demonstrations on a physical arm makes distribution shift and messy real-world dynamics obvious. The repos are still work in progress.

> I sourced the parts from the [SO-101 page on Hugging Face](https://huggingface.co/docs/lerobot/so101) and used that page for the printed parts and the assembly. These are the pieces I had on the table.

Then five figures, full column width, in this order. Copy the files from `/Users/tomernahshon/Downloads/SO-101 assmebly` and rename them:

| File | Source | Caption and alt text |
| --- | --- | --- |
| `images/so-101/01.jpg` | `5814426884975039142.jpg` | Printed parts |
| `images/so-101/02.jpg` | `5814426884975039141.jpg` | Table clamps |
| `images/so-101/03.jpg` | `5814426884975039140.jpg` | 12V power supply |
| `images/so-101/04.jpg` | `5814426884975039155.jpg` | USB webcam |
| `images/so-101/05.jpg` | `5814426884975039156.jpg` | Camera board |

Each figure is `<figure><img ...><figcaption>...</figcaption></figure>`. Do not copy the bill of materials or the joint-by-joint instructions. Do not name parts that are not in these photos.

> The course work is a personal clone of the ETH material, not the official repository. The code and teleoperation experiments are in [ethz-robotics-ml-2026](https://github.com/Z30G0D/ethz-robotics-ml-2026). My notes on imitation learning, reinforcement learning, diffusion and flow policies, and vision-language-action models are in [ethz-robotics-ml-2026-notes](https://github.com/Z30G0D/ethz-robotics-ml-2026-notes). I used the arm for teleoperation and imitation-learning experiments while taking the notes. The course page is [cvg.ethz.ch/lectures/Robot-Learning](https://cvg.ethz.ch/lectures/Robot-Learning/).

Then three videos, in this order, each in a `figure` with a `figcaption`:

| File | Source | Caption |
| --- | --- | --- |
| `videos/so-101/phone-2026-08-30.mp4` | `assets/PXL_20260830_133239585~2.mp4` in `Z30G0D/ethz-robotics-ml-2026` | Phone clip, 30 Aug 2026 |
| `videos/so-101/phone-2026-11-08.mp4` | `assets/PXL_20261108_091225826~2.mp4` in that repo | Phone clip, 8 Nov 2026 |
| `videos/so-101/wrist-teleop.mp4` | `assets/teleop_wrist.mov` in that repo, converted to mp4 | Wrist teleop |

Each player is `<video controls src="../videos/so-101/...">`. The `.mov` is converted so the page can play it. The page does not load media from GitHub.

There is no homework-by-homework recap. The LinkedIn wording is a source for the story, not text to paste.

The article ends with:

> For comments: zeogod@gmail.com

## Stylesheet

Add this rule to `css/site.css`. Leave the existing `img` rule as it is.

```css
video {
  max-width: 100%;
  height: auto;
}
```

## Importer

`replace_writing_list` currently drops every list item whose link starts with `posts/`, then writes the Medium posts back. Change it so a `posts/` item stays when its slug is not one of the imported Medium slugs. Re-running the importer must keep the SO-101 line and must not rewrite `posts/so-101.html`. Do not run the importer for this post.

## Checks

- The blog list shows the new line after the two project lines and before the 9 Apr 2020 post.
- The post shows the five photos in the table order and three video players with controls. The clips do not autoplay.
- The Hugging Face page, both repos, and the ETH course page are linked.
- At a viewport width of 375px, the page is one column and the media stays inside the screen.
- `python3 -m unittest tests/test_homepage.py tests/test_imported_site.py tests/test_import_medium.py` passes.

## Out of scope

Recapping the four homeworks, copying the notes onto this site, a new homepage section, changing `tomer@nahshon.net` on the homepage, and running the Medium importer.
