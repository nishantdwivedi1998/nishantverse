# NishantVerse

Personal learning website of [Nishant Dwivedi](https://www.linkedin.com/in/nishant-dwivedi-4a2036184): free, beginner-friendly courses on VLSI and semiconductors, computer architecture, AI/ML, SSD storage, programming, interview preparation and future technology.

**Live site:** https://nishantdwivedi1998.github.io/nishantverse/

## What's inside

- **7 courses → chapters → lessons.** Every lesson has a reading time, diagrams and images, key takeaways, a 3-question self-check quiz, previous/next navigation and a sidebar table of contents.
- **Progress tracking** in the visitor's own browser (`localStorage`, key `nv-progress`). Nothing is sent to a server.
- **Site-wide search** (`search.html` + generated `search-index.json`), a large **glossary**, **learning roadmaps** and a dated, sourced **news** page.

## How to edit content (no HTML needed)

All lesson text lives in plain text files under `content/`:

```
content/
  vlsi/course.txt          ← course title, blurb, intro text
  vlsi/01-basics.txt       ← one file per chapter (number = order)
  ...
  news.json                ← news items (date, title, summary, topic, sources, optional lesson link)
  glossary.txt             ← glossary terms: TERM | expansion | meaning | optional lesson id
```

Chapter file format:

```
# Chapter title
> One-line chapter summary

## lesson: Lesson title | lesson-slug
Lesson text in simple markdown: ### headings, - lists, 1. lists, | tables |, ```code```,
**bold**, *italic*, `code`, [links](https://...) and [links to lessons](@vlsi/mosfet).

!img key | caption          (key from content_images.json, files in assets/img/)
!svg name | caption         (diagram from diagrams.py)
!note text      !tip text

@takeaways
- point one
@quiz
? Question
- wrong option
+ right option (exactly one per question)
= short explanation
```

A broken `@course/slug` lesson link stops the build, so internal links can't silently break.

### Images and diagrams

- Images come from Wikimedia Commons (public domain or Creative Commons). Their file, size, licence, author and source page are listed in `content_images.json`, and every figure shows its credit.
- Diagrams in `diagrams.py` are drawn for this site as inline SVG.

### News

Add an item to `content/news.json` with a real source link. Never add news without a source. The page sorts items by date automatically.

## Build and publish

```bash
python3 build.py          # regenerates every .html page, search-index.json and sitemap.txt
python3 -m http.server    # preview at http://localhost:8000
git add -A && git commit -m "Update content" && git push   # GitHub Pages updates in ~1 minute
```

Portrait: the source image is `source-images/nishant-illustrated.png`; run `python3 prepare_photo.py` to regenerate the web versions (WebP/JPG avatar, OG image, favicons) in `assets/`.

`publish.py` is an optional helper that mirrors the built site to a second host. It reads its credentials from outside the repository and never stores them here.

Do not commit `__pycache__/` or `deployment-public.json`.

## Security

Anyone with the link can open and read the site. There is no login, and the contact form does not send data anywhere. Progress is stored only in the visitor's browser. Visitors cannot change the site: only the GitHub account that owns this repository can push updates to `main`. The `main` branch is protected against force-pushes and deletion. Pages are served over HTTPS, and every page includes a Content-Security-Policy and a strict-origin-when-cross-origin referrer policy.
Privacy-friendly page-view counts are collected with [GoatCounter](https://www.goatcounter.com/) on the GitHub Pages host only (no cookies, no visible counter, and nothing is counted on the optional deed.page copy). The dashboard is private. The integration script is a self-hosted copy of GoatCounter's latest `count.js` (ISC licence) in `js/count.js`.

