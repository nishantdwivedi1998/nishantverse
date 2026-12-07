#!/usr/bin/env python3
"""Build the NishantVerse static site from the planning-guide structure."""
from pathlib import Path

import json
import re
import sys
import courses as course_engine
from diagrams import DIAGRAMS

ROOT = Path(__file__).parent
SITE_NAME = "NishantVerse"
WORDMARK = "NISHANT.DEV"
BASE = "https://nishantdwivedi1998.github.io/nishantverse"
TAGLINE = "Explore. Learn. Build. Share."
ALT_TAGLINE = "Making complex technology simple for everyone."
POSITIONING = (
    "NishantVerse is my Semiconductor Reliability & Quality Engineering knowledge portfolio. "
    "SSD and NVM reliability is my primary domain, and data analysis and AI are my supporting skills. "
    "Alongside it sits a Learning Hub with free courses on VLSI, computer architecture, AI/ML, SSDs, programming and interview preparation."
)
INTRO = (
    "I explore how semiconductor devices and storage systems fail, how reliability is evaluated, "
    "and how engineering data can help identify risks and improve product quality."
)
CORE_MESSAGE = (
    "I don't just learn semiconductor technology. I study how devices fail, how reliability is measured, "
    "how engineering data reveals patterns, and how research can lead to better engineering decisions."
)
DISCLAIMER = (
    "NishantVerse is an independent educational and engineering knowledge platform. The content represents my personal "
    "learning, analysis and research interests. It does not represent the views, confidential information or official "
    "engineering practices of any employer."
)
GITHUB = "https://github.com/nishantdwivedi1998"
FULL_NAME = "Nishant Dwivedi"
LINKEDIN = "https://www.linkedin.com/in/nishant-dwivedi-4a2036184"
LOCATION = "Hyderabad, Telangana, India"
PHOTO_WEBP = "assets/nishant-avatar.webp"
PHOTO_JPG = "assets/nishant-avatar.jpg"
OG_IMAGE = "assets/og-image.jpg"
PHOTO_ALT = "Illustrated portrait of Nishant Dwivedi at a table with a coffee, looking at his phone"


def portrait_html(eager=True):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<figure class="portrait"><picture><source srcset="assets/nishant-avatar-sm.webp 320w, {PHOTO_WEBP} 720w" sizes="(max-width: 860px) 80vw, 26rem" type="image/webp">'
            f'<img src="{PHOTO_JPG}" srcset="assets/nishant-avatar-sm.jpg 320w, {PHOTO_JPG} 720w" sizes="(max-width: 860px) 80vw, 26rem" width="720" height="720" {load} decoding="async" alt="{esc(PHOTO_ALT)}"></picture></figure>')

NAV = [
    ("Home", "index.html"),
    ("Expertise", "expertise.html"),
    ("Reliability", "reliability.html"),
    ("Research", "research.html"),
    ("Labs", "reliability-labs.html"),
    ("Learning Hub", "learn.html"),
    ("Search", "search.html"),
    ("About", "about.html"),
    ("Contact", "contact.html"),
]
# Pages that are not in the top nav highlight their parent section.
NAV_PARENT = {"Courses": "Learning Hub", "News": "Learning Hub", "Glossary": "Learning Hub", "Mock Tests": "Learning Hub", "Projects": "Expertise"}


def course_active(slug):
    return "Reliability" if slug == "reliability" else "Courses"


# Filled in by main() after the course engine runs.
COURSES = []
RESOLVE = None
SEARCH = []
STATS = {}
RESEARCH_SEARCH = []


def lesson_link(lesson_id, label=None):
    """Return an <a> tag to a lesson by its course/slug id (fails the build if missing)."""
    if lesson_id not in LESSON_TITLES:
        raise KeyError(f"Broken lesson link: {lesson_id}")
    href = RESOLVE(lesson_id)
    title = label or LESSON_TITLES.get(lesson_id, lesson_id)
    return f'<a href="{href}">{esc(title)}</a>'


LESSON_TITLES = {}
LESSON_COURSE = {}

ICON = {
    "cpu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/></svg>',
    "ai": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="2"/><circle cx="5" cy="7" r="1.4"/><circle cx="19" cy="7" r="1.4"/><circle cx="6" cy="18" r="1.4"/><circle cx="18" cy="18" r="1.4"/><path d="M10.3 11 6.2 7.9M13.7 11l4.1-3.1M10.5 13.2 6.8 17M13.5 13.2l3.7 3.8"/></svg>',
    "vlsi": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="6" y="6" width="12" height="12" rx="1.5"/><path d="M9 6V3M12 6V3M15 6V3M9 21v-3M12 21v-3M15 21v-3M6 9H3M6 12H3M6 15H3M21 9h-3M21 12h-3M21 15h-3"/></svg>',
    "ssd": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="6" width="18" height="12" rx="2"/><path d="M7 10h4M7 14h2M16 10h.01M16 14h.01"/></svg>',
    "code": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M8 9 4.5 12 8 15M16 9l3.5 3-3.5 3M13 7l-2 10"/></svg>',
    "interview": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M8 10a4 4 0 1 1 4 4H8z"/><path d="M5 19a5 5 0 0 1 5-4h1"/><path d="M15 11h5l-1.5 2.2L20 15.5H15V11z"/></svg>',
    "future": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 3v3M12 18v3M3 12h3M18 12h3"/><circle cx="12" cy="12" r="4"/><path d="M19.5 4.5 17 7M4.5 4.5 7 7M4.5 19.5 7 17M19.5 19.5 17 17"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 3 5 6v5c0 4.5 3 8.3 7 10 4-1.7 7-5.5 7-10V6z"/><path d="m9 12 2 2 4-4"/></svg>',
    "lab": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M9 3h6M10 3v6L5 19a1.5 1.5 0 0 0 1.3 2h11.4A1.5 1.5 0 0 0 19 19l-5-10V3"/><path d="M7.5 15h9"/></svg>',
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="11" cy="11" r="6"/><path d="m20 20-4.5-4.5"/></svg>',
    "map": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M8 4 3 6v14l5-2 8 2 5-2V4l-5 2-8-2z"/><path d="M8 4v14M16 6v14"/></svg>',
    "news": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 5h12v14H4zM16 8h4v11a2 2 0 0 1-2 2H6"/><path d="M7 9h6M7 13h6M7 17h3"/></svg>',
    "user": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="8" r="3.2"/><path d="M5 19c1.3-3.2 3.7-4.8 7-4.8s5.7 1.6 7 4.8"/></svg>',
    "proj": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 10h18M8 18v2M16 18v2"/></svg>',
    "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 5.5A3.5 3.5 0 0 1 8.5 4H20v16H8.5A3.5 3.5 0 0 0 5 20.5z"/><path d="M5 5.5v15"/></svg>',
}

HERO_SVG = '''<svg viewBox="0 0 1120 360" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Abstract blue circuit and neural-network landscape">
  <defs>
    <linearGradient id="g1" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#6EA8FF" stop-opacity=".9"/>
      <stop offset="1" stop-color="#9DC5FF" stop-opacity=".2"/>
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="40%" r="50%">
      <stop offset="0" stop-color="#9DC5FF" stop-opacity=".35"/>
      <stop offset="1" stop-color="#101827" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="1120" height="360" fill="#101827"/>
  <rect width="1120" height="360" fill="url(#glow)"/>
  <g fill="none" stroke="#344155" stroke-width="1">
    <path d="M0 280 H1120"/>
    <path d="M0 230 H1120"/>
    <path d="M80 360 V40 H200 V160 H340 V80 H520 V220 H700 V100 H860 V200 H1040 V360"/>
    <path d="M200 160 H80 V230"/>
    <path d="M520 80 H620 V40"/>
    <path d="M700 220 H820 V280"/>
  </g>
  <g fill="none" stroke="url(#g1)" stroke-width="1.4">
    <path d="M120 300 C 220 220, 300 240, 380 180 S 560 80, 680 140 S 880 240, 1000 120"/>
    <path d="M60 120 C 180 160, 260 80, 400 120 S 620 200, 760 160 S 940 60, 1080 100"/>
  </g>
  <g fill="#9DC5FF">
    <circle cx="380" cy="180" r="4"/><circle cx="680" cy="140" r="4"/>
    <circle cx="400" cy="120" r="3.5"/><circle cx="760" cy="160" r="3.5"/>
    <circle cx="200" cy="160" r="3"/><circle cx="520" cy="80" r="3"/>
    <circle cx="700" cy="220" r="3"/><circle cx="860" cy="200" r="3"/>
    <circle cx="1000" cy="120" r="4.5"/><circle cx="120" cy="300" r="3"/>
  </g>
  <g fill="none" stroke="#9DC5FF" stroke-opacity=".35">
    <rect x="430" y="150" width="70" height="46" rx="4"/>
    <path d="M430 162 h-18 M430 174 h-18 M430 186 h-18 M500 162 h18 M500 174 h18 M500 186 h18"/>
  </g>
</svg>'''


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def nav_html(active: str) -> str:
    links = []
    active = NAV_PARENT.get(active, active)
    for label, href in NAV:
        cur = ' aria-current="page"' if label == active else ""
        links.append(f'<a href="{href}"{cur}>{label}</a>')
    return "\n        ".join(links)


def card(href, icon, title, text, badge=None):
    b = f'<div class="meta"><span class="badge {badge[1]}">{esc(badge[0])}</span></div>' if badge else ""
    inner = f'''{b}
        <div class="icon">{ICON[icon]}</div>
        <h3>{title}</h3>
        <p>{text}</p>'''
    if href:
        return f'<a class="card" href="{href}">{inner}</a>'
    return f'<article class="card">{inner}</article>'


