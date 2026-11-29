# Homepage bio

Replace the homepage placeholder with a two-sentence first-person bio and a contact line. The rest of the site stays as it is.

## Homepage content

The header stays one line: **Tomer Nahshon** linking to `index.html`, then **GitHub** linking to https://github.com/Z30G0D.

The Bio section is the heading **Bio**, then this paragraph:

> I work on machine learning and computer vision, including bioacoustics with Deep Voice. With Deep Voice, I was on the team that won the jury award and placed second at BioDCASE 2026 for detecting Antarctic whale calls, and the code is open source.

The next paragraph is the contact line: **GitHub** linking to https://github.com/Z30G0D, then a space, then **LinkedIn** linking to https://www.linkedin.com/in/tomer-nahshon-152030144/.

Projects and Writing stay as they are, including the two project links and the five posts.

## Markup

Inside `section id="bio"`:

```html
<h2>Bio</h2>
<p>I work on machine learning and computer vision, including bioacoustics with Deep Voice. With Deep Voice, I was on the team that won the jury award and placed second at BioDCASE 2026 for detecting Antarctic whale calls, and the code is open source.</p>
<p><a href="https://github.com/Z30G0D">GitHub</a> <a href="https://www.linkedin.com/in/tomer-nahshon-152030144/">LinkedIn</a></p>
```

## Visual treatment

The sentences use the existing body type. The contact links are the existing underlined black links, on one line, separated by a space. No new heading, color, or rule. `css/site.css` is unchanged.

## Files

`index.html` is the only page that changes. `tests/test_homepage.py` expects the new paragraph and both contact links, and it no longer expects `Tomer Nahshon. This paragraph is a placeholder.`

Post pages, the stylesheet, and the importer do not change.

## Checks

Open the homepage and confirm:

- The bio is the two sentences above.
- The contact line’s GitHub link opens https://github.com/Z30G0D and its LinkedIn link opens https://www.linkedin.com/in/tomer-nahshon-152030144/.
- The header GitHub link still opens https://github.com/Z30G0D.
- The two projects and five posts are still listed.
- At a viewport width of 375px, the page is still one column and the text stays inside the screen.

Run `python3 -m unittest tests/test_homepage.py -v`. Expected: pass.

## Out of scope

LimitlessCNC, Grin, degrees, languages, a photo, new homepage sections, stylesheet changes, and edits to the post pages.
