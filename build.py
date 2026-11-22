#!/usr/bin/env python3
"""Build the NishantVerse static site from the planning-guide structure."""
from pathlib import Path

ROOT = Path(__file__).parent
SITE_NAME = "NishantVerse"
WORDMARK = "NISHANT.DEV"
BASE = "https://nishantdwivedi1998.github.io/nishantverse"
TAGLINE = "Explore. Learn. Build. Share."
ALT_TAGLINE = "Making complex technology simple for everyone."
POSITIONING = (
    "NishantVerse is a personal technology and learning platform dedicated to making "
    "complex engineering topics easier to understand. It brings together AI/ML, VLSI, "
    "semiconductor technology, SSD storage, programming, interview preparation and "
    "future innovations — through practical tutorials, roadmaps, projects and research insights."
)
INTRO = (
    "A technology enthusiast exploring AI, Machine Learning, VLSI, "
    "Semiconductor Engineering and emerging technologies."
)
FULL_NAME = "Nishant Dwivedi"
LINKEDIN = "https://www.linkedin.com/in/nishant-dwivedi-4a2036184"
LOCATION = "Hyderabad, Telangana, India"
PHOTO_PORTRAIT = "assets/nishant-portrait.jpg"
PHOTO_LANDSCAPE = "assets/nishant.jpg"
PHOTO_ALT = "Nishant Dwivedi sitting at a table, looking at a smartphone"

NAV = [
    ("Home", "index.html"),
    ("Explore", "explore.html"),
    ("About", "about.html"),
    ("Projects", "projects.html"),
    ("Contact", "contact.html"),
]