def page(filename, title, active, body, description, extra_head="", scripts=()):
    full_title = f"{title} · {SITE_NAME}" if title != SITE_NAME else f"{SITE_NAME} · {TAGLINE}"
    url = f"{BASE}/{filename if filename != 'index.html' else ''}"
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(full_title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="theme-color" content="#101827">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; base-uri 'self'; object-src 'none'; frame-src 'none'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' https://nishantverse.goatcounter.com; connect-src 'self' https://nishantverse.goatcounter.com; form-action 'self'; upgrade-insecure-requests">
  <link rel="canonical" href="{url}">
  <meta property="og:title" content="{esc(full_title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}/{OG_IMAGE}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(PHOTO_ALT)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{BASE}/{OG_IMAGE}">
  <link rel="icon" href="assets/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="icon" href="assets/icon-192.png" type="image/png" sizes="192x192">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=Sora:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
  {extra_head}
</head>
<body>
  <div class="page-bg" aria-hidden="true"></div>
  <a class="skip" href="#content">Skip to content</a>
  <div class="site">
    <header class="site-header">
      <div class="wrap header-inner">
        <a class="brand" href="index.html">
          <svg class="logo-mark" viewBox="0 0 64 64" aria-hidden="true">
            <rect width="64" height="64" rx="14" fill="#101827"/>
            <rect x="1.5" y="1.5" width="61" height="61" rx="12.5" fill="none" stroke="#9DC5FF" stroke-width="2"/>
            <text x="32" y="42" text-anchor="middle" font-family="Sora, sans-serif" font-size="22" font-weight="700" fill="#9DC5FF">NV</text>
          </svg>
          <span class="brand-text">{WORDMARK}<small>{SITE_NAME}</small></span>
        </a>
        <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span></span></button>
        <nav class="primary" id="site-nav">
        {nav_html(active)}
        </nav>
      </div>
    </header>
    <main id="content">
      {body}
    </main>
    <footer class="site-footer">
      <div class="wrap">
        <div class="footer-grid">
          <div>
            <div class="footer-brand">{SITE_NAME}</div>
            <p>Semiconductor Reliability &amp; Quality Engineering</p>
            <p>{esc(TAGLINE)}</p>
          </div>
          <div class="footer-links">
            <span class="footer-h">Engineering Expertise</span>
            <a href="expertise.html">Overview</a>
            <a href="reliability.html">Reliability knowledge base</a>
            <a href="research.html">Research Explained</a>
            <a href="reliability-labs.html">Engineering labs</a>
            <a href="projects.html">Projects</a>
            <a href="articles.html">Technical articles</a>
          </div>
          <div class="footer-links">
            <span class="footer-h">Learning Hub</span>
            <a href="learn.html">Overview</a>
            <a href="explore.html">All courses</a>
            <a href="glossary.html">Glossary</a>
            <a href="roadmaps.html">Roadmaps</a>
            <a href="mock-tests.html">Mock tests</a>
            <a href="news.html">Tech news</a>
          </div>
          <div class="footer-links">
            <span class="footer-h">About</span>
            <a href="about.html">About me</a>
            <a href="whats-new.html">What's new</a>
            <a href="contact.html">Contact</a>
            <a href="search.html">Search</a>
            <a href="{LINKEDIN}" rel="noopener noreferrer">LinkedIn</a>
            <a href="{GITHUB}" rel="noopener noreferrer">GitHub</a>
          </div>
        </div>
        <p class="disclaimer small">{esc(DISCLAIMER)}</p>
        <p class="copyright">© 2026 {esc(FULL_NAME)} · {esc(SITE_NAME)}.</p>
      </div>
    </footer>
  </div>
  <script src="js/main.js"></script>
  {"".join(f'<script src="js/{s}"></script>' + chr(10) + "  " for s in scripts)}<script data-goatcounter="https://nishantverse.goatcounter.com/count" async src="js/count.js"></script>
</body>
</html>
"""
    (ROOT / filename).write_text(html, encoding="utf-8")


def sample_note(kind="overview"):
    return (
        f'<p class="note"><strong>Sample {kind}.</strong> This is generic educational '
        "starter content for the first version of the site. It is not a personal case study, "
        "and it should be reviewed, rewritten in Nishant's own words, and updated as the library grows.</p>"
    )


ARTICLES = [
    ("What is RAG? A beginner-friendly explanation", "article-rag.html", "AI & ML", "How language models can ground answers in retrieved documents."),
    ("SSD Architecture Explained", "article-ssd-architecture.html", "SSD & Storage", "A public-level look at the main building blocks of a solid-state drive."),
    ("CMOS vs FinFET vs GAAFET", "article-cmos-finfet-gaafet.html", "VLSI", "Why transistor shapes changed as process nodes continued to scale."),
    ("How AI Agents Work", "article-ai-agents.html", "AI & ML", "The basic loop behind tool-using AI agents, without the hype."),
    ("Understanding NAND Flash and SSD reliability", "article-nand-reliability.html", "SSD & Storage", "Endurance, retention, errors and the public metrics used to talk about SSD life."),
    ("Python automation for engineering data analysis", "article-python-automation.html", "Programming", "A small, generic example of cleaning and summarising measurement-style data."),
    ("How to prepare for an AI/ML interview", "article-aiml-interview.html", "Interviews", "A practical starting plan covering fundamentals, projects and communication."),
    ("VLSI career roadmap for beginners", "article-vlsi-roadmap.html", "Roadmaps", "A sample path from electronics fundamentals toward design or verification roles."),
]


def course_card(c):
    mins = sum(course_engine.minutes(le) for le in c["lessons"])
    return f'''<a class="card course-card" href="{c['slug']}.html">
        <div class="icon">{ICON[c['icon']]}</div>
        <h3>{esc(c['title'])}</h3>
        <p>{esc(c['blurb'])}</p>
        <div class="course-card-meta"><span>{len(c['chapters'])} chapters</span><span>{len(c['lessons'])} lessons</span><span>~{round(mins/60, 1)} h</span></div>
        <div class="progress-line small" data-course-bar="{c['slug']}" data-total="{len(c['lessons'])}"><span></span></div>
      </a>'''


def build_explore():
    total_lessons = sum(len(c["lessons"]) for c in COURSES)
    total_ch = sum(len(c["chapters"]) for c in COURSES)
    cards = "".join(course_card(c) for c in COURSES)
    more = [
        ("roadmaps.html", "map", "Learning roadmaps", "Step-by-step paths for VLSI design, verification, validation, storage and AI/ML."),
        ("news.html", "news", "Tech news", "Dated, sourced notes on semiconductors, memory, AI and quantum."),
        ("glossary.html", "book", "Tech glossary", f"{len(GLOSSARY_ALL)} terms explained in plain language, linked to lessons."),
        ("articles.html", "book", "Short articles", "Quick standalone overviews on RAG, SSDs, FinFETs, agents and more."),
        ("search.html", "book", "Search", "Find any lesson, heading or topic across the site."),
        ("reliability-labs.html", "lab", "Engineering labs", "Interactive reliability tools on synthetic data."),
        ("labs.html", "lab", "Learning simulators", "Logic gates, caches, pipelines and CMOS curves."),
    ]
    extra = "".join(card(h, i, t, d) for h, i, t, d in more)
    body = f"""
    <section class="page-hero">
      <div class="wrap">
        <p class="section-kicker">Courses</p>
        <h1>Learn technology, one lesson at a time</h1>
        <p class="lede">{len(COURSES)} free courses · {total_ch} chapters · {total_lessons} lessons. Each lesson is short, written in simple words, and ends with key takeaways and a quick quiz. Start anywhere, or follow a <a href="roadmaps.html">roadmap</a>.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="grid grid-3">{cards}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><p class="section-kicker">More to explore</p><h2>Study tools and extras</h2></div></div>
        <div class="grid grid-3">{extra}</div>
      </div>
    </section>
    """
    page("explore.html", "Courses", "Courses", body,
         "Free NishantVerse courses on VLSI and semiconductors, AI/ML, SSD storage, programming, interview preparation and future technology.")


def build_contact():
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Contact</p>
        <h1>Get in touch</h1>
        <p class="lede">The best way to reach {esc(FULL_NAME)} right now is LinkedIn. A public email address and GitHub profile can be added here later.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap grid grid-2">
        <div class="card card-live">
          <h3>Professional links</h3>
          <p><strong>LinkedIn:</strong> <a href="{LINKEDIN}" rel="noopener noreferrer">linkedin.com/in/nishant-dwivedi-4a2036184</a></p>
          <p><strong>Email:</strong> Add a public email address here.</p>
          <p><strong>GitHub:</strong> Add your GitHub URL here.</p>
        </div>
        <div>
          <h2>Ask a question</h2>
          <p class="muted">Visitors will be able to send a technical question for a future article once a public contact method is connected. The form is visible, but it does not send anything yet.</p>
          <form class="form" data-ask-form action="#" method="post" autocomplete="off" novalidate>
            <label>Your name<input type="text" name="name" autocomplete="off" disabled></label>
            <label>Your email<input type="email" name="email" autocomplete="off" disabled></label>
            <label>Question<textarea name="question" disabled placeholder="A technical question you would like explained in a future note."></textarea></label>
            <button class="btn btn-primary" type="submit" disabled>Sending is not enabled yet</button>
          </form>
        </div>
      </div>
    </section>
    """
    page("contact.html", "Contact", "Contact", body,
         f"Contact {FULL_NAME} via LinkedIn, or check back later for a public email and GitHub profile.")


def topics_block(items):
    lis = "".join(
        f'<li class="topic-item"><div><b>{t}</b><span class="muted">{d}</span></div></li>'
        for t, d in items
    )
    return f'<ul class="topic-list">{lis}</ul>'


def section_page(filename, active, kicker, title, lede, items, extra="", desc=""):
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">{kicker}</p>
        <h1>{title}</h1>
        <p class="lede">{lede}</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        {topics_block(items)}
        {extra}
      </div>
    </section>
    """
    page(filename, title.replace("&amp;", "&"), active, body, desc or lede)


def related_articles(slugs):
    wanted = [a for a in ARTICLES if a[1] in slugs]
    if not wanted:
        return ""
    cards = "".join(
        f'<a class="card article-card" href="{h}"><div class="meta"><span class="badge badge-sample">Sample overview</span></div><h3>{t}</h3><p>{d}</p></a>'
        for t, h, c, d in wanted
    )
    return f'<div class="section-head section-head-spaced"><div><h2>Sample overviews</h2></div></div><div class="grid grid-2">{cards}</div>'


ROADMAPS = [
    {"file": "roadmap-comp-arch.html", "icon": "cpu", "title": "Computer architecture",
     "blurb": "From bits and ISAs to pipelines, out-of-order cores, caches, coherence, GPUs and accelerators.",
     "steps": [("Foundations", ["comp-arch/what-is-computer-architecture", "comp-arch/number-systems", "comp-arch/data-representation", "comp-arch/logic-building-blocks", "comp-arch/von-neumann-harvard"]),
               ("Instruction sets", ["comp-arch/what-is-an-isa", "comp-arch/risc-vs-cisc", "comp-arch/risc-v-arm-x86", "comp-arch/assembly-basics", "comp-arch/calling-conventions"]),
               ("Build and pipeline a CPU", ["comp-arch/single-cycle-cpu", "comp-arch/pipelining-basics", "comp-arch/pipeline-hazards", "comp-arch/branch-prediction", "vlsi/verilog-basics"]),
               ("Out-of-order cores", ["comp-arch/superscalar-ilp", "comp-arch/tomasulo", "comp-arch/rob-renaming-speculation"]),
               ("Memory systems", ["comp-arch/cache-basics", "comp-arch/cache-mapping", "comp-arch/multilevel-caches-amat", "comp-arch/virtual-memory-paging", "comp-arch/tlb", "comp-arch/dram-hbm-organization"]),
               ("Multicore and parallelism", ["comp-arch/cache-coherence-mesi", "comp-arch/memory-consistency", "comp-arch/flynn-simd-vector", "comp-arch/multicore-noc"]),
               ("Accelerators, performance and power", ["comp-arch/gpu-simt", "comp-arch/tpu-systolic", "comp-arch/amdahl-roofline", "comp-arch/power-dvfs-dark-silicon"]),
               ("Real chips and interviews", ["comp-arch/spectre-meltdown", "comp-arch/architecture-trends", "comp-arch/comp-arch-interview-questions"])]},
    {"file": "roadmap-vlsi-design.html", "icon": "vlsi", "title": "Digital design and physical design",
     "blurb": "From semiconductor basics to RTL, synthesis, timing and place-and-route.",
     "steps": [("Understand the physics", ["vlsi/what-is-a-semiconductor", "vlsi/doping", "vlsi/mosfet", "vlsi/finfet-gaa-cfet"]),
               ("Master digital logic", ["vlsi/boolean-logic", "vlsi/cmos-gates", "vlsi/sequential-logic", "vlsi/power-and-timing"]),
               ("Write RTL", ["vlsi/what-is-rtl", "vlsi/verilog-basics", "vlsi/systemverilog", "vlsi/simulation-tools"]),
               ("Learn the ASIC flow", ["vlsi/asic-flow-overview", "vlsi/synthesis", "vlsi/sta", "vlsi/physical-design", "vlsi/signoff-tapeout"]),
               ("Automate and practise", ["vlsi/eda-scripting", "programming/linux-bash", "interviews/vlsi-questions"])]},
    {"file": "roadmap-verification.html", "icon": "vlsi", "title": "Design verification (DV)",
     "blurb": "SystemVerilog, testbenches, coverage, UVM and formal — the path to DV roles.",
     "steps": [("Digital basics", ["vlsi/boolean-logic", "vlsi/sequential-logic", "vlsi/verilog-basics"]),
               ("Verification thinking", ["vlsi/why-verification", "vlsi/testbench-coverage"]),
               ("SystemVerilog and UVM", ["vlsi/systemverilog", "vlsi/uvm", "programming/modern-cpp"]),
               ("Beyond simulation", ["vlsi/formal-emulation", "vlsi/dft"]),
               ("Prepare for interviews", ["interviews/dv-validation-questions", "interviews/coding-rounds"])]},
    {"file": "roadmap-validation.html", "icon": "proj", "title": "Post-silicon validation and product engineering",
     "blurb": "Bring-up, lab tools, Python automation, data analysis and yield.",
     "steps": [("Know the chip", ["vlsi/asic-flow-overview", "vlsi/pll-serdes", "vlsi/memory-hierarchy"]),
               ("Validation core", ["vlsi/silicon-bring-up", "vlsi/validation-types", "vlsi/debug-characterization"]),
               ("Automation and data", ["programming/python-basics", "programming/numpy-pandas", "programming/python-automation"]),
               ("Manufacturing and quality", ["vlsi/yield", "vlsi/disposition-spc", "vlsi/metrology"]),
               ("Prepare for interviews", ["interviews/dv-validation-questions", "interviews/hr-star"])]},
    {"file": "roadmap-storage.html", "icon": "ssd", "title": "SSD and storage engineering",
     "blurb": "NAND physics, controllers and FTL, NVMe and validation.",
     "steps": [("Basics", ["ssd/hdd-vs-ssd", "ssd/ssd-performance", "vlsi/memory-hierarchy"]),
               ("Flash memory", ["ssd/nand-cell", "ssd/3d-nand", "ssd/nand-reliability"]),
               ("Controller and firmware", ["ssd/ssd-controller", "ssd/ftl", "ssd/ssd-ecc", "programming/c-essentials"]),
               ("Interfaces", ["ssd/pcie-nvme", "ssd/form-factors-cxl"]),
               ("Validation", ["ssd/ssd-validation", "ssd/fio-benchmarking", "ssd/ssd-reliability-metrics"])]},
    {"file": "roadmap-aiml.html", "icon": "ai", "title": "AI/ML engineer",
     "blurb": "Python and math, classic ML, deep learning, LLMs and MLOps.",
     "steps": [("Foundations", ["programming/python-basics", "programming/numpy-pandas", "ai-ml/what-is-ai", "ai-ml/ml-math"]),
               ("Classic ML", ["ai-ml/linear-regression", "ai-ml/classification-trees", "ai-ml/clustering", "ai-ml/model-evaluation"]),
               ("Deep learning", ["ai-ml/neural-networks", "ai-ml/backpropagation", "ai-ml/cnn-rnn"]),
               ("Transformers and LLMs", ["ai-ml/transformers-attention", "ai-ml/how-llms-are-trained", "ai-ml/using-llms"]),
               ("Production and hardware", ["ai-ml/ml-lifecycle", "ai-ml/deployment-monitoring", "ai-ml/ai-hardware", "ai-ml/responsible-ai"]),
               ("Interview ready", ["interviews/ai-ml-questions", "programming/algorithms-patterns"])]},
]


def build_roadmaps():
    cards = "".join(card(r["file"], r["icon"], esc(r["title"]), esc(r["blurb"])) for r in ROADMAPS)
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Learning roadmaps</p>
        <h1>Choose a starting path</h1>
        <p class="lede">Each roadmap is an ordered list of lessons from the courses on this site. They are suggestions, not the only correct path, and not a promise of any particular job.</p>
      </div>
    </section>
    <section class="section"><div class="wrap"><div class="grid grid-3">{cards}{card("article-vlsi-roadmap.html", "book", "VLSI careers: short overview", "A one-page article on VLSI career paths.")}</div></div></section>
    """
    page("roadmaps.html", "Learning Roadmaps", "Courses", body,
         "Step-by-step learning roadmaps on NishantVerse for computer architecture, VLSI design, verification, validation, SSD storage and AI/ML.")
    for r in ROADMAPS:
        steps = []
        for i, (title, ids) in enumerate(r["steps"], 1):
            links = "".join(f'<li>{lesson_link(x)} <small class="muted">· {esc(LESSON_COURSE[x])}</small></li>' for x in ids)
            steps.append(f'<div class="step"><div class="step-num">{i}</div><div><h3>{esc(title)}</h3><ul class="roadmap-lessons">{links}</ul></div></div>')
        n = sum(len(ids) for _, ids in r["steps"])
        body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="roadmaps.html">Roadmaps</a> / <span>{esc(r['title'])}</span></nav>
        <p class="section-kicker">Roadmap · {n} lessons</p>
        <h1>{esc(r['title'])}</h1>
        <p class="lede">{esc(r['blurb'])} Follow the steps in order; each link opens a lesson. Lessons you mark complete get a tick.</p>
        <div class="roadmap">{''.join(steps)}</div>
      </div>
    </section>
    """
        page(r["file"], r["title"] + " roadmap", "Courses", body, f"Learning roadmap: {r['title']}. {r['blurb']}")


NEWS = json.loads((ROOT / "content" / "news.json").read_text(encoding="utf-8"))


def load_changelog():
    """Parse content/changelog.txt. Dates must be real YYYY-MM-DD publish dates."""
    raw = (ROOT / "content" / "changelog.txt").read_text(encoding="utf-8")
    items = []
    for block in raw.split("\n---\n"):
        lines = [ln for ln in block.strip().splitlines() if not ln.startswith("#")]
        if not any(ln.strip() for ln in lines):
            continue
        meta, i = {}, 0
        while i < len(lines):
            if not lines[i].strip():
                i += 1
                continue
            key, sep, val = lines[i].partition(":")
            if not sep or key.strip() not in ("date", "title", "link"):
                break
            meta[key.strip()] = val.strip()
            i += 1
        body = "\n".join(lines[i:]).strip()
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta.get("date", "")), f"changelog: bad or missing date in {block[:80]!r}"
        assert meta.get("title"), "changelog: every entry needs a title"
        assert body, f"changelog: empty body for {meta['title']}"
        slug = re.sub(r"[^a-z0-9]+", "-", meta["title"].lower()).strip("-")
        items.append(dict(meta, body=body, slug=slug))
    # Newest first; on the same date, keep the file order (stable sort).
    items.sort(key=lambda x: x["date"], reverse=True)
    return items


CHANGELOG = load_changelog()


def changelog_links(text):
    """Escape text and turn [label](href) into links."""
    def link(m):
        label, url = m.group(1), m.group(2)
        attrs = ' rel="noopener noreferrer"' if url.startswith("http") else ""
        return f'<a href="{esc(url)}"{attrs}>{esc(label)}</a>'
    out = []
    for para in text.split("\n\n"):
        out.append("<p>" + re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, esc(para)) + "</p>")
    return "".join(out)


def changelog_entry_html(e, heading="h2"):
    title = esc(e["title"])
    if e.get("link"):
        title = f'<a href="{esc(e["link"])}">{title}</a>'
    body = changelog_links(e["body"])
    return (
        f'<article class="changelog-entry" id="u-{e["slug"]}">'
        f'<time datetime="{e["date"]}">{fmt_date(e["date"])}</time>'
        f'<{heading}>{title}</{heading}>{body}</article>'
    )


def build_whats_new():
    entries = "".join(changelog_entry_html(e) for e in CHANGELOG)
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Updates</p>
        <h1>What's new</h1>
        <p class="lede">A dated record of what I have added to NishantVerse. Each date is the day that work was actually published. I will keep adding a short note here as the site grows.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="changelog">{entries}</div>
      </div>
    </section>
    """
    page("whats-new.html", "What's new", "What's new", body,
         "What's new on NishantVerse: dated updates to the reliability knowledge base, research reviews, labs, courses and news.")
    return {"t": "What's new", "u": "whats-new.html", "c": "What's new",
            "h": [e["title"] for e in CHANGELOG],
            "x": " ".join(e["title"] + " " + e["body"] for e in CHANGELOG)}


def fmt_date(d):
    import datetime as _dt
    if len(d) == 7:
        return _dt.datetime.strptime(d, "%Y-%m").strftime("%B %Y")
    return _dt.datetime.strptime(d, "%Y-%m-%d").strftime("%-d %B %Y")


def news_sorted():
    return sorted(NEWS["items"], key=lambda n: n["date"], reverse=True)


def news_card(n, full=False):
    srcs = " · ".join(f'<a href="{esc(x["url"])}" rel="noopener noreferrer">{esc(x["name"])}</a>' for x in n["sources"])
    lesson = f'<p class="news-lesson">Learn more: {lesson_link(n["lesson"])}</p>' if n.get("lesson") and full else ""
    return (f'<article class="card news-card" data-topic="{esc(n["topic"])}"><div class="meta"><time datetime="{n["date"]}">{fmt_date(n["date"])}</time> · <span class="badge badge-live">{esc(n["topic"])}</span></div>'
            f'<h3>{esc(n["title"])}</h3><p>{esc(n["summary"])}</p><p class="news-src">Source: {srcs}</p>{lesson}</article>')


def latest_news_cards(k):
    return "".join(news_card(n) for n in news_sorted()[:k])


def build_news():
    items = news_sorted()
    topics = sorted({n["topic"] for n in items})
    buttons = '<button type="button" class="chip-btn is-active" data-news-filter="">All</button>' + "".join(
        f'<button type="button" class="chip-btn" data-news-filter="{esc(t)}">{esc(t)}</button>' for t in topics)
    cards = "".join(news_card(n, full=True) for n in items)
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Tech news</p>
        <h1>What's happening in chips, memory, AI and quantum</h1>
        <p class="lede">Short notes on real announcements from 2025–2026. Every item has a date and a link to the original source, and many link to a lesson that explains the background. Last updated {fmt_date(NEWS['updated'])}.</p>
        <p class="muted">Company plans and timelines are reported as the companies or publications stated them; they can change.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="filter-row" role="group" aria-label="Filter news by topic">{buttons}</div>
        <div class="grid grid-2 news-grid">{cards}</div>
      </div>
    </section>
    """
    page("news.html", "Tech News", "News", body,
         "Dated, sourced tech news on semiconductors, lithography, memory, storage, AI and quantum computing, explained simply.")


def build_articles_index():
    cards = "".join(
        f'<a class="card article-card" href="{h}"><div class="meta"><span class="badge badge-sample">Sample overview</span> · {c}</div><h3>{t}</h3><p>{d}</p></a>'
        for t, h, c, d in ARTICLES
    )
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Library</p>
        <h1>Sample overviews</h1>
        <p class="lede">These eight starter pieces follow the suggested first-article list. They are generic educational overviews, labelled clearly so they can be rewritten as original tutorials later.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="grid grid-2">{cards}</div>
      </div>
    </section>
    """
    page("articles.html", "Short Articles", "Courses", body,
         "Sample educational overviews on RAG, SSD architecture, CMOS and FinFET, AI agents, NAND reliability and interview preparation.")


GLOSSARY = [
    ("LLM", "Large language model", "A neural network trained on large text collections to predict and generate language. It can be useful for drafting and answering questions, but it can also be confidently wrong."),
    ("Generative AI", "Generative artificial intelligence", "Systems that create new text, images, code or other media rather than only classifying existing inputs."),
    ("RAG", "Retrieval-augmented generation", "A method that first retrieves relevant documents and then asks a model to generate an answer using that retrieved context."),
    ("Embedding", "Vector representation", "A list of numbers that represents a piece of text or other data so that similar items sit closer together in that space."),
    ("Vector database", "Embedding store", "Software that stores embeddings and finds nearest neighbours. Qdrant and ChromaDB are examples."),
    ("Prompt engineering", "Prompt design", "The craft of writing instructions, examples and constraints so a model is more likely to produce a useful answer."),
    ("AI agent", "Tool-using model loop", "A system that lets a model plan, call tools, observe results and continue until a task is completed or stopped."),
    ("LangChain", "Application framework", "A popular software framework for composing model calls, retrieval steps and tools. It is one option, not a requirement."),
    ("CMOS", "Complementary metal-oxide-semiconductor", "A circuit style that uses complementary transistor types. It is the foundation of most modern digital chips."),
    ("MOSFET", "Metal-oxide-semiconductor field-effect transistor", "A transistor that uses an electric field to control current between source and drain."),
    ("FinFET", "Fin field-effect transistor", "A transistor whose channel stands up like a fin, so the gate can wrap more than one side and help control leakage."),
    ("GAAFET", "Gate-all-around FET", "A transistor in which the gate surrounds the channel, often as stacked nanosheets, to improve electrostatic control at very small dimensions."),
    ("RTL", "Register-transfer level", "A way of describing digital hardware in terms of registers and the logic that transfers data between them, usually in languages such as Verilog or VHDL."),
    ("DFT", "Design for test", "Design techniques and added structures that make manufactured chips easier to test for defects."),
    ("SRAM", "Static random-access memory", "A memory family that typically holds a bit in a latch-like cell and does not need refresh in the DRAM sense. It is often used for on-chip caches."),
    ("DRAM", "Dynamic random-access memory", "A dense memory family that stores a bit as charge and needs periodic refresh."),
    ("NAND flash", "Non-volatile flash memory", "A memory technology that keeps data without power. It is written and erased in larger units than a single byte and wears out over program/erase use."),
    ("Lithography", "Pattern printing", "The process of transferring circuit patterns onto a wafer, typically using light and a mask or equivalent patterning system."),
    ("Etching", "Material removal", "A process step that removes selected material from a wafer so that a patterned structure remains."),
    ("SSD", "Solid-state drive", "A storage device that keeps data in non-volatile semiconductor memory, usually NAND flash, rather than a spinning magnetic disk."),
    ("FTL", "Flash translation layer", "Firmware that maps host addresses to physical flash locations and manages wear, garbage collection and related tasks."),
    ("Wear leveling", "Write spreading", "A method for spreading program/erase activity across flash so that some blocks are not worn out much earlier than others."),
    ("TBW", "Terabytes written", "A common endurance rating: how much host data a drive is specified to accept over its warranty or specification life."),
    ("MTTF", "Mean time to failure", "A statistical reliability figure describing average time to failure in a model. It is not a promise that a single drive will last that long."),
    ("UBER", "Uncorrectable bit error rate", "A measure of how often a data error cannot be corrected by the drive's error-correction methods, usually expressed per bits read."),
    ("SMART", "Self-Monitoring, Analysis and Reporting Technology", "A set of attributes a drive can report about health, usage and errors so a host or tool can watch for warning signs."),
    ("ECC", "Error-correcting code", "A method for detecting and correcting some data errors, widely used in memories and storage controllers."),
    ("Over-provisioning", "Spare flash capacity", "Flash capacity reserved for the controller's management work rather than advertised to the host, which can help performance and endurance."),
    ("Git", "Version control", "A system for tracking changes in files, commonly used with GitHub to share and review source code."),
    ("Pandas", "Python data library", "A Python library for working with table-like data, often used with NumPy for numerical work."),
]


GLOSSARY_LINKS = {
    "LLM": "ai-ml/how-llms-are-trained", "Generative AI": "ai-ml/what-is-ai", "RAG": "ai-ml/using-llms",
    "Embedding": "ai-ml/transformers-attention", "Vector database": "ai-ml/using-llms", "Prompt engineering": "ai-ml/using-llms",
    "AI agent": "ai-ml/using-llms", "CMOS": "vlsi/cmos-gates", "MOSFET": "vlsi/mosfet", "FinFET": "vlsi/finfet-gaa-cfet",
    "GAAFET": "vlsi/finfet-gaa-cfet", "RTL": "vlsi/what-is-rtl", "DFT": "vlsi/dft", "SRAM": "vlsi/sram", "DRAM": "vlsi/dram-hbm",
    "NAND flash": "ssd/nand-cell", "Lithography": "vlsi/lithography", "Etching": "vlsi/etch-deposition", "SSD": "ssd/hdd-vs-ssd",
    "FTL": "ssd/ftl", "Wear leveling": "ssd/nand-reliability", "TBW": "ssd/ssd-reliability-metrics", "MTTF": "ssd/ssd-reliability-metrics",
    "UBER": "ssd/ssd-reliability-metrics", "SMART": "ssd/pcie-nvme", "ECC": "ssd/ssd-ecc", "Over-provisioning": "ssd/ftl",
    "Git": "programming/git-basics", "Pandas": "programming/numpy-pandas",
}


def load_glossary():
    terms = {t: (t, e, m, GLOSSARY_LINKS.get(t)) for t, e, m in GLOSSARY}
    for line in (ROOT / "content" / "glossary.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = [x.strip() for x in line.split(" | ")]
        assert len(parts) in (3, 4), line
        t = parts[0]
        terms[t] = (t, parts[1], parts[2], parts[3] if len(parts) == 4 else None)
    return sorted(terms.values(), key=lambda x: x[0].lower())


GLOSSARY_ALL = load_glossary()


def build_glossary():
    items = []
    letters = []
    for term, expand, meaning, lid in GLOSSARY_ALL:
        terms = f"{term} {expand} {meaning}"
        first = term[0].upper() if term[0].isalpha() else "#"
        anchor = ""
        if first not in letters:
            letters.append(first)
            anchor = f' id="letter-{first}"'
        more = f' <span class="gl-link">→ {glossary_target(lid)}</span>' if lid else ""
        items.append(
            f'<div class="glossary-item"{anchor} data-glossary-item data-terms="{esc(terms)}"><dt>{esc(term)}</dt><dd><em>{esc(expand)}.</em> {esc(meaning)}{more}</dd></div>'
        )
    az = "".join(f'<a href="#letter-{l}">{l}</a>' for l in letters)
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Tech glossary</p>
        <h1>Terms, explained simply</h1>
        <p class="lede">{len(GLOSSARY_ALL)} short, plain-language definitions of words used across the courses. Most terms link to the lesson that explains them properly.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <label class="muted" for="glossary-search">Search the glossary</label>
        <input class="search" id="glossary-search" data-glossary-search type="search" placeholder="Try RAG, FinFET, TBW or wear leveling">
        <nav class="az" aria-label="Jump to letter">{az}</nav>
        <div class="glossary">{''.join(items)}</div>
        <p class="muted hidden" data-glossary-empty>No terms match that search.</p>
      </div>
    </section>
    """
    page("glossary.html", "Tech Glossary", "Glossary", body,
         "A plain-language glossary of AI, VLSI, semiconductor and SSD terms used on NishantVerse.")


ARTICLE_LESSONS = {
    "article-rag.html": ["ai-ml/using-llms", "ai-ml/transformers-attention", "ai-ml/responsible-ai"],
    "article-ssd-architecture.html": ["ssd/ssd-controller", "ssd/ftl", "ssd/pcie-nvme"],
    "article-cmos-finfet-gaafet.html": ["vlsi/mosfet", "vlsi/finfet-gaa-cfet", "vlsi/cmos-gates"],
    "article-ai-agents.html": ["ai-ml/using-llms", "ai-ml/responsible-ai", "ai-ml/latest-ai"],
    "article-nand-reliability.html": ["ssd/nand-cell", "ssd/nand-reliability", "ssd/ssd-reliability-metrics"],
    "article-python-automation.html": ["programming/python-automation", "programming/numpy-pandas", "vlsi/disposition-spc"],
    "article-aiml-interview.html": ["interviews/ai-ml-questions", "interviews/prep-plan", "interviews/resume"],
    "article-vlsi-roadmap.html": ["vlsi/vlsi-careers", "vlsi/asic-flow-overview", "interviews/vlsi-questions"],
}


def article(filename, title, category, problem, explanation, example, use, takeaways, references, more=""):
    deeper = "".join(f"<li>{lesson_link(x)} <small class='muted'>· {esc(LESSON_COURSE[x])}</small></li>" for x in ARTICLE_LESSONS.get(filename, []))
    more = more + (f'<div class="callout callout-tip"><strong>Go deeper:</strong> these lessons cover this topic step by step.<ul>{deeper}</ul></div>' if deeper else "")
    takes = "".join(f"<li>{t}</li>" for t in takeaways)
    refs = "".join(f"<li>{r}</li>" for r in references)
    body = f"""
    <article class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">{esc(category)} · Sample overview</p>
        <h1>{esc(title)}</h1>
        {sample_note("overview")}
        <h2>The problem</h2>
        <p>{problem}</p>
        <h2>A simple explanation</h2>
        {explanation}
        <h2>An example</h2>
        {example}
        <h2>Practical use</h2>
        <p>{use}</p>
        <div class="takeaways">
          <h2>Key takeaways</h2>
          <ul>{takes}</ul>
        </div>
        <h2>References and further reading</h2>
        <ul>{refs}</ul>
        {more}
        <p class="muted">Format used here: problem, simple explanation, example, practical use, key takeaways and references. This overview should be updated when the underlying tools or terms change.</p>
      </div>
    </article>
    """
    page(filename, title, "Courses", body, f"Sample overview: {title} — generic educational starter content on NishantVerse.")


def build_article_pages():
    article(
        "article-rag.html",
        "What is RAG? A beginner-friendly explanation",
        "AI & ML",
        "A language model answers from its training data and the text you put in the prompt. That is often not enough. The model may not have seen your notes, a company handbook, or a fact that changed last week. If you ask anyway, it may guess.",
        """
        <p>RAG stands for retrieval-augmented generation. The idea is straightforward. Before the model writes an answer, a search step finds short pieces of text that seem relevant to the question. Those pieces are added to the prompt. The model is then asked to answer using that context.</p>
        <p>In a typical setup, documents are split into chunks, each chunk is turned into an embedding, and the embeddings are stored in a vector database. At question time, the question is also embedded, similar chunks are retrieved, and only then does generation happen.</p>
        <p>RAG is not magic. If the right document is never retrieved, the model cannot use it. If the retrieved text is messy or contradictory, the answer can still be wrong. Good chunking, good search and clear instructions all matter.</p>
        """,
        """
        <p>Imagine a public set of course notes on CMOS design. A student asks, “What is the role of the well in a CMOS process?” A RAG system searches the notes, pulls the paragraphs about wells and doping, and asks the model to explain them in simpler language. The model should stay close to those paragraphs rather than invent a process flow.</p>
        """,
        "RAG is useful for question-answering over a knowledge library, a personal wiki, or a set of public tutorials — including a future learning assistant on this site, provided it only uses published public content. It is also a common pattern in internal help desks, but those systems must respect access control and confidentiality.",
        [
            "Retrieval and generation are separate steps; both can fail.",
            "The quality of the answer is limited by the quality of the retrieved text.",
            "Citations or quoted passages help a reader check the model's work.",
            "RAG does not automatically make a model truthful about facts that were never retrieved.",
        ],
        [
            "Lewis, P. et al. “Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.” NeurIPS, 2020.",
            "Public documentation for embeddings and vector stores such as Qdrant or Chroma, used only as general references.",
        ],
        '<p>See also: <a href="article-ai-agents.html">How AI Agents Work</a>.</p>',
    )

    article(
        "article-ssd-architecture.html",
        "SSD Architecture Explained",
        "SSD & Storage",
        "A solid-state drive looks to a computer like a fast disk: a place to read and write blocks of data. Inside, the storage medium behaves very differently from a hard-disk platter. Understanding the main blocks of an SSD makes later topics such as endurance and reliability much easier to follow.",
        """
        <p>A typical NAND SSD has a host interface, a controller, firmware, and one or more NAND flash packages. The host connection may be NVMe over PCIe, or in older or simpler products another interface. The controller is a specialised computer: it moves data, runs error correction, and manages the flash.</p>
        <p>NAND flash is written in pages and erased in larger blocks. You cannot usually overwrite a page in place the way you might overwrite a hard-disk sector. Firmware, often including a flash translation layer (FTL), keeps a map from the addresses the host uses to the current physical locations on flash. It also performs garbage collection and wear leveling.</p>
        <p>Many drives include DRAM or another form of cache to hold mapping information or speeding up bursts of work. Some designs are DRAM-less and use other methods. There is also over-provisioning: some capacity is reserved for the controller rather than advertised to the user. The exact mix of features varies by product class.</p>
        """,
        """
        <p>Suppose the host writes to the same logical address twice. The SSD does not have to put the second write on the same physical page. It can write a new page, update its map, and later erase the old page as part of a larger block once the old data is no longer needed. That is why write amplification and wear become important in storage engineering.</p>
        """,
        "This public-level model is enough to read product briefs, follow discussions of TBW or SMART attributes, and understand why a drive's behaviour under random writes can differ from sequential writes. Detailed controller designs and vendor test flows are out of scope here.",
        [
            "An SSD is a system: interface, controller, firmware and NAND, not just a stack of memory chips.",
            "Flash is written and erased in units that do not match a simple in-place disk model.",
            "The FTL hides much of that complexity from the host.",
            "Cache, over-provisioning and firmware policy all affect performance and endurance.",
        ],
        [
            "Open NAND Flash Interface (ONFI) and similar public interface specifications, for how hosts and NAND devices communicate at a high level.",
            "NVM Express (NVMe) public specifications, for a widely used host interface to SSDs.",
            "Manufacturer public datasheets and white papers, used only as high-level product descriptions.",
        ],
        '<p>See also: <a href="article-nand-reliability.html">Understanding NAND Flash and SSD reliability</a>.</p>',
    )

    article(
        "article-cmos-finfet-gaafet.html",
        "CMOS vs FinFET vs GAAFET",
        "VLSI",
        "For decades, the basic digital switch was a planar MOSFET: a flat channel on the silicon surface, with a gate on top. As transistors became smaller, it became harder to keep the gate in firm control of that channel. Leakage rose, and simply shrinking the old shape stopped being a good enough answer.",
        """
        <p>CMOS, complementary MOS, is a circuit style, not a single transistor shape. It uses n-type and p-type devices together so that a logic gate draws very little static current in a stable 0 or 1 state. Almost all modern digital chips are still CMOS in this circuit sense, even when the transistors themselves are no longer planar.</p>
        <p>A FinFET raises the channel into a fin. The gate wraps around more than one side of that fin, which improves electrostatic control compared with a very small planar device. That change was a major reason the industry could keep scaling logic into tighter nodes.</p>
        <p>A GAAFET, or gate-all-around FET, goes further: the gate surrounds the channel. A common form uses stacked nanosheets. The extra control is valuable at still smaller dimensions, at the cost of a more demanding process. Different companies may use their own product names, but the device idea is the same.</p>
        """,
        """
        <p>Think of the gate as a hand trying to close a water channel. In a planar device the hand presses from above. In a FinFET it can grip several sides of a standing fin. In a GAAFET the channel is more like a tube, or a stack of ribbons, held all the way around. The better the grip, the less current leaks when the device is meant to be off.</p>
        """,
        "These distinctions help when you read technology announcements, compare process nodes, or study device physics as part of a VLSI path. They are also common interview topics: you should be able to say what problem each generation was trying to solve, not just recite the acronyms.",
        [
            "CMOS describes a complementary circuit style that is still standard in digital logic.",
            "FinFETs improved gate control by using a three-dimensional fin-shaped channel.",
            "GAAFETs surround the channel to extend that control further.",
            "The industry moved to new shapes because simple planar shrinking ran into leakage and control limits.",
        ],
        [
            "Introductory device-physics and CMOS digital-design textbooks for planar MOSFETs and complementary logic.",
            "Public technical articles and foundry technology overviews on FinFET and gate-all-around / nanosheet transistors.",
        ],
        '<p>See also the <a href="article-vlsi-roadmap.html">VLSI career roadmap for beginners</a>.</p>',
    )

    article(
        "article-ai-agents.html",
        "How AI Agents Work",
        "AI & ML",
        "A chat model answers one prompt at a time. Many real tasks need more than that: look something up, run a calculation, edit a file, check the result, and try again. “AI agents” are a name for systems that try to do this in a loop, using tools.",
        """
        <p>At a simple level, an agent is a model plus a set of tools plus a control loop. The model is asked to decide the next step. If it wants a tool, the program runs that tool and returns the result. The model then continues until it produces a final answer or hits a limit, such as a maximum number of steps.</p>
        <p>Tools might include a web search, a calculator, a code runner, or a retrieval step like RAG. Memory can be as small as the current conversation, or a longer store of notes. Frameworks can help with this wiring, but the idea does not depend on one library.</p>
        <p>Agents fail in familiar ways. They may call the wrong tool, trust a bad result, loop, or take an action you did not intend. For that reason, permissions, timeouts and human review matter as much as the prompt.</p>
        """,
        """
        <p>Suppose you ask, “What is 17 times the number of days in September, and then summarise a short public article about CMOS.” A simple agent might call a calculator first, then a retrieval or fetch tool, then write a summary that includes the number. A chatbot with no tools would have to rely only on the text in its context window.</p>
        """,
        "Agents are useful when a task naturally breaks into look-up, action and checking. They are a poorer fit when you only need a single, well-specified model call, or when the tools could change something important without supervision. A later learning assistant on this site, if built, should stay limited to public published content and safe actions.",
        [
            "An agent is usually a loop: plan, use a tool, observe, repeat.",
            "Tool quality and permissions matter as much as model quality.",
            "RAG can be one tool among others, not a competing idea.",
            "Limits and review reduce the damage from loops or bad tool use.",
        ],
        [
            "Public documentation and research on tool-using language models and function calling.",
            "Lewis, P. et al. “Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.” NeurIPS, 2020, for the retrieval step that some agents use.",
        ],
        '<p>See also: <a href="article-rag.html">What is RAG?</a>.</p>',
    )

    article(
        "article-nand-reliability.html",
        "Understanding NAND Flash and SSD reliability",
        "SSD & Storage",
        "Flash memory does not last forever in the way a casual user might hope. Each program/erase cycle stresses the device, stored charge can leak over time, and errors become more likely as a part ages or runs hot. Reliability engineering is about understanding those limits and designing around them.",
        """
        <p>NAND flash stores data as charge. Programming and erasing move that charge through an insulator, which gradually wears the cell. Data retention can also change with temperature, time and how worn the cell already is. Controllers use error-correcting codes, wear leveling, spare area and, in many designs, periodic management work to keep user data readable.</p>
        <p>Public product materials often mention figures such as TBW (terabytes written), sometimes MTTF, and UBER. These are specification or statistical figures, not a guarantee for one drive in one machine. SMART attributes can expose usage and health-related signals so a host can watch a drive over time.</p>
        <p>Vendors and customers also run qualification tests. Names such as RDT, PCT, EST and XRDT appear in industry discussions of those programs. The exact procedure, duration and pass criteria are product- and company-specific. This overview stays with public concepts: endurance, retention, error rates, temperature and power-cycle behaviour. It does not describe any internal test flow or confidential data.</p>
        """,
        """
        <p>If a client SSD is rated for a certain TBW and a user writes far less than that over the warranty period, endurance may not be the first concern. In a write-heavy logging system, the same rating could be reached much sooner. In both cases, temperature and power-loss behaviour still matter. The right question is not only “how large is the drive?” but “what does the workload do to the flash?”</p>
        """,
        "These ideas help when you compare public datasheets, think about workload fit, or follow a reliability discussion at a high level. They are also a foundation for later tutorials, which should remain equally careful not to include confidential methods or results.",
        [
            "NAND wears with program/erase use and can lose charge over time.",
            "Controllers and firmware are part of reliability, not just the raw memory.",
            "TBW, MTTF, UBER and SMART figures need to be read as specifications or signals, not as folklore.",
            "Detailed vendor qualification procedures are out of scope unless a public, non-confidential source is being explained.",
        ],
        [
            "JEDEC publications on flash and solid-state drive reliability, for public industry terminology and test families.",
            "Public NVMe and SMART reference material for host-visible status and health reporting.",
            "Vendor public datasheets for the definition of advertised metrics such as TBW, read only as public specifications.",
        ],
        '<p>See also: <a href="article-ssd-architecture.html">SSD Architecture Explained</a>.</p>',
    )

    article(
        "article-python-automation.html",
        "Python automation for engineering data analysis",
        "Programming",
        "Engineering work often produces tables of measurements: a timestamp, a device id, a reading, a pass/fail flag. Doing the same summary by hand in a spreadsheet is slow and easy to get wrong. A short Python script can read the file, clean it, and print a result you can check.",
        """
        <p>A reliable first script does very little: it opens a file, checks the column names, converts text to numbers where needed, drops empty rows, and computes a few summary statistics. Only after that should you add plots or more complicated rules.</p>
        <p>The example below uses Python's built-in <code>csv</code> module so you can run it without extra packages. In a later note, the same idea can be shown with Pandas. The column names are generic. This is not based on any private or company dataset.</p>
        """,
        """
        <pre><button class="copy-btn" type="button" data-copy="#ex-auto">Copy</button><code id="ex-auto">import csv
from collections import defaultdict
from statistics import mean

path = "measurements.csv"  # your own public file
groups = defaultdict(list)

with open(path, newline="", encoding="utf-8") as handle:
    reader = csv.DictReader(handle)
    required = {"group", "value"}
    if not required.issubset(reader.fieldnames or []):
        raise SystemExit(f"Expected columns {required}, got {reader.fieldnames}")
    for row in reader:
        label = row["group"].strip()
        raw = row["value"].strip()
        if not label or not raw:
            continue
        groups[label].append(float(raw))

for label in sorted(groups):
    values = groups[label]
    print(f"{label}: n={len(values)} mean={mean(values):.3f} min={min(values):.3f} max={max(values):.3f}")
</code></pre>
        <p>A matching CSV might look like this:</p>
        <pre><code>group,value
unit-a,1.02
unit-a,0.99
unit-b,1.15
unit-b,1.11
</code></pre>
        """,
        "Use a script like this for lab notes, public benchmark tables, or personal practice data. Keep confidential measurements out of shared repositories. Add tests for empty files and bad numbers before you rely on the output.",
        [
            "Start with reading, cleaning and a few checks, then add analysis.",
            "Make column names and units explicit.",
            "Generic public examples are enough to learn the pattern.",
            "Never commit private or confidential data to a public project.",
        ],
        [
            "Python documentation for the csv module and the statistics library.",
            "Pandas documentation, if you later move the same workflow to DataFrame objects.",
        ],
        '<p>More copyable starter code is on the <a href="programming.html">Programming</a> page.</p>',
    )

    article(
        "article-aiml-interview.html",
        "How to prepare for an AI/ML interview",
        "Interviews",
        "An AI or machine-learning interview is usually not one skill check. You may be asked about fundamentals, about code, about a project you claim to have built, and about how you would design a simple system. Preparing only one of those areas leaves an obvious gap.",
        """
        <p>A practical plan has four strands. First, revise core ideas you can explain on a whiteboard or in conversation: overfitting, training versus inference, classification versus regression, precision and recall, and what a loss function is doing. Second, practise writing clear Python for data handling and simple algorithms. Third, know your own projects in detail, including the data, the metric, a mistake you made and a result you can defend. Fourth, be ready for a small design discussion, such as how you would add retrieval to a question-answering tool.</p>
        <p>It is better to explain a small project honestly than to overclaim a large one. If you used a library you do not understand, that usually becomes visible. Confidential work should be described only at the level you are allowed to share, or omitted.</p>
        """,
        """
        <p>If your sample project is a RAG study assistant, you should be able to answer: how you split documents, how you evaluated answers, what happened when retrieval missed, and what you would change next. A weaker answer is “I used LangChain” with no picture of the data flow.</p>
        """,
        "Use this as a starting plan, then adapt it to the role. A research-leaning interview may ask more about methods and papers. An applied role may spend more time on production constraints, evaluation and communication. Combine this with the starter questions in the interview section.",
        [
            "Cover fundamentals, coding, your projects and a simple design conversation.",
            "Be ready to explain trade-offs, not only definitions.",
            "Know the limits of your own work.",
            "Keep confidential details out of stories and take-home submissions.",
        ],
        [
            "Your own project README files and evaluation notes, which are usually the best revision material.",
            "Standard public references on machine-learning fundamentals and interview practice, used as supplements rather than scripts to memorise.",
        ],
        '<p>Practice questions are collected on the <a href="interviews.html">Interview Preparation</a> page. A sample learning path is in the <a href="roadmap-aiml.html">AI/ML engineer roadmap</a>.</p>',
    )

    vlsi_steps = [
        ("Electronics foundations", "Get solid on circuits, digital logic, and what a MOSFET is doing as a switch."),
        ("Device and CMOS basics", "Study CMOS gates, delay, power and why device physics still matters in design conversations."),
        ("HDL and RTL", "Learn to describe hardware in Verilog or VHDL, start with small blocks, and simulate them."),
        ("Verification", "Practise writing tests, thinking about corner cases, and explaining what it means for a design to be “done”."),
        ("Awareness of the back end", "Learn the vocabulary of synthesis, place and route, timing and design for test, even if you are not a specialist yet."),
        ("Memory and process context", "Know, at a public level, how SRAM, DRAM and NAND differ, and what lithography and etching are trying to do."),
        ("Projects and communication", "Build small, explainable projects and keep notes you could discuss in an interview without any confidential material."),
    ]
    step_html = "".join(
        f'<div class="step"><div class="step-num">{i}</div><div><h3>{t}</h3><p>{d}</p></div></div>'
        for i, (t, d) in enumerate(vlsi_steps, 1)
    )
    article(
        "article-vlsi-roadmap.html",
        "VLSI career roadmap for beginners",
        "Roadmaps",
        "VLSI is a broad field. A beginner can waste months jumping between device physics, hardware-description languages, tools and industry acronyms without a clear order. A simple roadmap will not fit every role, but it can stop the first year from feeling random.",
        f"""
        <p>The sample path below starts with foundations, then moves toward describing and checking digital hardware, with enough process and memory context to follow a conversation. Some people later specialise in design, verification, physical design, devices, packaging or product engineering. You do not need to choose that specialism on day one.</p>
        <div class="roadmap">{step_html}</div>
        <p>This is a starting map, not a promise of a job, and not the only correct order. Formal degree details, if you want them on this site, belong on the About page once you provide them.</p>
        """,
        """
        <p>A student might spend a season on logic and CMOS, then write and simulate an RTL arithmetic block, then add testbenches and a short write-up. Another person already working in software might start with HDL and verification, and fill in device basics alongside. Both paths can be valid.</p>
        """,
        "Use the map to plan reading and projects, then adjust it to the roles you actually want. Interview preparation can follow the same order: be able to explain each stage in plain language before you collect more acronyms.",
        [
            "Foundations first: circuits, logic and the MOSFET as a switch.",
            "RTL and verification skills are a practical core for many digital roles.",
            "Process and memory literacy helps even if you are not a process engineer.",
            "Small, explainable projects beat a long list of tools you cannot discuss.",
        ],
        [
            "Introductory CMOS digital-design and Verilog/VHDL textbooks.",
            "Public foundry or university course materials on devices and digital VLSI, checked for access and licensing before they are added to a resources list.",
        ],
        '<p>Related overviews: <a href="article-cmos-finfet-gaafet.html">CMOS vs FinFET vs GAAFET</a> and the <a href="vlsi.html">VLSI section</a>.</p>',
    )


# ---------------------------------------------------------------- labs
LABS = [
    ("lab-gates", "Logic gate playground", "Gates, adders and a MUX with a live truth table."),
    ("lab-bits", "Number system and bit converter", "Decimal, binary, hex, two's complement, Gray code and float32."),
    ("lab-cache", "Cache simulator", "Direct-mapped or set-associative, LRU or FIFO, hit by hit."),
    ("lab-pipe", "5-stage pipeline visualizer", "IF, ID, EX, MEM, WB with stalls, hazards and CPI."),
    ("lab-branch", "Branch predictor", "1-bit vs 2-bit saturating counters on your own T/N pattern."),
    ("lab-cmos", "CMOS inverter and MOSFET curves", "Inverter transfer curve and Id–Vds curves on a canvas."),
]


def lab_section(lid, title, intro, controls, tries, lessons):
    tries_html = "".join(f"<li>{t}</li>" for t in tries)
    links = " · ".join(lesson_link(l) for l in lessons)
    return f'''
    <section class="lab" id="{lid}" aria-labelledby="{lid}-h">
      <h2 id="{lid}-h">{title}</h2>
      <p>{intro}</p>
      <div class="lab-box">{controls}</div>
      <details class="lab-try" open><summary>Try this</summary><ol>{tries_html}</ol></details>
      <p class="muted small">Read the theory: {links}</p>
    </section>'''


def build_labs():
    opts = lambda vals, sel=None: "".join(f'<option value="{v}"{" selected" if str(v) == str(sel) else ""}>{lab}</option>' for v, lab in vals)
    sections = [
        lab_section("lab-gates", "Logic gate playground",
            "I pick a gate or a small circuit, then tap the input bits to flip them. The output LEDs and the highlighted row of the truth table update immediately. This is the fastest way I know to make gate behaviour stick.",
            '<div class="chip-row" data-g-pick role="group" aria-label="Choose a gate or circuit"></div>'
            '<div class="gate-io"><div><p class="lab-label">Inputs (tap to flip)</p><div class="bit-row" data-g-ins></div></div>'
            '<div><p class="lab-label">Outputs</p><div class="bit-row" data-g-outs></div></div></div>'
            '<p class="gate-eq"><code data-g-eq></code></p>'
            '<div class="table-wrap"><table class="lab-table truth" data-g-table></table></div>',
            ["Pick <strong>NAND</strong> and find the only input that gives 0. Then do the same for <strong>NOR</strong>.",
             "Pick <strong>Full adder</strong> and set A = 1, B = 1, Cin = 1. Check that Sum and Cout read binary 11, which is 3.",
             "Pick <strong>2:1 MUX</strong>, set I0 = 0 and I1 = 1. Now Y follows S, so the MUX acts like a wire. Which settings make it act like NOT S?",
             "Compare the XOR and XNOR truth tables. XNOR is 1 when the inputs are equal, which is why it is used in comparators."],
            ["vlsi/boolean-logic", "comp-arch/logic-building-blocks", "interviews/hardware-combinational-teasers"]),
        lab_section("lab-bits", "Number system and bit converter",
            "I type a number in decimal, hex (0x…) or binary (0b…), choose a bit width, and see every view of the same bits. The second box shows how a decimal number is really stored as a 32-bit IEEE-754 float.",
            '<div class="lab-form"><label>Integer <input type="text" data-b-in value="-42" inputmode="text" autocomplete="off" spellcheck="false"></label>'
            f'<label>Bit width <select data-b-width>{opts([(8, "8-bit"), (16, "16-bit"), (32, "32-bit")], 8)}</select></label></div>'
            '<div data-b-out aria-live="polite"></div>'
            '<div class="lab-form"><label>Float32 value <input type="text" data-f-in value="0.1" inputmode="decimal" autocomplete="off" spellcheck="false"></label></div>'
            '<p class="small muted"><span class="fs">sign</span> <span class="fe">exponent (8 bits)</span> <span class="ff">fraction (23 bits)</span></p>'
            '<div data-f-out aria-live="polite"></div>',
            ["Type <code>-1</code> in 8-bit mode. Why is it 1111 1111? Now try <code>-128</code> and <code>127</code>.",
             "Type <code>0x3C</code>. You should get 60. Switch to 16-bit and see the extra zeros on the left.",
             "Count from 5 to 8 and watch the Gray code: only one bit changes each step.",
             "Type <code>0.1</code> in the float box. The stored value is not exactly 0.1. Then try <code>0.5</code>, which is exact. Why?",
             "Try <code>1e-40</code> to see a subnormal number, and <code>1e39</code> to see infinity."],
            ["comp-arch/number-systems", "comp-arch/data-representation", "vlsi/boolean-logic"]),
        lab_section("lab-cache", "Cache simulator",
            "I choose the cache shape and a list of byte addresses. For every access the simulator splits the 16-bit address into tag, index and offset, says hit or miss, and shows what was evicted. At the end it shows the cache contents and the hit rate.",
            '<div class="lab-form">'
            f'<label>Cache size <select data-c-size>{opts([(32, "32 B"), (64, "64 B"), (128, "128 B"), (256, "256 B"), (512, "512 B"), (1024, "1 KiB"), (4096, "4 KiB")], 256)}</select></label>'
            f'<label>Block size <select data-c-block>{opts([(4, "4 B"), (8, "8 B"), (16, "16 B"), (32, "32 B"), (64, "64 B")], 16)}</select></label>'
            f'<label>Associativity <select data-c-ways>{opts([(1, "Direct-mapped"), (2, "2-way"), (4, "4-way"), ("full", "Fully associative")], 1)}</select></label>'
            f'<label>Replacement <select data-c-policy>{opts([("LRU", "LRU"), ("FIFO", "FIFO")])}</select></label>'
            f'<label>Preset <select data-c-preset>{opts([("", "Choose…"), ("walk", "Array walk (spatial locality)"), ("conflict", "Ping-pong conflict, direct-mapped"), ("conflict2", "Same addresses, 2-way"), ("lrufifo", "LRU vs FIFO (switch policy)"), ("thrash", "5 blocks in 4 lines (LRU thrash)")])}</select></label>'
            '</div>'
            '<label class="block-label">Addresses (decimal or hex, separated by spaces)<textarea data-c-addrs rows="2" spellcheck="false">0 4 8 12 16 20 24 28 32 36 40 44 48 52 56 60</textarea></label>'
            '<p><button type="button" class="btn btn-primary" data-c-run>Run</button></p>'
            '<div data-c-out aria-live="polite"></div>',
            ["Run the <strong>array walk</strong> preset. With 16-byte blocks and 4-byte steps, why are exactly 3 out of every 4 accesses hits?",
             "Load <strong>Ping-pong conflict</strong>. Both addresses land in set 0 of a direct-mapped cache, so every access misses. Then load the 2-way preset and see the misses disappear.",
             "Load <strong>LRU vs FIFO</strong>, run it, then switch the policy to FIFO. Which policy wins on this sequence, and why?",
             "Load the <strong>thrash</strong> preset. Five blocks cycle through a 4-line LRU cache and every access misses. Change the size to 128 B and run again.",
             "Make the block size 64 B in a 256 B cache and work out by hand how many offset and index bits you expect before you press Run."],
            ["comp-arch/cache-basics", "comp-arch/cache-mapping", "comp-arch/replacement-write-policies"]),
        lab_section("lab-pipe", "5-stage pipeline visualizer",
            "I type a few RISC-V style instructions and the visualizer draws the classic IF, ID, EX, MEM, WB diagram. Stall cycles are shown in red, and a held fetch is shown in grey. I can switch forwarding on and off to see the difference. The register file writes in the first half of a cycle and reads in the second half, as in the textbook design. Branches are not modelled here.",
            '<div class="lab-form">'
            f'<label>Preset <select data-p-preset>{opts([("", "Choose…"), ("loaduse", "Load-use hazard"), ("chain", "Chain of dependent ALU ops"), ("independent", "Independent instructions"), ("reorder", "Two loads then an add"), ("reordered", "Same work, reordered by hand")])}</select></label>'
            '<label class="check"><input type="checkbox" data-p-fwd checked> Forwarding on</label></div>'
            '<label class="block-label">Program (add, sub, and, or, xor, addi, lw, sw, nop)<textarea data-p-prog rows="5" spellcheck="false">lw x1, 0(x2)\nadd x3, x1, x4\nsub x5, x3, x6\nsw x5, 8(x2)</textarea></label>'
            '<p><button type="button" class="btn btn-primary" data-p-run>Run</button></p>'
            '<div data-p-out aria-live="polite"></div>',
            ["With the default program and forwarding on, find the single load-use stall. Why can't forwarding remove it?",
             "Turn forwarding off. How many stall cycles appear now, and which instructions cause them?",
             "Load <strong>Chain of dependent ALU ops</strong>. With forwarding there are no stalls; without it, every instruction waits 2 cycles.",
             "Compare <strong>Two loads then an add</strong> with the <strong>reordered</strong> version. Moving an independent load into the gap hides the load-use stall. This is what compilers do.",
             "Write your own program where an instruction uses a register written 2 instructions earlier. Without forwarding, it should need exactly 1 stall."],
            ["comp-arch/pipelining-basics", "comp-arch/pipeline-hazards", "comp-arch/performance-cpi"]),
        lab_section("lab-branch", "Branch predictor",
            "I type a pattern of branch outcomes, T for taken and N for not taken, and compare a 1-bit predictor with a 2-bit saturating counter. Green means the guess was right and red means it was wrong.",
            '<div class="lab-form"><label>Outcomes <input type="text" data-br-in value="TTTN TTTN TTTN" autocomplete="off" spellcheck="false"></label>'
            f'<label>2-bit start state <select data-br-init>{opts([(0, "0 strong N"), (1, "1 weak N"), (2, "2 weak T"), (3, "3 strong T")], 1)}</select></label></div>'
            '<p class="chip-row"><button type="button" class="chip-btn" data-br-preset="TTTN TTTN TTTN">Loop of 4</button><button type="button" class="chip-btn" data-br-preset="TTTTTTTTN TTTTTTTTN">Loop of 9</button><button type="button" class="chip-btn" data-br-preset="TNTNTNTNTNTN">Alternating</button><button type="button" class="chip-btn" data-br-preset="TTTTTTTTTTTT">Always taken</button></p>'
            '<div data-br-out aria-live="polite"></div>',
            ["On the loop of 4 pattern, the 1-bit predictor is wrong twice per loop (at the exit and again at the re-entry). The 2-bit counter is wrong only once. Check this in the table.",
             "Try the alternating pattern. Both simple predictors do badly here. What kind of predictor would do better? (Hint: one that remembers history.)",
             "Change the 2-bit start state to strong T and see how the first few guesses change.",
             "Make a long loop such as 19 T's and one N. What accuracy does the 2-bit predictor approach?"],
            ["comp-arch/branch-prediction", "comp-arch/pipeline-hazards"]),
        lab_section("lab-cmos", "CMOS inverter and MOSFET curves",
            "This lab draws curves from the simple long-channel square-law model, so the shapes are right even though real transistors have more effects. VDD is 1.2 V. In inverter mode I can make the pMOS stronger or weaker and watch the switching point move.",
            '<div class="lab-form">'
            f'<label>Plot <select data-m-mode>{opts([("vtc", "Inverter transfer curve (VTC)"), ("idvd", "nMOS Id–Vds curves")])}</select></label>'
            '<label>pMOS / nMOS strength (kp/kn) <span data-m-ratio-v></span><input type="range" min="0.2" max="3" step="0.1" value="1" data-m-ratio></label>'
            '<label>Threshold |Vt| <span data-m-vt-v></span><input type="range" min="0.2" max="0.6" step="0.01" value="0.4" data-m-vt></label></div>'
            '<canvas class="lab-canvas" width="1200" height="720" aria-label="Transistor curve plot"></canvas>'
            '<p class="small" data-m-info aria-live="polite"></p>',
            ["Set kp/kn to 1. The green dot (VM) should sit at 0.6 V, exactly half of VDD.",
             "Lower kp/kn to 0.4, which is a weak pMOS. VM moves left. This is why pMOS transistors are usually drawn about 2 to 3 times wider than nMOS.",
             "Switch to Id–Vds curves and raise |Vt|. The currents drop, and the curve for Vgs = 0.6 V disappears once Vt reaches 0.6 V.",
             "In Id–Vds mode, find where each curve stops rising steeply. That knee is Vds = Vgs − Vt, the start of saturation."],
            ["vlsi/mosfet", "vlsi/cmos-gates", "vlsi/power-and-timing"]),
    ]
    cards = "".join(f'<a class="lab-card" href="#{lid}"><strong>{t}</strong><span>{d}</span></a>' for lid, t, d in LABS)
    body = f"""
    <section class="page-hero">
      <div class="wrap">
        <p class="section-kicker">02 · Learning Hub · Simulators</p>
        <h1>Learning simulators</h1>
        <p class="lede">For reliability tools (Weibull, FIT, NAND, SMART, test data and FA), see the <a href="reliability-labs.html">engineering labs</a>. These are small simulators I built to make the hard topics click. Change a setting, press Run, and see what the hardware does. Everything runs in your browser, with nothing to install and no login.</p>
        <div class="lab-cards">{cards}</div>
      </div>
    </section>
    <div class="wrap labs">{"".join(sections)}
      <noscript><p class="note">The labs need JavaScript. The lessons linked under each lab explain the same ideas in text.</p></noscript>
    </div>"""
    page("labs.html", "Learning simulators", "Labs", body, "Interactive simulators for logic gates, number systems, caches, pipelines, branch predictors and CMOS curves.", scripts=("labs-core.js", "labs.js"))


# ---------------------------------------------------------------- mock tests
def load_mock_tests():
    index = {le["id"]: le for c in COURSES for le in c["lessons"]}
    tests, cur, q = [], None, None
    for raw in (ROOT / "content" / "mock-tests.txt").read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not line or (line.startswith("# ") or line == "#"):
            continue
        m = re.match(r"^## test:\s*([a-z0-9-]+)\s*\|\s*(.+?)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*$", line)
        if m:
            cur = {"slug": m.group(1), "title": m.group(2), "minutes": int(m.group(3)), "count": int(m.group(4)), "blurb": "", "qs": []}
            tests.append(cur); q = None
            continue
        if line.startswith("> "):
            cur["blurb"] = line[2:].strip(); continue
        if line.startswith("@include "):
            lid = line.split(None, 1)[1].strip()
            if lid not in index:
                raise SystemExit(f"mock-tests.txt: unknown lesson {lid}")
            for item in index[lid]["quiz"]:
                if "above" in item["q"]:
                    continue  # needs the lesson's context
                cur["qs"].append({"q": item["q"], "opts": [o for o, _ in item["opts"]], "a": next(i for i, (_, ok) in enumerate(item["opts"]) if ok), "exp": item["exp"], "src": lid})
            continue
        if line.startswith("? "):
            q = {"q": line[2:].strip(), "opts": [], "a": None, "exp": "", "src": ""}
            cur["qs"].append(q); continue
        if line.startswith(("- ", "+ ")) and q is not None:
            if line[0] == "+":
                q["a"] = len(q["opts"])
            q["opts"].append(line[2:].strip()); continue
        if line.startswith("= ") and q is not None:
            q["exp"] = line[2:].strip(); continue
        raise SystemExit(f"mock-tests.txt: cannot read line: {line}")
    for t in tests:
        seen = set()
        for x in t["qs"]:
            assert x["a"] is not None and 2 <= len(x["opts"]) <= 5 and x["exp"], f"{t['slug']}: bad question {x['q']}"
            assert len(set(x["opts"])) == len(x["opts"]), f"{t['slug']}: duplicate options in {x['q']}"
            assert x["q"] not in seen, f"{t['slug']}: duplicate question {x['q']}"
            seen.add(x["q"])
        assert len(t["qs"]) >= 30, f"{t['slug']}: bank has only {len(t['qs'])} questions"
        assert t["count"] <= len(t["qs"])
    return tests


def build_mock_tests():
    tests = load_mock_tests()
    bank = [{"slug": t["slug"], "title": t["title"], "minutes": t["minutes"], "count": t["count"],
             "qs": [[x["q"], x["opts"], x["a"], x["exp"]] for x in t["qs"]]} for t in tests]
    (ROOT / "js" / "mock-bank.js").write_text(
        "/* Generated by build.py from content/mock-tests.txt. Do not edit by hand. */\nwindow.MOCK_TESTS=" +
        json.dumps(bank, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    STATS["mock"] = {t["slug"]: len(t["qs"]) for t in tests}
    cards = "".join(
        f'''<article class="card mock-card" data-mock="{t['slug']}">
          <h3>{esc(t['title'])}</h3>
          <p>{esc(t['blurb'])}</p>
          <p class="mock-meta"><span>{t['count']} questions</span><span>{t['minutes']} minutes</span><span>Bank of {len(t['qs'])}</span></p>
          <p class="mock-best muted" data-best="{t['slug']}">Not attempted yet</p>
          <button type="button" class="btn btn-primary" data-start="{t['slug']}">Start test</button>
        </article>''' for t in tests)
    body = f"""
    <section class="page-hero">
      <div class="wrap">
        <p class="section-kicker">Practice</p>
        <h1>Mock tests</h1>
        <p class="lede">Timed tests like the online rounds that many companies use for freshers and early-career roles. Every attempt picks a fresh random set of questions from a bigger bank, so you can retake them.</p>
        <ul class="mock-rules">
          <li>The timer starts when you press Start. The test submits itself when the time runs out.</li>
          <li>There is no negative marking. You can change answers until you submit.</li>
          <li>At the end you get your score, your time, and the correct answer with a short explanation for every question.</li>
          <li>Your best score is saved only in this browser.</li>
        </ul>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="grid grid-3 mock-list" data-mock-list>{cards}</div>
        <div class="mock-run" data-mock-run hidden></div>
        <noscript><p class="note">The mock tests need JavaScript. The practice questions in the <a href="interviews.html">Interview Preparation</a> course work without it.</p></noscript>
        <p class="muted small mock-foot">Want to learn before testing? Work through the <a href="interviews.html">Interview Preparation</a> course, the <a href="comp-arch.html">Computer Architecture</a> course, and the <a href="labs.html">Labs</a>.</p>
      </div>
    </section>"""
    page("mock-tests.html", "Mock Tests", "Mock Tests", body, "Timed mock tests for aptitude, logical reasoning, digital logic and VLSI, computer architecture and AI/ML, with answers and explanations.", scripts=("mock-bank.js", "mock-tests.js"))


# ---------------------------------------------------------------- Research Explained
RESEARCH = []
RESEARCH_PREREQ = {
    "tddb-nanosheet-self-heating": [("reliability/weibull-analysis", "Weibull analysis"), ("reliability/tddb-bti-hci", "gate oxide wear-out")],
    "wafer-map-open-set": [("ai-ml/cnn-rnn", "CNN basics"), ("reliability/spc-control-charts", "SPC")],
}
RESEARCH_SECTIONS = ["why", "problem", "gap", "method", "deep-dive", "setup", "results", "learned", "strengths", "limitations", "perspective", "future", "references"]


def load_research():
    """Parse content/research/*.txt into explainer dicts (see the format in the files)."""
    items = []
    for path in sorted((ROOT / "content" / "research").glob("*.txt")):
        head, _, rest = path.read_text(encoding="utf-8").partition("\n---\n")
        meta = {}
        for line in head.splitlines():
            if line.strip():
                k, _, v = line.partition(":")
                meta[k.strip()] = v.strip()
        for key in ("title", "slug", "area", "paper", "authors", "venue", "year", "link", "access", "summary"):
            assert meta.get(key), f"{path.name}: missing {key}"
        r = dict(meta, file=f"research-{meta['slug']}.html", tldr=[], sections=[], glossary=[], quiz=[])
        mode, cur = None, None
        for line in rest.splitlines():
            st = line.strip()
            if st == "@tldr":
                mode = "tldr"; continue
            if st == "@glossary":
                mode = "glossary"; continue
            if st == "@quiz":
                mode = "quiz"; continue
            if line.startswith("## "):
                title, _, sid = line[3:].partition(" | ")
                cur = {"title": title.strip(), "id": sid.strip(), "body": []}
                r["sections"].append(cur); mode = "body"; continue
            if mode == "tldr" and st.startswith("- "):
                r["tldr"].append(st[2:])
            elif mode == "body":
                cur["body"].append(line)
            elif mode == "glossary" and st.startswith("- "):
                term, _, meaning = st[2:].partition(" | ")
                r["glossary"].append((term.strip(), meaning.strip()))
            elif mode == "quiz":
                if st.startswith("? "):
                    r["quiz"].append({"q": st[2:], "opts": [], "exp": ""})
                elif st.startswith(("- ", "+ ")) and r["quiz"]:
                    r["quiz"][-1]["opts"].append((st[2:], st[0] == "+"))
                elif st.startswith("= ") and r["quiz"]:
                    r["quiz"][-1]["exp"] = st[2:]
        assert len(r["tldr"]) == 3, f"{path.name}: TL;DR needs exactly 3 lines"
        assert [s["id"] for s in r["sections"]] == RESEARCH_SECTIONS, f"{path.name}: sections must be {RESEARCH_SECTIONS}"
        assert 4 <= len(r["quiz"]) <= 5, f"{path.name}: needs 4-5 quiz questions"
        for q in r["quiz"]:
            assert sum(ok for _, ok in q["opts"]) == 1, f"{path.name}: one right answer: {q['q']}"
        assert r["glossary"], f"{path.name}: glossary box is empty"
        for s in r["sections"]:
            s["body"] = "\n".join(s["body"]).strip()
        items.append(r)
    return items


def glossary_target(lid):
    """Glossary entries can point to a lesson id or to a research page (file.html#anchor)."""
    if ".html" in lid:
        fname = lid.split("#")[0]
        r = next((x for x in RESEARCH if x["file"] == fname), None)
        assert r, f"Glossary link to unknown research page: {lid}"
        return f'<a href="{esc(lid)}">Research: {esc(r["title"])}</a>'
    return lesson_link(lid, "Lesson: " + LESSON_TITLES[lid])


def research_card(r):
    return (f'<a class="card rx-card" href="{r["file"]}"><div class="meta"><span class="badge">{esc(r["area"])}</span> {esc(r["venue"].split(",")[0])} · {esc(r["year"])}</div>'
            f'<h3>{esc(r["title"])}</h3><p>{esc(r["summary"])}</p><p class="rx-paper small muted">Paper: {esc(r["paper"])}</p></a>')


def research_citation(r):
    access = course_engine.inline(r["access"], course_engine.Ctx(RESOLVE, DIAGRAMS))
    return (f'<div class="rx-cite"><p class="rx-cite-label">Paper information</p><p class="rx-cite-title"><a href="{esc(r["link"])}" rel="noopener noreferrer">{esc(r["paper"])}</a></p>'
            f'<p>{esc(r["authors"])}</p><p><em>{esc(r["venue"])}</em>, {esc(r["year"])} · <a href="{esc(r["link"])}" rel="noopener noreferrer">{esc(r["link"].replace("https://", ""))}</a></p>'
            f'<p class="small muted">{access}</p></div>')


def build_research_pages():
    entries = []
    for idx, r in enumerate(RESEARCH):
        ctx = course_engine.Ctx(RESOLVE, DIAGRAMS)
        secs, toc, words = [], [], 0
        for s in r["sections"]:
            body = course_engine.md(s["body"], ctx)
            words += len(course_engine.plain(s["body"]).split())
            secs.append(f'<section class="rx-sec" id="{s["id"]}" aria-labelledby="{s["id"]}-h"><h2 id="{s["id"]}-h">{esc(s["title"])}</h2>{body}</section>')
            toc.append(f'<li><a href="#{s["id"]}">{esc(s["title"])}</a></li>')
        toc.append('<li><a href="#glossary-box">Glossary</a></li><li><a href="#quiz-h">Quiz</a></li>')
        tldr = "".join(f"<li>{course_engine.inline(x, ctx)}</li>" for x in r["tldr"])
        gl = "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in r["glossary"])
        others = [x for x in RESEARCH if x is not r]
        more = "".join(research_card(x) for x in others)
        mins = max(5, round((words + 15 * len(r["quiz"])) / 190))
        body = f"""
    <div class="wrap rx-layout">
      <article class="rx-article">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="research.html">Research Explained</a> / <span>{esc(r['area'])}</span></nav>
        <p class="section-kicker">Research Explained · {esc(r['area'])}</p>
        <h1>{esc(r['title'])}</h1>
        <p class="lesson-meta"><span>About {mins} min read</span><span>Paper from {esc(r['year'])}</span><span>Last updated {course_engine.UPDATED}</span></p>
        <p class="lesson-facts"><span><b>Level</b> Advanced</span><span><b>Prerequisites</b> {", ".join(lesson_link(a, b) for a, b in RESEARCH_PREREQ.get(r["slug"], []))}</span><span><b>Type</b> Paper review</span></p>
        {research_citation(r)}
        <section class="rx-tldr" aria-labelledby="tldr-h"><h2 id="tldr-h">Executive summary</h2><ol>{tldr}</ol></section>
        <details class="toc-box rx-toc"><summary><span>On this page</span></summary><ol>{''.join(toc)}</ol></details>
        <div class="prose lesson-body">{''.join(secs)}</div>
        <aside class="rx-glossary" id="glossary-box" aria-labelledby="glossary-box-h"><h2 id="glossary-box-h">Glossary box</h2><dl>{gl}</dl>
          <p class="small muted">More terms in the <a href="glossary.html">site glossary</a>.</p></aside>
        {course_engine.quiz_html(r)}
        <p class="small muted rx-note"><strong>Author's note:</strong> this is a paper review, not my own experiment. All numbers in the summary, setup and results come from the paper. "What I learned", "Strengths", "Limitations", "My engineering perspective" and my ideas under "Future work" are my own opinions. The diagrams are my own simple sketches, not the paper's figures. For the full details, read the original paper linked above.</p>
        <section class="section-tight"><h2>More research explained</h2><div class="grid grid-2">{more}</div>
          <p><a class="btn btn-ghost" href="research.html">All papers</a></p></section>
      </article>
    </div>"""
        page(r["file"], r["title"], "Research", body, f"{r['summary'][:150]}")
        entries.append({"t": r["title"], "u": r["file"], "c": "Research Explained", "h": [s["title"] for s in r["sections"]] + ctx.headings + [r["paper"]],
                        "x": " ".join(r["tldr"]) + " " + " ".join(course_engine.plain(s["body"]) for s in r["sections"])[:2400] + " " + r.get("tags", "")})
    cards = "".join(research_card(r) for r in RESEARCH)
    tracks = "".join(f'<div class="card track-card"><p class="meta">{esc(k)}</p><h3>{esc(n)}</h3><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for k, n, items in RESEARCH_TRACKS)
    template = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in [
        ("Paper information:", "title, authors, journal or conference, year and DOI."),
        ("Executive summary:", "the main contribution in 3 to 5 lines."),
        ("Industry problem:", "why this matters in real production or products."),
        ("Research gap:", "what earlier methods could not do."),
        ("Proposed method:", "what the authors did that is new."),
        ("Technical deep dive:", "the terms, equations, architecture or physics."),
        ("Dataset and experimental setup:", "where the data came from, sample size, conditions and baselines."),
        ("Key results:", "the paper's actual numbers and what they mean."),
        ("What I learned:", "what changed in my own thinking."),
        ("Strengths and Limitations:", "what is solid, and what is assumed or missing."),
        ("My engineering perspective:", "how it could be used in a real engineering workflow."),
        ("Future work:", "the authors' next steps and my own ideas, clearly separated."),
        ("References:", "the original paper and supporting sources."),
    ])
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">01 · Engineering Expertise · Research Explained</p>
        <h1>Research paper reviews</h1>
        <p class="lede">My goal here is not to summarise papers. It is to read them the way an engineer should: understand the problem, check the method and the data, challenge the results, and ask what it would mean in a real reliability or quality workflow. I prefer fewer papers with deeper analysis.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><p class="section-kicker">Reviews</p><h2>Published reviews</h2></div></div>
        <div class="grid grid-2">{cards}</div>
      </div>
    </section>
    <section class="section" id="themes">
      <div class="wrap">
        <div class="section-head"><div><p class="section-kicker">Research themes</p><h2>{esc(RESEARCH_THEME)}</h2>
          <p class="muted">My primary research theme. It joins my practical domain, NAND and SSD reliability, with my supporting skill, data analysis and AI. Track A comes first; Track C is the supporting specialisation.</p></div></div>
        <div class="grid grid-3">{tracks}</div>
      </div>
    </section>
    <section class="section" id="method">
      <div class="wrap grid grid-2">
        <div class="prose">
          <h2>How I read a paper: 3 passes</h2>
          <ol>
            <li><strong>Pass 1: understand the problem.</strong> Abstract, introduction, conclusion and figures. What problem are the authors solving, and why now?</li>
            <li><strong>Pass 2: understand the method.</strong> Methodology, equations, experiment setup, datasets and baseline comparisons, in detail.</li>
            <li><strong>Pass 3: think like an engineer.</strong> Challenge the results. Is the dataset representative? Is the comparison fair? Would it work in production? Is there another explanation?</li>
          </ol>
          <h3>My rules</h3>
          <p>I pick peer-reviewed papers, preferably open access so you can read the original too. Numbers come from the paper and I keep them separate from my own opinions and my own synthetic experiments. Every review gives the DOI. Diagrams are my own simple sketches.</p>
        </div>
        <div class="prose">
          <h2>The review template</h2>
          <ol class="template-list">{template}</ol>
          <p class="small muted">Each review also ends with a glossary box and a short quiz. New to the basics? Start with the <a href="reliability.html">reliability knowledge base</a>.</p>
        </div>
      </div>
    </section>"""
    page("research.html", "Research Explained", "Research", body,
         "Engineering reviews of semiconductor reliability and quality research papers: problem, gap, method, data, results, limitations and my perspective.")
    entries.append({"t": "Research Explained", "u": "research.html", "c": "Research Explained", "h": [r["title"] for r in RESEARCH],
                    "x": "Industry-level explainers of recent research papers on VLSI, reliability, quality and yield."})
    return entries


RESEARCH_THEME = "Data-Driven Reliability Engineering for NAND Flash and SSD Systems"
# (track label, name, [items]); items are HTML built lazily because lesson links need the course index.
RESEARCH_TRACKS = []


def build_tracks():
    L = lesson_link
    planned = '<span class="badge badge-soon">Planned</span>'
    RESEARCH_TRACKS[:] = [
        ("Track A · primary", "SSD & NAND Reliability", [
            f"NAND flash retention and data degradation · {L('reliability/endurance-retention', 'notes')}",
            f"Read disturb and program disturb · {L('reliability/endurance-retention', 'notes')}",
            f"RBER and ECC-based reliability monitoring · {L('reliability/ecc-rber-uber', 'notes')}",
            'Wear-out modelling and endurance prediction · <a href="reliability-labs.html#lab-nand">lab</a>',
            f"SSD health monitoring using SMART parameters · {L('reliability/smart-health', 'notes')} · <a href='reliability-labs.html#lab-smart'>lab</a>",
            f"Reliability of QLC NAND {planned}",
        ]),
        ("Track B", "Semiconductor Reliability", [
            f"TDDB lifetime modelling · <a href='research-tddb-nanosheet-self-heating.html'>paper review</a> · {L('reliability/tddb-bti-hci', 'notes')}",
            f"Electromigration and lifetime prediction · {L('reliability/electromigration', 'notes')}",
            f"Thermal stress and device reliability · {L('reliability/package-reliability', 'notes')}",
            f"Failure mechanism identification · {L('reliability/failure-mechanisms', 'notes')} · <a href='reliability-labs.html#lab-fa'>FA tree</a>",
            f"Statistical reliability modelling · {L('reliability/weibull-analysis', 'notes')} · <a href='reliability-labs.html#lab-weibull'>lab</a>",
        ]),
        ("Track C · supporting", "AI for Quality & Reliability", [
            'Anomaly detection in engineering data · <a href="reliability-labs.html#lab-smart">lab</a>',
            'Wafer map defect classification · <a href="research-wafer-map-open-set.html">paper review</a>',
            f"Explainable AI for failure analysis {planned}",
            f"Predictive maintenance and health monitoring · {L('reliability/smart-health', 'notes')}",
            f"LLM-assisted engineering knowledge retrieval {planned}",
        ]),
    ]


def expertise_areas():
    L = lambda lid: RESOLVE(lid)
    return [
        ("shield", "Semiconductor Reliability", "reliability.html",
         "Bathtub curve, FIT and MTTF, Weibull analysis, Arrhenius acceleration, confidence limits and the main failure mechanisms.",
         ["reliability/what-is-reliability", "reliability/weibull-analysis", "reliability/accelerated-life-testing", "reliability/failure-mechanisms"]),
        ("ssd", "NVM & SSD Quality Engineering", L("reliability/nand-architecture-rel"),
         "NAND endurance, data retention, read disturb, ECC and RBER, SMART health data and SSD qualification.",
         ["reliability/endurance-retention", "reliability/ecc-rber-uber", "reliability/smart-health", "reliability/ssd-qualification"]),
        ("lab", "Reliability Testing & Qualification", L("reliability/qualification-basics"),
         "How a qualification plan is built: HTOL, temperature cycling, humidity, ESD and latch-up, each in a standard 10-field test format.",
         ["reliability/qualification-basics", "reliability/life-tests", "reliability/environmental-tests", "reliability/test-planning"]),
        ("search", "Failure Analysis & RCA", L("reliability/fa-workflow"),
         "The FA workflow from verification to physical analysis, 8D and root cause analysis, FMEA, and an interactive FA decision tree.",
         ["reliability/fa-workflow", "reliability/rca-8d", "reliability/fmea", "reliability/spc-control-charts"]),
        ("book", "Research Paper Reviews", "research.html",
         "Critical reviews of reliability and quality papers in a fixed engineering template, with the paper's own numbers.",
         []),
        ("proj", "Engineering Projects & Labs", "reliability-labs.html",
         "Six interactive labs on synthetic data: Weibull, FIT and sample size, a NAND model, a SMART analyzer, test data analysis and an FA tree.",
         []),
        ("code", "Technical Articles", "#articles",
         "Standalone articles on statistics, data analysis with Python and storage topics that support the reliability work.",
         ["reliability/python-reliability", "reliability/doe-statistics"]),
    ]


REL_LABS = [
    ("lab-weibull", "Weibull reliability analysis lab", "Generate failure times, fit β and η, plot R(t) with confidence bands, and compare two populations."),
    ("lab-fit", "FIT, acceleration and sample size", "Arrhenius AF, chi-square FIT upper bounds, MTTF, AFR and the zero-failure sample size."),
    ("lab-nand", "NAND reliability simulator", "An educational model of RBER versus P/E cycles, retention, temperature and reads."),
    ("lab-smart", "SSD SMART health analyzer", "A synthetic NVMe health log with trends, anomaly flags, correlation and an interpretation."),
    ("lab-qualdata", "Reliability test data analysis", "Pre/post stress data: distribution by lot, outliers, paired and Welch tests, failure rate with confidence."),
    ("lab-fa", "Failure analysis decision tree", "Step through the questions I ask when a hypothetical failure comes in."),
]


def area_card(a):
    icon, title, href, text, lessons = a
    links = "".join(f"<li>{lesson_link(l)}</li>" for l in lessons)
    return (f'<article class="card area-card"><div class="icon">{ICON[icon]}</div><h3><a href="{href}">{esc(title)}</a></h3><p>{esc(text)}</p>'
            + (f'<ul class="area-links">{links}</ul>' if links else f'<p><a class="more" href="{href}">Open</a></p>') + '</article>')


def build_home():
    areas = expertise_areas()
    exp_cards = "".join(card(href, icon, esc(title), esc(text)) for icon, title, href, text, _ in areas if not href.startswith("#"))
    exp_cards += card("expertise.html#articles", "code", "Technical Articles", esc(areas[-1][3]))
    lab_cards = "".join(f'<a class="lab-card" href="reliability-labs.html#{lid}"><strong>{esc(t)}</strong><span>{esc(d)}</span></a>' for lid, t, d in REL_LABS)
    hub = [
        ("explore.html", "book", "Courses", f"{len(COURSES)} free courses with chapters, short lessons, diagrams, takeaways and quizzes."),
        ("glossary.html", "book", "Glossary", f"{len(GLOSSARY_ALL)} terms in plain language, linked to lessons and reviews."),
        ("roadmaps.html", "map", "Learning roadmaps", "Step-by-step paths for VLSI design, verification, validation, storage and AI/ML."),
        ("mock-tests.html", "interview", "Mock tests", "Timed practice tests with scoring and explanations."),
        ("programming.html", "code", "Programming & AI/ML", "Python, C, data handling and the AI/ML course."),
        ("news.html", "news", "Tech news", "Dated, sourced notes on chips, memory, AI and quantum."),
    ]
    hub_cards = "".join(card(h, i, t, esc(d)) for h, i, t, d in hub)
    latest = CHANGELOG[:3]
    updates_strip = "".join(
        f'<li><time datetime="{e["date"]}">{fmt_date(e["date"])}</time>'
        f'<a href="whats-new.html#u-{e["slug"]}">{esc(e["title"])}</a></li>'
        for e in latest
    )
    body = f"""
    <section class="hero">
      <div class="wrap hero-grid">
        <div>
          <p class="kicker">{esc(FULL_NAME)} · Semiconductor Reliability &amp; Quality Engineering</p>
          <h1>Understanding Semiconductor Reliability.<span class="accent">Engineering Better Quality.</span></h1>
          <p class="lede">{esc(INTRO)}</p>
          <div class="chips">
            <span class="chip">Semiconductor reliability</span>
            <span class="chip">NVM &amp; SSD quality</span>
            <span class="chip">Failure analysis</span>
            <span class="chip">Reliability data analytics</span>
          </div>
          <div class="actions">
            <a class="btn btn-primary" href="expertise.html">Explore my engineering work</a>
            <a class="btn btn-ghost" href="reliability.html">Reliability knowledge base</a>
            <a class="btn btn-ghost" href="about.html">About me</a>
          </div>
        </div>
        {portrait_html()}
      </div>
    </section>
    <section class="section-tight">
      <div class="wrap"><blockquote class="core-quote"><p>{esc(CORE_MESSAGE)}</p></blockquote></div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="section-kicker">01 · Engineering Expertise</p>
            <h2>Reliability, quality and failure analysis</h2>
            <p class="muted">My primary domain is SSD and NVM reliability. Each area below is written from an engineering point of view: the physics, the test, the data and the decision.</p>
          </div>
          <a class="btn btn-ghost" href="expertise.html">Overview</a>
        </div>
        <div class="grid grid-3">{exp_cards}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="section-kicker">Research Explained</p>
            <h2>Paper reviews</h2>
            <p class="muted">Critical reviews of reliability and quality research. Primary theme: {esc(RESEARCH_THEME)}.</p>
          </div>
          <a class="btn btn-ghost" href="research.html">All reviews</a>
        </div>
        <div class="grid grid-2">{"".join(research_card(r) for r in RESEARCH)}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="section-kicker">Engineering Labs</p>
            <h2>Interactive reliability tools</h2>
            <p class="muted">Independent tools that run in your browser on synthetic data. No company data is used anywhere.</p>
          </div>
          <a class="btn btn-ghost" href="reliability-labs.html">Open the labs</a>
        </div>
        <div class="lab-cards">{lab_cards}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="section-kicker">02 · Learning Hub</p>
            <h2>Free courses and study tools</h2>
            <p class="muted">The learning side of NishantVerse: courses on VLSI, computer architecture, AI/ML, SSDs, programming and interview preparation. Your progress is saved only in your own browser.</p>
          </div>
          <a class="btn btn-ghost" href="learn.html">Learning Hub</a>
        </div>
        <div class="grid grid-3">{hub_cards}</div>
        <h3 class="sub-h">Latest tech news</h3>
        <div class="grid grid-3">{latest_news_cards(3)}</div>
      </div>
    </section>
    <section class="section-tight" id="latest-updates">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="section-kicker">What's new</p>
            <h2>Latest updates</h2>
          </div>
          <a class="btn btn-ghost" href="whats-new.html">All updates</a>
        </div>
        <ol class="update-strip">{updates_strip}</ol>
      </div>
    </section>
    <section class="section">
      <div class="wrap grid grid-2">
        <div class="prose">
          <p class="section-kicker">About</p>
          <h2>About this site</h2>
          <p>{esc(POSITIONING)}</p>
          <div class="actions">
            <a class="btn btn-primary" href="about.html">About me</a>
            <a class="btn btn-ghost" href="contact.html">Contact</a>
          </div>
        </div>
        <div class="placeholder">
          <span class="badge badge-live">Boundaries</span>
          <h3>Knowledge, not company artifacts</h3>
          <p>Everything here is public knowledge, my own analysis or synthetic data. I don't publish internal project names, real device results, proprietary limits, firmware identifiers or screenshots. Opinions are my own.</p>
          <p class="small muted">{esc(DISCLAIMER)}</p>
        </div>
      </div>
    </section>
    """
    page("index.html", SITE_NAME, "Home", body,
         "Nishant Dwivedi's semiconductor reliability and quality engineering portfolio: SSD and NVM reliability, qualification, failure analysis, paper reviews and interactive labs.")


def build_expertise():
    areas = expertise_areas()
    tracks = "".join(f'<div class="card track-card"><p class="meta">{esc(k)}</p><h3>{esc(n)}</h3><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for k, n, items in RESEARCH_TRACKS)
    rel = [c for c in COURSES if c["slug"] == "reliability"][0]
    art_lessons = ["reliability/python-reliability", "reliability/doe-statistics", "reliability/spc-control-charts", "reliability/confidence-intervals", "reliability/smart-health", "reliability/ssd-qualification"]
    arts = "".join(f'<li>{lesson_link(l)} <span class="muted small">· reliability knowledge base</span></li>' for l in art_lessons)
    arts += "".join(f'<li><a href="{h}">{esc(t)}</a> <span class="muted small">· {esc(c)} overview</span></li>' for t, h, c, _ in ARTICLES if c in ("SSD & Storage", "Programming"))
    log = "".join(f"<tr><td>{d}</td><td>{x}</td></tr>" for d, x in UPDATE_LOG)
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">01 · Engineering Expertise</p>
        <h1>Engineering expertise</h1>
        <p class="lede">This is the professional side of NishantVerse. My primary domain is semiconductor and SSD/NVM reliability and quality. Data analysis and AI are the tools I use to investigate reliability problems.</p>
        <p>The {len(rel["lessons"])} lessons of the <a href="reliability.html">reliability knowledge base</a>, the <a href="research.html">paper reviews</a> and the <a href="reliability-labs.html">engineering labs</a> are the core of this section.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="grid grid-2 area-grid">{"".join(area_card(a) for a in areas)}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><p class="section-kicker">How each page is built</p><h2>Understand, apply, conclude</h2>
          <p class="muted">Every technical page tries to make three things clear.</p></div></div>
        <div class="grid grid-3">
          <div class="card"><h3>What I understand</h3><p>Theory, concepts, equations and engineering principles, with units and assumptions stated.</p></div>
          <div class="card"><h3>What I applied</h3><p>Python analysis, simulations, public datasets and independent experiments on synthetic data.</p></div>
          <div class="card"><h3>What I concluded</h3><p>Results, limitations, engineering interpretation and next steps.</p></div>
        </div>
      </div>
    </section>
    <section class="section" id="themes">
      <div class="wrap">
        <div class="section-head"><div><p class="section-kicker">Research theme</p><h2>{esc(RESEARCH_THEME)}</h2>
          <p class="muted">I understand semiconductor reliability from an engineering perspective, and I use data analysis and AI to investigate reliability problems. Track A is primary; Track C is the supporting specialisation.</p></div></div>
        <div class="grid grid-3">{tracks}</div>
      </div>
    </section>
    <section class="section" id="articles">
      <div class="wrap grid grid-2">
        <div class="prose">
          <p class="section-kicker">Technical articles</p>
          <h2>Articles that support the reliability work</h2>
          <ul>{arts}</ul>
        </div>
        <div class="prose">
          <p class="section-kicker">Boundaries</p>
          <h2>What I publish and what I don't</h2>
          <p><strong>I publish:</strong> engineering knowledge from public standards, textbooks and papers; my own analysis; and independent recreations of methods on synthetic or public data.</p>
          <p><strong>I don't publish:</strong> internal project names, actual device results, proprietary limits, confidential firmware identifiers or screenshots from any employer.</p>
          <p class="small muted">{esc(DISCLAIMER)} Opinions are my own.</p>
        </div>
      </div>
    </section>
    <section class="section" id="standards">
      <div class="wrap grid grid-2">
        <div class="prose">
          <h2>Content standards</h2>
          <ul>
            <li>Every article lists its source references; every paper review gives the DOI.</li>
            <li>Equations state their units and assumptions.</li>
            <li>A paper's results are kept separate from my own results and opinions.</li>
            <li>Synthetic data is always labelled as synthetic.</li>
            <li>Each page shows its level, prerequisites, type and last updated date.</li>
            <li>Corrections are recorded in the update log below.</li>
          </ul>
        </div>
        <div>
          <h2>Update log</h2>
          <div class="table-wrap"><table class="log-table"><thead><tr><th>Date</th><th>Change</th></tr></thead><tbody>{log}</tbody></table></div>
        </div>
      </div>
    </section>
    """
    page("expertise.html", "Engineering Expertise", "Expertise", body,
         "Semiconductor reliability, NVM and SSD quality, qualification testing, failure analysis, paper reviews and engineering labs by Nishant Dwivedi.")
    return {"t": "Engineering Expertise", "u": "expertise.html", "c": "Engineering Expertise",
            "h": [a[1] for a in areas] + ["Research theme", "What I publish and what I don't", "Content standards", "Update log"],
            "x": "Semiconductor reliability, NVM SSD quality engineering, reliability testing qualification, failure analysis RCA, research paper reviews, engineering labs, technical articles. " + RESEARCH_THEME}


UPDATE_LOG = [
    ("6 Dec 2026", "Repositioned the site as a reliability and quality engineering portfolio. Added the reliability knowledge base, six engineering labs, this page and the Learning Hub. Paper reviews moved to the full review template."),
    ("5 Dec 2026", "Added Research Explained with two paper reviews, the learning simulators and timed mock tests."),
]


def build_learn():
    hub = [
        ("explore.html", "book", "All courses", f"{len(COURSES)} courses, chapters and short lessons with quizzes."),
        ("glossary.html", "book", "Glossary", f"{len(GLOSSARY_ALL)} terms explained simply."),
        ("roadmaps.html", "map", "Learning roadmaps", "Pick a goal and follow the lessons in order."),
        ("mock-tests.html", "interview", "Mock tests", "Timed practice tests with explanations."),
        ("labs.html", "lab", "Learning simulators", "Logic gates, caches, pipelines, branch predictors and CMOS curves."),
        ("news.html", "news", "Tech news", "Dated, sourced notes on chips, memory, AI and quantum."),
        ("articles.html", "book", "Short articles", "Quick overviews on RAG, SSDs, FinFETs, agents and more."),
        ("search.html", "search", "Search", "Find any lesson, term or review."),
    ]
    cards = "".join(card(h, i, t, esc(d)) for h, i, t, d in hub)
    courses = "".join(course_card(c) for c in COURSES if c["slug"] != "reliability")
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">02 · Learning Hub</p>
        <h1>Learning Hub</h1>
        <p class="lede">The learning side of NishantVerse. Free courses on VLSI, computer architecture, AI/ML, SSDs, programming and interview preparation, plus a glossary, roadmaps, mock tests and tech news. Everything is free and needs no login.</p>
        <p>Looking for reliability engineering? That lives in the <a href="reliability.html">reliability knowledge base</a>, part of my <a href="expertise.html">engineering expertise</a> section.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><p class="section-kicker">Courses</p><h2>Learn step by step</h2></div><a class="btn btn-ghost" href="explore.html">All courses</a></div>
        <div class="grid grid-3">{courses}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><p class="section-kicker">Study tools</p><h2>Practice and reference</h2></div></div>
        <div class="grid grid-3">{cards}</div>
      </div>
    </section>
    """
    page("learn.html", "Learning Hub", "Learning Hub", body,
         "Free NishantVerse courses, glossary, roadmaps, mock tests, learning simulators and tech news.")
    return {"t": "Learning Hub", "u": "learn.html", "c": "Learning Hub", "h": [t for _, _, t, _ in hub],
            "x": "Courses, glossary, learning roadmaps, mock tests, programming and AI/ML, general technology news."}


def build_about():
    interests = ["Semiconductor reliability physics and failure mechanisms", "NAND flash and SSD reliability: endurance, retention, disturb and ECC",
                 "Reliability testing and qualification", "Failure analysis and root cause analysis", "Statistical reliability modelling (Weibull, confidence limits, acceleration)",
                 "Data analysis and AI for quality and reliability"]
    skills = [
        ("Reliability engineering", "Reliability testing and qualification concepts, stress-test evaluation, acceleration models, Weibull and life-data analysis, FIT and confidence limits."),
        ("Storage quality", "SSD qualification concepts, SMART / NVMe health parameters, NAND reliability behaviour (endurance, retention, disturb, RBER)."),
        ("Investigation", "Failure analysis workflow, engineering data correlation, 8D and root cause analysis, FMEA."),
        ("Data and tools", "Python for engineering data analysis, statistics, SPC, and the browser tools on this site."),
    ]
    body = f"""
    <section class="page-hero">
      <div class="wrap about-layout">
        {portrait_html()}
        <div class="prose">
          <p class="section-kicker">Semiconductor Reliability &amp; Quality Engineering</p>
          <h1>About {esc(FULL_NAME)}</h1>
          <p class="profile-meta"><span>{esc(LOCATION)}</span><a href="{LINKEDIN}" rel="noopener noreferrer">LinkedIn</a><a href="{GITHUB}" rel="noopener noreferrer">GitHub</a></p>
          <p class="lede">I am a semiconductor engineering professional interested in understanding how electronic devices and storage systems behave under stress, how reliability is evaluated, and how engineering data can be used to improve product quality.</p>
          <p>My professional experience has exposed me to quality and reliability activities in the semiconductor industry, particularly in the context of non-volatile memory and storage products.</p>
          <p>Through NishantVerse, I document my learning in semiconductor reliability, SSD technology, failure analysis, statistical engineering and data-driven quality. I also review research papers and build independent engineering demonstrations using public or synthetic datasets.</p>
          <p>My goal is to bridge practical engineering knowledge with research, data analysis and modern computational tools.</p>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap grid grid-2">
        <div class="card card-live">
          <h2 class="h3">Areas of interest</h2>
          <ul>{"".join(f"<li>{esc(x)}</li>" for x in interests)}</ul>
        </div>
        <div class="card card-live">
          <h2 class="h3">Professional experience</h2>
          <ul>
            <li>Worked on semiconductor product quality and reliability activities involving qualification data analysis, stress-test evaluation and engineering investigation.</li>
            <li>Developed an understanding of reliability testing, SSD health parameters, engineering data correlation and failure investigation workflows.</li>
          </ul>
          <p class="small muted">I describe my experience in general terms on purpose. Nothing on this site comes from an employer's confidential data.</p>
        </div>
        <div class="card card-live">
          <h2 class="h3">Technical skills</h2>
          <dl class="skill-list">{"".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in skills)}</dl>
        </div>
        <div class="card card-live">
          <h2 class="h3">Selected engineering work</h2>
          <ul>
            <li><a href="reliability-labs.html">Engineering labs</a>: Weibull analysis, FIT and sample size, a NAND reliability model, an SSD SMART analyzer, test data analysis and an FA decision tree, all on synthetic data.</li>
            <li><a href="research.html">Paper reviews</a>: {", ".join(f'<a href="{r["file"]}">{esc(r["title"])}</a>' for r in RESEARCH)}.</li>
            <li><a href="reliability.html">Reliability knowledge base</a>: fundamentals, mechanisms, qualification, NAND and SSD reliability, FA and quality tools.</li>
            <li>Earlier academic projects are in the <a href="projects.html">projects</a> page.</li>
          </ul>
        </div>
        <div class="card card-live">
          <h2 class="h3">Research interests</h2>
          <p>Primary theme: <strong>{esc(RESEARCH_THEME)}</strong>.</p>
          <ul><li>SSD and NAND reliability (primary)</li><li>Semiconductor reliability: TDDB, electromigration, thermal stress, statistical modelling</li><li>AI for quality and reliability (supporting)</li></ul>
          <p><a href="research.html#themes">See the research tracks</a></p>
        </div>
        <div class="card card-live">
          <h2 class="h3">Certifications</h2>
          <p>As listed on my public LinkedIn profile, including expiry dates:</p>
          <ul class="cert-list">
            <li><strong>Data Science With Python</strong>, Madrid Software Training Solutions, New Delhi. Issued May 2019, expired July 2019.</li>
            <li><strong>Advance Embedded System (Using ARM)</strong>, CETPA Infotech Pvt. Ltd., Noida. Issued May 2018, expired July 2018.</li>
          </ul>
        </div>
        <div class="card card-live">
          <h2 class="h3">Links and contact</h2>
          <ul class="link-list">
            <li><strong>LinkedIn:</strong> <a href="{LINKEDIN}" rel="noopener noreferrer">{esc(LINKEDIN.replace("https://www.", ""))}</a></li>
            <li><strong>GitHub:</strong> <a href="{GITHUB}" rel="noopener noreferrer">{esc(GITHUB.replace("https://", ""))}</a></li>
            <li><strong>Contact:</strong> <a href="contact.html">contact page</a></li>
          </ul>
        </div>
        <div class="card">
          <h2 class="h3">Disclaimer</h2>
          <p>{esc(DISCLAIMER)}</p>
          <p class="small muted">Opinions are my own. I don't share confidential data.</p>
        </div>
      </div>
    </section>
    """
    page("about.html", "About", "About", body,
         f"About {FULL_NAME}: semiconductor reliability and quality engineering, SSD and NVM reliability, failure analysis and data-driven quality.")


def build_projects():
    public_projects = [
        ("Machine Learning Based Interference Mitigation for 6G Communication",
         "Work on Distributed Dynamic Spectrum Access using deep reinforcement learning. Applied Q-learning so DSA users could carry out spectrum management individually and intelligently."),
        ("Performance of DF based Dual-Hop Mixed RF/UWOC System",
         "Listed on the public LinkedIn profile. No further description was visible there."),
        ("Smart Attendance System using ARM-7, GSM, RFID",
         "A classroom attendance model using an LPC2148 (ARM) microcontroller at the door, matching RFID, with alerts for parents and school administration."),
    ]
    public_cards = "".join(f'<article class="card card-live"><div class="meta">Academic project</div><h3>{t}</h3><p>{d}</p></article>' for t, d in public_projects)
    eng = "".join(f'<a class="lab-card" href="reliability-labs.html#{lid}"><strong>{esc(t)}</strong><span>{esc(d)}</span></a>' for lid, t, d in REL_LABS)
    planned = [
        ("End-to-end reliability data project", "A complete analysis on a public or synthetic dataset, from raw data to a written conclusion, with code on GitHub."),
        ("Reproduce or extend a paper", "Rebuild one published method from Track A or C on public data and compare with the paper's numbers, keeping the two clearly separate."),
        ("AI learning assistant for this site", "A RAG chatbot that answers only from the public pages of NishantVerse."),
    ]
    plan_cards = "".join(f'<div class="placeholder"><span class="badge badge-soon">Planned</span><h3>{t}</h3><p>{d}</p></div>' for t, d in planned)
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">01 · Engineering Expertise</p>
        <h1>Engineering projects and labs</h1>
        <p class="lede">Independent engineering work built on public knowledge and synthetic data, plus my earlier academic projects. Company work is not shown here.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><p class="section-kicker">Selected engineering work</p><h2>Reliability labs</h2></div><a class="btn btn-ghost" href="reliability-labs.html">Open the labs</a></div>
        <div class="lab-cards">{eng}</div>
        <p class="muted small">Paper reviews: {", ".join(f'<a href="{r["file"]}">{esc(r["title"])}</a>' for r in RESEARCH)}.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><p class="section-kicker">Academic</p><h2>Earlier projects</h2><p class="muted">Taken from my public LinkedIn profile.</p></div></div>
        <div class="grid grid-3">{public_cards}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head"><div><p class="section-kicker">Next</p><h2>Planned work</h2></div></div>
        <div class="grid grid-3">{plan_cards}</div>
      </div>
    </section>
    """
    page("projects.html", "Projects", "Projects", body,
         "Engineering projects and labs by Nishant Dwivedi: reliability tools on synthetic data, paper reviews and earlier academic projects.")


def rel_lab(lid, title, intro, controls, outputs, understand, applied, concluded, lessons):
    links = " · ".join(lesson_link(l) for l in lessons)
    return f'''
    <section class="lab" id="{lid}" aria-labelledby="{lid}-h">
      <h2 id="{lid}-h">{title}</h2>
      <p>{intro}</p>
      <div class="lab-box"><p class="synthetic-tag">Synthetic data · educational model</p>{controls}{outputs}</div>
      <div class="uac">
        <div><h3>What I understand</h3><p>{understand}</p></div>
        <div><h3>What I applied</h3><p>{applied}</p></div>
        <div><h3>What I concluded</h3><p>{concluded}</p></div>
      </div>
      <p class="muted small">Theory: {links}</p>
    </section>'''


def build_rel_labs():
    num = lambda label, attr, val, mn, mx, step="any": f'<label>{label} <input type="number" data-{attr} value="{val}" min="{mn}" max="{mx}" step="{step}" inputmode="decimal"></label>'
    sel = lambda label, attr, opts: f'<label>{label} <select data-{attr}>' + "".join(f'<option value="{v}"{" selected" if s else ""}>{t}</option>' for v, t, s in opts) + "</select></label>"
    cards = "".join(f'<a class="lab-card" href="#{lid}"><strong>{esc(t)}</strong><span>{esc(d)}</span></a>' for lid, t, d in REL_LABS)
    sections = [
        rel_lab("lab-weibull", "Weibull reliability analysis lab",
            "I generate failure times from a Weibull distribution, optionally stop the test early (time-censored), and fit the data the way I would fit a real life test: median ranks, Johnson's adjustment for suspended units, and least-squares on the Weibull plot.",
            '<div class="lab-form">' + num("True β (shape)", "w-beta", 2, 0.3, 8) + num("True η (scale, h)", "w-eta", 1000, 10, 1000000) + num("Units on test", "w-n", 30, 5, 300, 1)
            + num("Test end (h, 0 = run to failure)", "w-end", 0, 0, 10000000) + num("Random seed", "w-seed", 7, 1, 99999, 1) + '</div>'
            + '<div class="lab-form"><label class="check"><input type="checkbox" data-w-cmp> Compare a second population</label>' + num("β of B", "w-beta2", 0.7, 0.3, 8) + num("η of B (h)", "w-eta2", 3000, 10, 1000000) + '</div>',
            '<div data-w-out aria-live="polite"></div><div data-w-plots></div>',
            "β tells me the failure mode: below 1 is infant mortality, near 1 is random, above 1 is wear-out. η is the time by which 63.2% have failed. A small sample gives a wide confidence band.",
            "Median-rank regression with Johnson's adjusted ranks for suspensions, and a 300-sample bootstrap for 90% intervals on β, η and R(t). The maths is in a separate, tested file.",
            "With 10 failures the β interval is wide enough to change the conclusion, so the sample size and test time matter as much as the fit. Rank regression is simple and visual; maximum likelihood is the better choice when there are many suspensions.",
            ["reliability/weibull-analysis", "reliability/bathtub-fit-mttf"]),
        rel_lab("lab-fit", "FIT, acceleration and sample size",
            "A life test runs hot so it finishes in weeks. This calculator turns stress hours into use hours with the Arrhenius model and gives the FIT upper bound with the chi-square method, the way life test results are usually reported.",
            '<div class="lab-form">' + num("Units", "f-units", 231, 1, 10000000, 1) + num("Hours per unit", "f-hours", 1000, 1, 1000000) + num("Failures", "f-fails", 0, 0, 50, 1)
            + num("Ea (eV)", "f-ea", 0.7, 0.05, 2) + num("Use temp (°C)", "f-tuse", 55, -40, 200) + num("Stress temp (°C)", "f-tstress", 125, -40, 300) + num("Extra AF (voltage etc.)", "f-extra", 1, 1, 1000000) + '</div>',
            '<div data-f-out aria-live="polite"></div><h3 class="h4">Zero-failure sample size</h3><div class="lab-form">' + num("Reliability to show", "f-r", 0.99, 0.5, 0.99999) + num("Confidence", "f-c", 0.9, 0.5, 0.999) + '</div><div class="lab-stats" data-f-sr aria-live="polite"></div>',
            "FIT is failures per billion device-hours. With zero failures I can still state an upper bound, and it depends strongly on the confidence level and on the activation energy I assume.",
            "Arrhenius AF = exp[(Ea/k)(1/Tuse − 1/Tstress)], FIT upper bound = χ²(CL, 2r+2) / (2 × device-hours × AF) × 10⁹, and the success-run formula n = ln(1 − C) / ln(R).",
            "The default case (231 units, 1000 h at 125 °C, 0.7 eV, use at 55 °C) gives AF ≈ 78 and about 51 FIT at 60% confidence. Changing Ea from 0.7 to 0.5 eV cuts the AF from about 78 to about 22 and raises the FIT bound about 3.5 times, so the Ea assumption must be justified for each mechanism.",
            ["reliability/confidence-intervals", "reliability/accelerated-life-testing", "reliability/test-planning"]),
        rel_lab("lab-nand", "NAND reliability simulator",
            "A deliberately simple, educational model of how raw bit error rate grows with program/erase wear, retention time, storage temperature and read disturb, for SLC, MLC, TLC and QLC. The numbers are illustrative, not data from any real product.",
            '<div class="lab-form">' + sel("Cell type", "n-type", [("SLC", "SLC", False), ("MLC", "MLC", False), ("TLC", "TLC", True), ("QLC", "QLC", False)])
            + '<label>Wear <input type="range" data-n-pe min="0" max="2" step="0.02" value="0.5"><span class="small muted" data-n-pelabel></span></label></div><div class="lab-form">'
            + num("Retention (days)", "n-days", 365, 0, 3650) + num("Storage temp (°C)", "n-temp", 40, 0, 125) + num("Reads since write", "n-reads", 0, 0, 10000000) + '</div>',
            '<div data-n-out aria-live="polite"></div><div data-n-plot></div>',
            "RBER rises with wear because the tunnel oxide traps charge, and worn cells also lose charge faster in retention. Heat speeds up retention loss (Arrhenius, about 1.1 eV in JESD218). Reads add disturb. More bits per cell means smaller margins.",
            "Model: RBER = base × (1 + 4w²) × (1 + retention term + read term), where w is P/E cycles divided by the model's rated cycles. The retention term grows with the square root of (days × Arrhenius factor) and faster in worn cells; the read term grows linearly with reads. The ECC limit is 25 × the fresh RBER. All constants are my own illustrative choices.",
            "In this model a fresh TLC block has 25× margin, but at its rated cycles and after a year at 70 °C it crosses the ECC limit. That is why endurance and retention are tested together, and why SSD firmware uses refresh, read-retry and wear levelling.",
            ["reliability/endurance-retention", "reliability/ecc-rber-uber"]),
        rel_lab("lab-smart", "SSD SMART health analyzer",
            "A synthetic 120-day NVMe health log (the fields of the SMART / Health Information log page) for one drive. I compute the derived numbers a quality engineer looks at, flag anomalies, check one correlation, and write a short interpretation.",
            '<div class="lab-form">' + sel("Scenario", "s-scenario", [("healthy", "Healthy drive", True), ("wearout", "Heavy writes (wear-out)", False), ("thermal", "Thermal problem", False), ("media", "Growing media errors", False)])
            + num("Capacity (TB)", "s-cap", 1, 0.25, 32) + num("Random seed", "s-seed", 11, 1, 99999, 1) + '</div>',
            '<div data-s-out aria-live="polite"></div><div data-s-plots></div>',
            "One SMART value alone says little. Trends and combinations tell the story: spare dropping with media errors rising, temperature spikes with errors, or writes far above the drive's rated DWPD.",
            "Data Units Written converted to TB (1 unit = 512,000 bytes), DWPD, spare loss per month, a rolling z-score anomaly detector (14-day window, |z| > 3) and a Pearson correlation between temperature and daily media errors.",
            "In the thermal scenario the anomaly detector catches the hot days and the correlation with media errors stands out. A correlation is a lead for FA, not proof of cause. Real decisions need fleet data, firmware context and the drive's own thresholds.",
            ["reliability/smart-health", "reliability/ssd-qualification"]),
        rel_lab("lab-qualdata", "Reliability test data analysis",
            "A synthetic stress test: units from three lots, leakage measured before and after stress. I look at the distribution by lot, find outliers, test whether the shift is real, and give the failure rate with a confidence interval.",
            '<div class="lab-form">' + num("Units", "q-n", 150, 30, 600, 1) + num("Extra drift in lot L3 (nA)", "q-drift", 1.5, 0, 4) + num("Failure limit (nA)", "q-limit", 13, 10.5, 30) + num("Random seed", "q-seed", 5, 1, 99999, 1) + '</div>',
            '<div data-q-out aria-live="polite"></div><div data-q-plot></div><details class="lab-try"><summary>First 12 rows of the data</summary><div class="table-wrap"><table class="lab-table" data-q-table></table></div></details>',
            "Pre/post data is paired, so the right test is on the differences. Lot-to-lot differences can hide inside an overall pass. Outliers are leads for FA, not points to delete.",
            "Paired t-test on post − pre, Welch's t-test for the worst lot against the rest, robust z-scores (median and MAD) for outliers, and an exact Clopper–Pearson 90% interval for the failure fraction.",
            "With 1.5 nA extra drift in L3 the Welch test flags that lot clearly even though most units still pass. In a real review that would trigger a look at the lot history before the qualification decision. One honest catch: picking the worst of three lots and then testing it inflates significance, so even with zero extra drift p can fall below 0.05. A proper analysis would use ANOVA or a multiple-comparison correction.",
            ["reliability/test-planning", "reliability/doe-statistics"]),
        rel_lab("lab-fa", "Failure analysis decision tree",
            "A hypothetical failure comes in. These are the questions I ask, in order, before anyone cuts the part open. Each answer leads to the next diagnostic step.",
            '<ol class="fa-trail small" data-fa-trail></ol><div class="fa-box" data-fa-box aria-live="polite"></div>',
            "",
            "FA starts with verification and non-destructive steps; destructive steps come last because they can't be undone. Population questions (one unit or many?) decide whether this is a defect or a design or process issue.",
            "A simple yes/no tree that covers repeatability, stress correlation, parametric drift, device versus population, and the next experiment. It is generic engineering reasoning, not any company's procedure.",
            "Most of the value is in the early questions. Many 'failures' end at no-trouble-found or at a test setup issue, and a drift seen across a whole population points to process or design, not to one bad part.",
            ["reliability/fa-workflow", "reliability/rca-8d"]),
    ]
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">01 · Engineering Expertise · Labs</p>
        <h1>Engineering labs</h1>
        <p class="lede">Interactive reliability tools that run in your browser. Each one shows what I understand, what I applied and what I concluded. Every dataset is synthetic and every model is educational, so nothing here comes from a real product or an employer.</p>
        <div class="lab-cards">{cards}</div>
        <p class="small muted">Looking for the logic gate, cache and pipeline simulators? They are in the Learning Hub as <a href="labs.html">learning simulators</a>.</p>
      </div>
    </section>
    <div class="wrap labs">{"".join(sections)}</div>
    """
    page("reliability-labs.html", "Engineering labs", "Labs", body,
         "Interactive reliability engineering labs on synthetic data: Weibull analysis, FIT and sample size, NAND RBER model, SSD SMART analyzer, test data analysis and FA tree.",
         scripts=("rel-core.js", "rel-labs.js"))
    return {"t": "Engineering labs", "u": "reliability-labs.html", "c": "Engineering labs", "h": [t for _, t, _ in REL_LABS],
            "x": "Weibull analysis lab, FIT chi-square Arrhenius acceleration factor, success run sample size, NAND RBER simulator, SSD SMART analyzer anomaly detection, reliability test data paired t-test, failure analysis decision tree. Synthetic data."}


def build_search():
    entries = list(SEARCH) + RESEARCH_SEARCH
    for t, e, m, lid in GLOSSARY_ALL:
        entries.append({"t": f"{t} — {e}", "u": "glossary.html", "c": "Glossary", "h": [], "x": m})
    for n in NEWS["items"]:
        entries.append({"t": n["title"], "u": "news.html", "c": f"News · {fmt_date(n['date'])}", "h": [n["topic"]], "x": n["summary"]})
    for r in ROADMAPS:
        entries.append({"t": r["title"] + " roadmap", "u": r["file"], "c": "Roadmaps", "h": [x for x, _ in r["steps"]], "x": r["blurb"]})
    for title, href, cat, desc in ARTICLES:
        entries.append({"t": title, "u": href, "c": "Articles", "h": [cat], "x": desc})
    for lid, title, desc in LABS:
        entries.append({"t": title, "u": f"labs.html#{lid}", "c": "Labs", "h": ["simulator", "interactive"], "x": desc})
    entries.append({"t": "Mock tests", "u": "mock-tests.html", "c": "Practice", "h": ["Aptitude", "Logical Reasoning", "Digital Logic and VLSI", "Computer Architecture", "AI and ML"],
                    "x": "Timed mock tests with random questions, answers and explanations, and your best score saved in the browser."})
    entries.append({"t": "What's new", "u": "whats-new.html", "c": "What's new",
                    "h": [e["title"] for e in CHANGELOG],
                    "x": " ".join(e["title"] + " " + e["body"] for e in CHANGELOG)})
    (ROOT / "search-index.json").write_text(json.dumps(entries, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    body = """
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Search</p>
        <h1>Search NishantVerse</h1>
        <p class="lede">Search every lesson, glossary term, news item and roadmap.</p>
        <form class="search-form" role="search" data-site-search-form action="search.html" method="get">
          <label class="visually-hidden" for="site-search">Search the site</label>
          <input class="search" id="site-search" type="search" name="q" placeholder="Try: FinFET, UVM, HBM, attention, garbage collection" autocomplete="off" data-site-search>
        </form>
        <p class="muted" data-search-status aria-live="polite">Type at least 2 letters.</p>
        <ol class="search-results" data-search-results></ol>
        <noscript><p class="muted">Search needs JavaScript. You can browse all <a href="explore.html">courses</a> instead.</p></noscript>
      </div>
    </section>
    """
    page("search.html", "Search", "Search", body, "Search all NishantVerse lessons, glossary terms, news and roadmaps.")


def build_robots():
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.txt\n",
        encoding="utf-8",
    )
    paths = sorted(p.name for p in ROOT.glob("*.html"))
    paths.remove("index.html")
    paths = ["index.html"] + paths
    (ROOT / "sitemap.txt").write_text(
        "\n".join(f"{BASE}/{p if p != 'index.html' else ''}" for p in paths) + "\n",
        encoding="utf-8",
    )


def main():
    global COURSES, RESOLVE, SEARCH, STATS
    for old in ROOT.glob("*.html"):
        old.unlink()  # all pages are generated; start clean so removed pages disappear
    COURSES, index = course_engine.load_all()
    for lid, le in index.items():
        LESSON_TITLES[lid] = le["title"]
    for c in COURSES:
        for le in c["lessons"]:
            LESSON_COURSE[le["id"]] = c["title"]
    COURSES, index, RESOLVE, SEARCH, STATS = course_engine.build_courses(sys.modules[__name__], DIAGRAMS)
    RESEARCH.extend(load_research())
    build_tracks()
    build_home()
    build_explore()
    build_about()
    build_projects()
    build_contact()
    build_roadmaps()
    build_news()
    RESEARCH_SEARCH.append(build_whats_new())
    build_articles_index()
    RESEARCH_SEARCH.extend(build_research_pages())
    RESEARCH_SEARCH.extend([build_expertise(), build_learn(), build_rel_labs()])
    build_glossary()
    build_article_pages()
    build_labs()
    build_mock_tests()
    build_search()
    build_robots()
    html_files = sorted(ROOT.glob("*.html"))
    lessons = sum(len(c["lessons"]) for c in COURSES)
    print(f"Wrote {len(html_files)} HTML pages in {ROOT}")
    print(f"Courses: {len(COURSES)}, lessons: {lessons}, images used: {len(STATS['images'])}, glossary terms: {len(GLOSSARY_ALL)}, news items: {len(NEWS['items'])}")


if __name__ == "__main__":
    main()
