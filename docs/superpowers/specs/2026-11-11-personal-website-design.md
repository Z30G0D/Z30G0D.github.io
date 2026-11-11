# Personal website

A plain personal homepage for Tomer Nahshon. The bio, two projects, and the writing sit on one page with equal weight. The visual design is a single column of black text on white.

The site is static HTML and CSS. Nothing is built or generated when the site is viewed.

## Pages and content

Every page has the same header on one line: the name **Tomer Nahshon**, then a link labeled **GitHub** to https://github.com/Z30G0D. The name links to the homepage. From `index.html` that href is `index.html`. From a post it is `../index.html`.

### Homepage

`index.html` is one column, in this order.

**Bio.** This exact placeholder, which is meant to be replaced later:

> Tomer Nahshon. This paragraph is a placeholder.

**Projects.** Two entries. The name is a link. The sentence under it is the description.

- [japanese_vq_vae](https://github.com/Z30G0D/japanese_vq_vae) — rebuilding a 2018 VAE project on handwritten hiragana as a VQ-VAE with a class-conditional transformer prior.
- [chicken_simulator](https://github.com/Z30G0D/chicken_simulator) — an interactive explainer of why salting a chicken breast from height gives even coverage.

**Writing.** Five posts, newest first. Each line is the title (a link to the post page) and the publish date.

| Title | Date | Page |
| --- | --- | --- |
| Partial Correlation Vs. Conditional Mutual Information | 9 Apr 2020 | `posts/partial-correlation.html` |
| Computer made Japanese letters through Variational Autoencoder | 9 Nov 2018 | `posts/japanese-letters.html` |
| Spectral Clustering From Scratch | 15 Jul 2018 | `posts/spectral-clustering.html` |
| The uncanny resemblance — Probabilistic Graphical Models and Machine Learning | 1 Jul 2018 | `posts/graphical-models.html` |
| A simple object detection Convolutional neural network using Tensorflow | 3 Apr 2018 | `posts/object-detection.html` |

### Post page

Each post page shows the shared header, the title as an `h1`, the date directly under the title, and the article. The article contains the headings, paragraphs, lists, code, figures, and captions from the Medium post.

## Visual design

One stylesheet, `css/site.css`, is linked from every page.

- Background `#ffffff`. Text `#000000`. Links are the same black and underlined.
- Font stack: `-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif`. Body size `1rem`, line-height `1.6`.
- The column is `max-width: 40rem`, centered, with `1.25rem` of padding on the body.
- The post title is an `h1` at `1.5rem` in the same font. Section titles (Bio, Projects, Writing) are `h2` elements at `1.25rem`.
- Projects are the linked name, then the description as a paragraph.
- The writing list is a `ul` inside an element with `id="writing"`. Each item is the linked title, then the date. Lists and `hr` use the browser’s default markers and rules.
- Code (`pre`) uses `ui-monospace, SFMono-Regular, Menlo, Consolas, monospace` on a `#f4f4f4` background, with the text allowed to scroll sideways inside the block.
- Images are at most the column width. Captions sit under their figures.
- A narrow window uses the same column. The padding keeps the text on screen. There is no second layout.

## Files

```
index.html
css/site.css
posts/partial-correlation.html
posts/japanese-letters.html
posts/spectral-clustering.html
posts/graphical-models.html
posts/object-detection.html
images/<slug>/<n>.<ext>
scripts/import_medium.py
```

`<slug>` is the post filename without `.html`. Images are numbered from `01` in document order. The extension comes from the source URL (`png`, `jpg`, `jpeg`, `gif`, or `webp`). If the URL has none, it comes from the response `Content-Type`. Any other type is a failed download. The `src` on each image is a relative path such as `../images/partial-correlation/01.png`.

The header markup is copied into each HTML file. There is no template engine and no build step for viewing the site.

## Importing the Medium posts

`scripts/import_medium.py` runs once, by hand. It uses Python 3 and the standard library only. The site never calls it and never contacts Medium again.

It reads `https://medium.com/feed/@tomernahshon` and takes these five items, matched by title. For each item it keeps only these elements from the RSS `content:encoded` HTML: `p`, `br`, `strong`, `em`, `a`, `ol`, `li`, `h3`, `h4`, `hr`, `pre`, `figure`, `figcaption`, `img`. Everything else is dropped, including Medium class names, scripts, and tracking parameters on links. Link destinations are kept.

The homepage shell — header, bio, and projects — is written by hand before the script runs. The script does not create or edit those parts. The writing section is an `h2` followed by a `ul` inside an element with `id="writing"`. The script replaces that `ul` and leaves the heading.

It downloads every image from its `src` before writing any post. Post files are written only after all five posts and all of their images have downloaded. If the feed cannot be read, a title is missing, a post body is missing, any image fails, or `index.html` is missing, the script exits with an error, writes none of the post files, and leaves the homepage list unchanged.

On success it writes the five post pages and replaces the writing list on the homepage, in the order and with the dates in the table above. Dates are rendered as `9 Apr 2020`.

## Adding a post later

1. Copy an existing file in `posts/` and replace the title, date, and body.
2. Put that post's images in a new `images/<slug>/` folder and point the `img` tags at them.
3. Add a line at the top of the writing list on the homepage.

The import script is not used for this.

## Checks

Open the site in a browser and confirm:

- The homepage shows the placeholder bio, then the two projects, then the five posts newest-first.
- `japanese_vq_vae` opens https://github.com/Z30G0D/japanese_vq_vae and `chicken_simulator` opens https://github.com/Z30G0D/chicken_simulator.
- The header GitHub link opens https://github.com/Z30G0D.
- Each post shows its title, date, text, code, and images loaded from `images/`. The name in the header returns to the homepage.
- Image `src` values point at local files.
- At a viewport width of 375px, the single column stays intact and the text stays inside the screen.

## Out of scope

Hosting, a custom domain, RSS, tags, search, comments, analytics, a separate projects or blog page, and any later sync with Medium.