ICON = {
    "ai": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="2"/><circle cx="5" cy="7" r="1.4"/><circle cx="19" cy="7" r="1.4"/><circle cx="6" cy="18" r="1.4"/><circle cx="18" cy="18" r="1.4"/><path d="M10.3 11 6.2 7.9M13.7 11l4.1-3.1M10.5 13.2 6.8 17M13.5 13.2l3.7 3.8"/></svg>',
    "vlsi": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="6" y="6" width="12" height="12" rx="1.5"/><path d="M9 6V3M12 6V3M15 6V3M9 21v-3M12 21v-3M15 21v-3M6 9H3M6 12H3M6 15H3M21 9h-3M21 12h-3M21 15h-3"/></svg>',
    "ssd": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="6" width="18" height="12" rx="2"/><path d="M7 10h4M7 14h2M16 10h.01M16 14h.01"/></svg>',
    "code": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M8 9 4.5 12 8 15M16 9l3.5 3-3.5 3M13 7l-2 10"/></svg>',
    "interview": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M8 10a4 4 0 1 1 4 4H8z"/><path d="M5 19a5 5 0 0 1 5-4h1"/><path d="M15 11h5l-1.5 2.2L20 15.5H15V11z"/></svg>',
    "future": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 3v3M12 18v3M3 12h3M18 12h3"/><circle cx="12" cy="12" r="4"/><path d="M19.5 4.5 17 7M4.5 4.5 7 7M4.5 19.5 7 17M19.5 19.5 17 17"/></svg>',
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


def page(filename, title, active, body, description, extra_head=""):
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
  <link rel="canonical" href="{url}">
  <meta property="og:title" content="{esc(full_title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}/{PHOTO_LANDSCAPE}">
  <meta property="og:image:alt" content="{esc(PHOTO_ALT)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{BASE}/{PHOTO_LANDSCAPE}">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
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
            <p>{esc(TAGLINE)}</p>
            <p>{esc(ALT_TAGLINE)}</p>
          </div>
          <div class="footer-links">
            <a href="explore.html">Knowledge library</a>
            <a href="roadmaps.html">Learning roadmaps</a>
            <a href="glossary.html">Tech glossary</a>
            <a href="articles.html">Sample overviews</a>
          </div>
          <div class="footer-links">
            <a href="about.html">About</a>
            <a href="projects.html">Projects</a>
            <a href="contact.html">Contact</a>
            <a href="news.html">News &amp; insights</a>
            <a href="{LINKEDIN}" rel="noopener noreferrer">LinkedIn</a>
          </div>
        </div>
        <p class="copyright">© 2026 {esc(FULL_NAME)} · {esc(SITE_NAME)}.</p>
      </div>
    </footer>
  </div>
  <script src="js/main.js"></script>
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


def build_home():
    topics = [
        card("ai-ml.html", "ai", "AI &amp; ML", "LLMs, RAG, agents and practical AI tools."),
        card("vlsi.html", "vlsi", "VLSI", "Chips, CMOS, design and device fundamentals."),
        card("programming.html", "code", "Programming", "Python, C/C++, SQL and practical scripts."),
        card("interviews.html", "interview", "Interviews", "Questions, preparation notes and starter practice."),
        card("ssd.html", "ssd", "SSD &amp; Storage", "Architecture, NAND flash and reliability concepts."),
        card("future.html", "future", "Future Tech", "Quantum, AI hardware, robotics and advanced semiconductors."),
    ]
    articles = "\n".join(
        f'''<a class="card article-card" href="{href}">
          <div class="meta"><span class="badge badge-sample">Sample overview</span> · {cat}</div>
          <h3>{title}</h3>
          <p>{desc}</p>
        </a>'''
        for title, href, cat, desc in ARTICLES[:4]
    )
    body = f"""
    <section class="hero">
      <div class="wrap hero-grid">
        <div>
          <p class="kicker">Technology • Engineering • Innovation</p>
          <h1>Hello, I'm {esc(FULL_NAME)}.<span class="accent">Exploring Technology. Sharing Knowledge.</span></h1>
          <p class="lede">{esc(INTRO)}</p>
          <div class="chips">
            <span class="chip">AI / ML</span>
            <span class="chip">VLSI</span>
            <span class="chip">Semiconductors</span>
            <span class="chip">SSD &amp; Storage</span>
          </div>
          <div class="actions">
            <a class="btn btn-primary" href="explore.html">Explore knowledge</a>
            <a class="btn btn-ghost" href="about.html">About me</a>
            <a class="btn btn-ghost" href="{LINKEDIN}" rel="noopener noreferrer">LinkedIn</a>
          </div>
        </div>
        <figure class="portrait">
          <img src="{PHOTO_PORTRAIT}" width="676" height="845" alt="{esc(PHOTO_ALT)}">
        </figure>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="section-kicker">Library</p>
            <h2>Explore knowledge</h2>
            <p class="muted">Start with these core topics. Each section will grow as new notes and tutorials are added.</p>
          </div>
          <a class="btn btn-ghost" href="explore.html">View all sections</a>
        </div>
        <div class="grid grid-6">{''.join(topics)}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="section-kicker">Reading</p>
            <h2>Latest articles</h2>
            <p class="muted">Starter overviews for the first library topics. Fuller original tutorials will replace these over time.</p>
          </div>
          <a class="btn btn-ghost" href="articles.html">All sample overviews</a>
        </div>
        <div class="grid grid-2">{articles}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="section-kicker">Build</p>
            <h2>Featured projects</h2>
          </div>
          <a class="btn btn-ghost" href="projects.html">Project gallery</a>
        </div>
        <div class="grid grid-3">
          <a class="card" href="projects.html">
            <div class="meta">Public project</div>
            <h3>Machine Learning Based Interference Mitigation for 6G Communication</h3>
            <p>Distributed dynamic spectrum access using deep reinforcement learning and Q-learning.</p>
          </a>
          <a class="card" href="projects.html">
            <div class="meta">Public project</div>
            <h3>Smart Attendance System using ARM-7, GSM, RFID</h3>
            <p>An RFID attendance model on an LPC2148 microcontroller, with alerts for parents and school administration.</p>
          </a>
          <a class="card" href="projects.html">
            <div class="meta">Public project</div>
            <h3>Performance of DF based Dual-Hop Mixed RF/UWOC System</h3>
            <p>Listed on the public LinkedIn profile. See the gallery for the current short note.</p>
          </a>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="section-kicker">Learn</p>
            <h2>Learning roadmaps</h2>
            <p class="muted">Two starter maps are ready. The others will be written as the library expands.</p>
          </div>
          <a class="btn btn-ghost" href="roadmaps.html">All roadmaps</a>
        </div>
        <div class="grid grid-2">
          {card("roadmap-aiml.html", "map", "AI/ML engineer roadmap", "A sample path from Python and math toward models, RAG systems and applied projects.", ("Sample", "badge-sample"))}
          {card("article-vlsi-roadmap.html", "vlsi", "VLSI career roadmap", "A beginner-friendly sample path through devices, digital design, verification and physical design.", ("Sample", "badge-sample"))}
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="section-kicker">About</p>
            <h2>A knowledge hub in progress</h2>
          </div>
        </div>
        <div class="grid grid-2">
          <div class="prose">
            <p>{esc(POSITIONING)}</p>
            <div class="actions">
              <a class="btn btn-primary" href="about.html">Read about Nishant</a>
              <a class="btn btn-ghost" href="contact.html">Contact</a>
            </div>
          </div>
          <div class="placeholder">
            <span class="badge badge-soon">Later features</span>
            <h3>Interactive tools</h3>
            <p>An AI learning assistant, interview simulator, roadmap generator, resume builder and newsletter are planned after the core library is in place. This first version already includes a glossary, copyable code examples and starter interview questions.</p>
          </div>
        </div>
      </div>
    </section>
    """
    page("index.html", SITE_NAME, "Home", body,
         "NishantVerse is a personal knowledge hub for AI/ML, VLSI, semiconductors, interview preparation and emerging technology.")


def build_explore():
    sections = [
        ("ai-ml.html", "ai", "AI &amp; Machine Learning", "Generative AI, RAG, agents, prompt engineering and vector databases."),
        ("vlsi.html", "vlsi", "VLSI &amp; Semiconductor", "CMOS, devices, FinFET and GAAFET, RTL, physical design and fabrication."),
        ("ssd.html", "ssd", "SSD &amp; Storage Technology", "SSD architecture, NAND flash, reliability ideas and public endurance metrics."),
        ("programming.html", "code", "Programming &amp; Development", "Python, C/C++, data structures, SQL, Git and automation."),
        ("interviews.html", "interview", "Interview Preparation", "Starter questions, preparation notes and a placeholder for later interview experiences."),
        ("future.html", "future", "Future Technologies", "Quantum computing, neuromorphic and in-memory computing, AI chips and robotics."),
        ("roadmaps.html", "map", "Learning Roadmaps", "Sample career maps and a placeholder list of free learning resources."),
        ("about.html", "user", "My Journey", "About Nishant, with placeholders for education, experience and certifications."),
        ("projects.html", "proj", "Projects &amp; Research", "A gallery ready for apps, automation work, case studies and GitHub demos."),
        ("news.html", "news", "Tech News &amp; Insights", "A home for weekly notes and analysis once original updates are written."),
        ("glossary.html", "book", "Tech Glossary", "Plain-language definitions of terms used across the library."),
        ("articles.html", "book", "Sample overviews", "The first set of generic starter articles for the knowledge library."),
    ]
    cards = "".join(card(h, i, t, d) for h, i, t, d in sections)
    body = f"""
    <section class="page-hero">
      <div class="wrap">
        <p class="section-kicker">Explore</p>
        <h1>Knowledge library</h1>
        <p class="lede">Browse the main sections of {SITE_NAME}. The structure follows the planning guide; the content will deepen as new tutorials, notes and projects are added.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="grid grid-3">{cards}</div>
      </div>
    </section>
    """
    page("explore.html", "Explore", "Explore", body,
         "Explore the NishantVerse knowledge library: AI/ML, VLSI, SSD storage, programming, interviews and future technology.")


def build_about():
    body = f"""
    <section class="page-hero">
      <div class="wrap about-layout">
        <figure class="portrait">
          <img src="{PHOTO_PORTRAIT}" width="676" height="845" alt="{esc(PHOTO_ALT)}">
        </figure>
        <div class="prose">
          <p class="section-kicker">My Journey</p>
          <h1>About {esc(FULL_NAME)}</h1>
          <p class="lede">Hello, I'm {esc(FULL_NAME)}. Exploring Technology. Sharing Knowledge.</p>
          <p class="profile-meta"><span>{esc(LOCATION)}</span><a href="{LINKEDIN}" rel="noopener noreferrer">LinkedIn profile</a></p>
          <p>{esc(INTRO)}</p>
          <p>{esc(POSITIONING)}</p>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap grid grid-2">
        <div class="placeholder">
          <span class="badge badge-placeholder">Placeholder</span>
          <h3>Education</h3>
          <p>School and programme names were not clearly readable on the public LinkedIn page, so they are not listed here. Add your education when you want it published — including any degree details from the planning guide.</p>
        </div>
        <div class="placeholder">
          <span class="badge badge-placeholder">Placeholder</span>
          <h3>Professional experience</h3>
          <p>Role titles and work history were not clearly readable without a LinkedIn sign-in, so they are not listed here. This site will not name an employer or job title until you provide a version you want published.</p>
        </div>
        <div class="card card-live">
          <h3>Projects</h3>
          <p>A few public project entries from LinkedIn are listed in the <a href="projects.html">project gallery</a>. Achievements and additional work can be added later.</p>
        </div>
        <div class="card card-live">
          <h3>Certifications</h3>
          <p>These are listed as they appeared on the public LinkedIn profile, including expiry dates:</p>
          <ul class="cert-list">
            <li><strong>Data Science With Python</strong> — Madrid Software Training Solutions, New Delhi. Issued May 2019, expired July 2019.</li>
            <li><strong>Advance Embedded System (Using ARM)</strong> — CETPA Infotech Pvt. Ltd., Noida. Issued May 2018, expired July 2018.</li>
          </ul>
        </div>
        <div class="placeholder">
          <span class="badge badge-placeholder">Placeholder</span>
          <h3>Career transitions and lessons learned</h3>
          <p>This is a place for a short, first-person story about how your interests have changed and what you would tell your earlier self.</p>
        </div>
        <div class="card card-live">
          <h3>Professional links</h3>
          <ul class="link-list">
            <li><strong>LinkedIn:</strong> <a href="{LINKEDIN}" rel="noopener noreferrer">{esc(LINKEDIN.replace("https://", ""))}</a></li>
            <li><strong>Email:</strong> Add a public email address here.</li>
            <li><strong>GitHub:</strong> Add your GitHub URL here.</li>
          </ul>
        </div>
      </div>
    </section>
    """
    page("about.html", "About", "About", body,
         f"About {FULL_NAME}, the person behind NishantVerse, a personal technology and learning platform.")


def build_projects():
    public_projects = [
        (
            "Machine Learning Based Interference Mitigation for 6G Communication",
            "Work on Distributed Dynamic Spectrum Access using deep reinforcement learning. Applied Q-learning so DSA users could carry out spectrum management individually and intelligently.",
        ),
        (
            "Performance of DF based Dual-Hop Mixed RF/UWOC System",
            "Listed on the public LinkedIn profile. No further description was visible there.",
        ),
        (
            "Smart Attendance System using ARM-7, GSM, RFID",
            "A classroom attendance model using an LPC2148 (ARM) microcontroller at the door, matching RFID, with alerts for parents and school administration.",
        ),
    ]
    public_cards = "".join(
        f'<article class="card card-live"><div class="meta">Public project</div><h3>{t}</h3><p>{d}</p></article>'
        for t, d in public_projects
    )
    items = [
        ("More AI-powered applications", "Describe the problem, the model or APIs you used, and a public demo or repository link."),
        ("Python automation projects", "Share scripts that clean data, generate reports or remove repetitive work."),
        ("Semiconductor data analytics", "Add only public, non-confidential analysis or personal practice projects."),
        ("Research papers explained", "Write a plain-language walkthrough of a public paper you have studied."),
        ("GitHub project demonstrations", "Add a repository URL, a short README-style summary and screenshots or a demo."),
        ("Technical case studies", "Explain a public problem, your approach, the result and what you would do next."),
    ]
    cards = "".join(
        f'<div class="placeholder"><span class="badge badge-placeholder">Placeholder</span><h3>{t}</h3><p>{d}</p></div>'
        for t, d in items
    )
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Projects &amp; Research</p>
        <h1>Project gallery</h1>
        <p class="lede">These first three entries are taken from the public LinkedIn profile, using only the wording that was clearly visible. More project cards remain ready as placeholders.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="grid grid-2">{public_cards}{cards}</div>
        <div class="placeholder" style="margin-top:1rem">
          <span class="badge badge-soon">Planned</span>
          <h3>AI learning assistant for this site</h3>
          <p>A later project can add a chatbot that answers questions using only published public articles, notes and tutorials from NishantVerse, built as a RAG application with an LLM and a vector database.</p>
        </div>
      </div>
    </section>
    """
    page("projects.html", "Projects", "Projects", body,
         "Project gallery for NishantVerse — placeholders for apps, automation, research explainers and GitHub demos.")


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
          <form class="form" data-ask-form>
            <label>Your name<input type="text" name="name" autocomplete="name" disabled></label>
            <label>Your email<input type="email" name="email" autocomplete="email" disabled></label>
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
    return f'<div class="section-head" style="margin-top:2rem"><div><h2>Sample overviews</h2></div></div><div class="grid grid-2">{cards}</div>'


def build_sections():
    section_page(
        "ai-ml.html", "Explore", "Knowledge library", "AI &amp; Machine Learning",
        "Notes and tutorials on modern AI systems, from language models to retrieval and agents.",
        [
            ("Generative AI and LLMs", "How large language models generate text, where they are strong, and where they fail."),
            ("RAG, LangChain and AI Agents", "Connecting models to documents and tools so they can answer with more context."),
            ("Prompt Engineering", "Clear instructions, examples and constraints that make model outputs more reliable."),
            ("OpenAI API and Claude API", "Public API patterns for calling models, not vendor-specific secrets."),
            ("Vector databases such as Qdrant and ChromaDB", "Storing embeddings so related text can be retrieved quickly."),
            ("AI automation projects", "Practical workflows that use models to draft, classify, summarise or route work."),
        ],
        related_articles(["article-rag.html", "article-ai-agents.html", "article-aiml-interview.html"]),
        "AI and machine learning notes on NishantVerse, including LLMs, RAG, agents and prompt engineering.",
    )
    section_page(
        "vlsi.html", "Explore", "Knowledge library", "VLSI &amp; Semiconductor",
        "A public-level library for semiconductor devices, digital design and chip-making ideas.",
        [
            ("CMOS technology", "Complementary MOS circuits and why they became the backbone of digital chips."),
            ("MOSFET and device physics", "How a field-effect transistor switches, and which device parameters matter."),
            ("FinFET and GAAFET", "The move from planar transistors to fin and gate-all-around devices."),
            ("RTL design and verification", "Describing hardware in code and checking that it matches the intended behaviour."),
            ("Physical design and DFT", "Placing and routing a design, and adding test structures so chips can be screened."),
            ("SRAM, DRAM and NAND Flash", "The basic differences between these memory families."),
            ("Fabrication, lithography and etching", "A high-level view of how patterns are printed and transferred onto a wafer."),
        ],
        related_articles(["article-cmos-finfet-gaafet.html", "article-vlsi-roadmap.html"]),
        "VLSI and semiconductor overviews covering CMOS, FinFET, GAAFET, RTL, memory and fabrication.",
    )
    extra_ssd = """
        <p class="note"><strong>Public concepts only.</strong> Reliability testing is discussed at a general, public level.
        This site will not publish confidential company procedures, internal test data, proprietary documents, customer information or unreleased product details.</p>
    """ + related_articles(["article-ssd-architecture.html", "article-nand-reliability.html"])
    section_page(
        "ssd.html", "Explore", "Knowledge library", "SSD &amp; Storage Technology",
        "How solid-state drives are organised, how NAND flash wears, and which public metrics describe reliability.",
        [
            ("SSD architecture and NAND Flash", "Controller, firmware, channels and the flash that actually stores the bits."),
            ("SSD reliability testing", "Public ideas such as endurance, data retention, temperature stress and power-cycle behaviour."),
            ("RDT, PCT, EST and XRDT", "Examples of qualification-test names used in the industry. Exact procedures vary by vendor and will be covered only when a public, non-confidential explanation is ready."),
            ("SMART attributes", "Health and usage signals a drive can report to a host."),
            ("TBW, MTTF, UBER and wear leveling", "Common public metrics and the firmware idea of spreading writes across flash."),
            ("Enterprise SSD versus client SSD", "Different workloads, endurance targets and feature sets."),
        ],
        extra_ssd,
        "SSD and storage overviews covering architecture, NAND flash and public reliability metrics.",
    )
    playground = '''
      <div class="section-head" style="margin-top:2rem"><div><h2>Code playground</h2><p class="muted">Copyable starter examples. A fuller in-browser runner can be added later.</p></div></div>
      <pre><button class="copy-btn" type="button" data-copy="#ex-mean">Copy</button><code id="ex-mean"># Sample snippet: summarise a numeric column in a CSV file.
# This uses generic column names only. It is not based on any private dataset.

import csv
from statistics import mean, median

path = "measurements.csv"  # replace with your own public file
values = []

with open(path, newline="", encoding="utf-8") as handle:
    reader = csv.DictReader(handle)
    for row in reader:
        raw = row.get("value", "").strip()
        if raw:
            values.append(float(raw))

if values:
    print(f"count={len(values)}")
    print(f"mean={mean(values):.3f}")
    print(f"median={median(values):.3f}")
else:
    print("No numeric values found.")
</code></pre>
    ''' + related_articles(["article-python-automation.html"])
    section_page(
        "programming.html", "Explore", "Knowledge library", "Programming &amp; Development",
        "Practical programming notes, with Python as the main starting language and room for C, C++ and SQL.",
        [
            ("Python from beginner to advanced", "Syntax, data structures, packaging, testing and the libraries used in analysis and automation."),
            ("C and C++", "Lower-level languages often used close to hardware, embedded systems and performance-critical code."),
            ("Data structures and algorithms", "The core patterns that show up in interviews and in real engineering work."),
            ("SQL, Pandas and NumPy", "Tables, queries and numerical analysis in Python."),
            ("Git and GitHub", "Version control, clear commits and public repositories."),
            ("Automation scripts and practical projects", "Small programs that read files, clean data and produce a useful report."),
        ],
        playground,
        "Programming notes on Python, C/C++, data structures, SQL and automation, with copyable sample code.",
    )
    questions = """
    <div class="section-head" style="margin-top:2rem"><div><h2>Starter questions</h2><p class="muted">Sample practice only. Answers are short overviews, not model interview scripts.</p></div></div>
    <h3>AI / ML</h3>
    <details class="qa"><summary>What is the difference between training and inference?</summary><div class="qa-body">Training estimates model parameters from data. Inference uses a trained model to produce an output for a new input. In production, most users interact with inference; training is usually slower, more expensive and happens less often.</div></details>
    <details class="qa"><summary>What problem does RAG try to solve?</summary><div class="qa-body">A standalone language model can only use what it learned during training, plus the text in the prompt. Retrieval-augmented generation first fetches relevant documents and then asks the model to answer with that context, which can reduce outdated or unsupported answers.</div></details>
    <h3>VLSI</h3>
    <details class="qa"><summary>Why are CMOS circuits popular in digital logic?</summary><div class="qa-body">CMOS uses complementary n-type and p-type transistors so that, in a steady logic state, there is very little static current. That combination of lower static power and good noise margins helped CMOS become the standard style for most digital chips.</div></details>
    <details class="qa"><summary>What is the difference between SRAM and DRAM?</summary><div class="qa-body">SRAM typically stores a bit in a latch-like cell and can be fast, but it takes more area. DRAM stores a bit as charge on a capacitor, so it can be denser, but it needs periodic refresh and is usually organised differently from SRAM caches.</div></details>
    <h3>Python</h3>
    <details class="qa"><summary>When would you use a dictionary instead of a list?</summary><div class="qa-body">A list is a sequence, useful when order and position matter. A dictionary maps keys to values and is a better fit when you want fast lookup by name, id or another unique key.</div></details>
    <h3>System design</h3>
    <details class="qa"><summary>What should you clarify first in a system-design question?</summary><div class="qa-body">Start with the goal, the users, the scale, and the constraints: roughly how much data, how many requests, how fresh the answers must be, and what can fail. A clear problem definition matters more than jumping to a fashionable tool.</div></details>
    <h3>HR / behavioural</h3>
    <details class="qa"><summary>How can you structure a “tell me about a challenge” answer?</summary><div class="qa-body">A simple pattern is: context, the task, what you did, the result, and what you learned. Keep it truthful, specific and focused on your own actions, without sharing confidential details.</div></details>
    <div class="placeholder" style="margin-top:1.2rem">
      <span class="badge badge-placeholder">Placeholder</span>
      <h3>Company-wise interview experiences</h3>
      <p>First-person interview write-ups can be added here later. None have been published yet.</p>
    </div>
    <div class="placeholder" style="margin-top:1rem">
      <span class="badge badge-placeholder">Placeholder</span>
      <h3>Resume and LinkedIn guidance</h3>
      <p>A later note can cover how to present skills and projects clearly. A resume builder is planned after the core library, not in this first version.</p>
    </div>
    """ + related_articles(["article-aiml-interview.html"])
    section_page(
        "interviews.html", "Explore", "Knowledge library", "Interview Preparation",
        "Starter questions and preparation notes for AI/ML, VLSI, Python, system design and behavioural interviews.",
        [
            ("AI/ML interview questions", "Concepts, trade-offs and how you would explain a project you actually built."),
            ("VLSI interview questions", "Devices, digital design, verification and clearly scoped basics."),
            ("Python coding questions", "Readable code, data structures and testable solutions."),
            ("System design", "Requirements, scale, data flow and failure cases."),
            ("HR interview preparation", "Clear stories about work, teamwork and what you want to learn next."),
            ("Company-wise interview experiences", "To be added as original, non-confidential write-ups."),
            ("Resume and LinkedIn guidance", "To be added once a public guide is written."),
        ],
        questions,
        "Interview preparation on NishantVerse, with starter questions for AI/ML, VLSI, Python and system design.",
    )
    section_page(
        "future.html", "Explore", "Knowledge library", "Future Technologies",
        "Short introductions to emerging areas that sit around computing, chips and intelligent systems.",
        [
            ("Quantum computing", "Computation that uses quantum states, still limited in practice and often problem-specific."),
            ("Neuromorphic computing", "Hardware inspired by biological neural systems, often event-driven and power-efficient in aim."),
            ("In-memory computing", "Reducing data movement by performing some computation closer to, or inside, memory arrays."),
            ("AI hardware and AI chips", "Accelerators designed for matrix-heavy machine-learning workloads."),
            ("Robotics and autonomous systems", "Sensing, planning and control in the physical world."),
            ("Brain-computer interfaces", "Systems that read or stimulate neural signals, with important safety and ethics questions."),
            ("Advanced semiconductor technologies", "New devices, packaging and materials that may extend or complement current scaling."),
        ],
        "",
        "Emerging technology notes on quantum computing, neuromorphic hardware, AI chips, robotics and advanced semiconductors.",
    )


def build_roadmaps():
    extra = """
    <section class="section">
      <div class="wrap">
        <div class="grid grid-2">
          <a class="card" href="roadmap-aiml.html">
            <div class="meta"><span class="badge badge-sample">Sample roadmap</span></div>
            <div class="icon">""" + ICON["map"] + """</div>
            <h3>AI/ML engineer roadmap</h3>
            <p>A starting map from programming and math toward applied machine-learning work.</p>
          </a>
          <a class="card" href="article-vlsi-roadmap.html">
            <div class="meta"><span class="badge badge-sample">Sample roadmap</span></div>
            <div class="icon">""" + ICON["vlsi"] + """</div>
            <h3>VLSI career roadmap for beginners</h3>
            <p>A starting map from electronics foundations toward design, verification or related roles.</p>
          </a>
          <div class="placeholder"><span class="badge badge-soon">Coming later</span><h3>Semiconductor career roadmap</h3><p>A broader path covering process, devices, product engineering and related roles can be added here.</p></div>
          <div class="placeholder"><span class="badge badge-soon">Coming later</span><h3>Python developer roadmap</h3><p>A dedicated software-focused map can sit here, alongside the programming section.</p></div>
          <div class="placeholder"><span class="badge badge-soon">Coming later</span><h3>Research and PhD abroad roadmap</h3><p>This will remain empty until a careful, experience-based guide is written. No application advice is implied yet.</p></div>
          <div class="placeholder"><span class="badge badge-placeholder">Placeholder</span><h3>Free courses, books and learning resources</h3><p>A curated list of public resources can be added once each link has been checked for access and licensing.</p></div>
        </div>
      </div>
    </section>
    """
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Learning roadmaps</p>
        <h1>Choose a starting path</h1>
        <p class="lede">These maps are sample starting points, not the only correct path, and not a promise of a particular job or university outcome.</p>
      </div>
    </section>
    {extra}
    """
    page("roadmaps.html", "Learning Roadmaps", "Explore", body,
         "Sample learning roadmaps on NishantVerse for AI/ML and VLSI, with more paths to be added later.")

    steps = [
        ("Foundations", "Get comfortable with Python, basic statistics, linear algebra ideas such as vectors and matrices, and clear data handling."),
        ("Classical machine learning", "Learn how to frame a problem, split data, train a simple model, and evaluate it without leaking the test set."),
        ("Deep learning essentials", "Understand neural networks at a practical level: representations, loss, training, overfitting and why data quality matters."),
        ("Language models and RAG", "Study how large language models are used in applications, and how retrieval can ground answers in documents."),
        ("Applied projects", "Build a few small, complete projects with a README, evaluation and limitations. Prefer work you can explain end to end."),
        ("Engineering habits", "Add testing, version control, basic deployment and a habit of writing down what did not work."),
    ]
    step_html = "".join(
        f'<div class="step"><div class="step-num">{i}</div><div><h3>{t}</h3><p>{d}</p></div></div>'
        for i, (t, d) in enumerate(steps, 1)
    )
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Sample roadmap</p>
        <h1>AI/ML engineer roadmap</h1>
        <p class="lede">A generic starting map for someone who wants to move toward applied machine-learning work. Adjust the pace to your background.</p>
        {sample_note("roadmap")}
        <div class="roadmap">{step_html}</div>
        <p>Related reading: <a href="article-rag.html">What is RAG?</a>, <a href="article-ai-agents.html">How AI Agents Work</a> and <a href="article-aiml-interview.html">How to prepare for an AI/ML interview</a>.</p>
      </div>
    </section>
    """
    page("roadmap-aiml.html", "AI/ML Engineer Roadmap", "Explore", body,
         "A sample AI/ML engineer learning roadmap covering foundations, models, RAG and applied projects.")


def build_news():
    body = """
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Tech News &amp; Insights</p>
        <h1>Notes and analysis</h1>
        <p class="lede">This section is reserved for weekly AI updates, semiconductor industry notes, chip-launch explainers, company developments, job-market observations and clearly labelled personal opinions.</p>
        <div class="placeholder">
          <span class="badge badge-soon">Coming later</span>
          <h3>No updates have been published yet</h3>
          <p>Nothing is shown here until an original note is written. News items will include a date, and opinion will be separated from verified facts.</p>
        </div>
      </div>
    </section>
    """
    page("news.html", "Tech News & Insights", "Explore", body,
         "Tech news and insights from NishantVerse will appear here once original notes are published.")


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
    page("articles.html", "Sample Overviews", "Explore", body,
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


def build_glossary():
    items = []
    for term, expand, meaning in GLOSSARY:
        terms = f"{term} {expand} {meaning}"
        items.append(
            f'<div class="glossary-item" data-glossary-item data-terms="{esc(terms)}"><dt>{esc(term)}</dt><dd><em>{esc(expand)}.</em> {esc(meaning)}</dd></div>'
        )
    body = f"""
    <section class="page-hero">
      <div class="wrap prose">
        <p class="section-kicker">Tech glossary</p>
        <h1>Terms, explained simply</h1>
        <p class="lede">Short public-level definitions for words used across the library. These are starting explanations, not complete textbook entries.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <label class="muted" for="glossary-search">Search the glossary</label>
        <input class="search" id="glossary-search" data-glossary-search type="search" placeholder="Try RAG, FinFET, TBW or wear leveling">
        <div class="glossary">{''.join(items)}</div>
        <p class="muted hidden" data-glossary-empty>No terms match that search.</p>
      </div>
    </section>
    """
    page("glossary.html", "Tech Glossary", "Explore", body,
         "A plain-language glossary of AI, VLSI, semiconductor and SSD terms used on NishantVerse.")


def article(filename, title, category, problem, explanation, example, use, takeaways, references, more=""):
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
    page(filename, title, "Explore", body, f"Sample overview: {title} — generic educational starter content on NishantVerse.")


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


def build_robots():
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.txt\n",
        encoding="utf-8",
    )
    paths = [
        "index.html", "explore.html", "about.html", "projects.html", "contact.html",
        "ai-ml.html", "vlsi.html", "ssd.html", "programming.html", "interviews.html",
        "future.html", "roadmaps.html", "roadmap-aiml.html", "news.html",
        "glossary.html", "articles.html",
    ] + [a[1] for a in ARTICLES]
    (ROOT / "sitemap.txt").write_text(
        "\n".join(f"{BASE}/{p if p != 'index.html' else ''}" for p in paths) + "\n",
        encoding="utf-8",
    )


def main():
    build_home()
    build_explore()
    build_about()
    build_projects()
    build_contact()
    build_sections()
    build_roadmaps()
    build_news()
    build_articles_index()
    build_glossary()
    build_article_pages()
    build_robots()
    html_files = sorted(ROOT.glob("*.html"))
    print(f"Wrote {len(html_files)} HTML pages in {ROOT}")


if __name__ == "__main__":
    main()
