# Homepage Bio Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the homepage placeholder with a two-sentence first-person bio and a GitHub and LinkedIn contact line.

**Architecture:** Edit `index.html` only. The existing stylesheet already styles the links, so no CSS change is required.

**Tech Stack:** HTML, `python3 -m unittest`.

## Global Constraints

- Header stays: Tomer Nahshon linking to `index.html`, then GitHub linking to `https://github.com/Z30G0D`.
- Bio paragraph is exactly: `I work on machine learning and computer vision, including bioacoustics with Deep Voice. With Deep Voice, I was on the team that won the jury award and placed second at BioDCASE 2026 for detecting Antarctic whale calls, and the code is open source.`
- The next paragraph is `<a href="https://github.com/Z30G0D">GitHub</a>` then a space then `<a href="https://www.linkedin.com/in/tomer-nahshon-152030144/">LinkedIn</a>`.
- Projects, Writing, post pages, and `css/site.css` stay unchanged.
- Out of scope: LimitlessCNC, Grin, degrees, languages, a photo, and new homepage sections.

## File structure

- Modify: `index.html` — bio paragraph and contact line.
- Modify: `tests/test_homepage.py` — expect the new copy and links.

---

### Task 1: Homepage bio and contact line

**Files:**
- Modify: `index.html`
- Modify: `tests/test_homepage.py`
- Test: `tests/test_homepage.py`

**Interfaces:**
- Consumes: the existing homepage shell and `css/site.css`.
- Produces: the bio paragraph and contact links specified above.

- [ ] **Step 1: Write the failing test**

In `test_shell`, replace the placeholder assertion with:

```python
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
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `python3 -m unittest tests/test_homepage.py -v`

Expected: FAIL because the placeholder is still present and the new paragraph is absent.

- [ ] **Step 3: Update the homepage**

Replace the placeholder paragraph in `index.html` with the bio paragraph and the contact paragraph from the spec.

- [ ] **Step 4: Run the tests**

Run: `python3 -m unittest tests/test_homepage.py tests/test_imported_site.py -v`

Expected: PASS.

- [ ] **Step 5: Check the page in a browser**

Serve the repo and open the homepage. Confirm the two sentences, both contact links, the header GitHub link, the two projects, and the five posts. At 375px width, `document.documentElement.scrollWidth <= document.documentElement.clientWidth` is true.

- [ ] **Step 6: Commit**

```bash
git add index.html tests/test_homepage.py
git commit -m "$(cat <<'EOF'
Replace the homepage placeholder with a first-person bio.

EOF
)"
```
