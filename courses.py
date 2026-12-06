"""Course engine for NishantVerse.

Content lives in content/<course>/: a course.txt file plus one NN-*.txt file per chapter.
Chapter file format:
    # Chapter title
    > one-line chapter summary
    ## lesson: Lesson title | lesson-slug
    ...lesson body in light markdown...
    @takeaways
    - point
    @quiz
    ? Question
    - wrong option
    + right option
    = explanation
Directives inside a lesson body:
    !img key | caption      (key from content_images.json)
    !svg name | caption     (name from diagrams.py)
    !note text   /   !tip text
Links: [text](@course/lesson-slug) points to another lesson; normal URLs work too.
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
IMAGES = json.loads((ROOT / "content_images.json").read_text(encoding="utf-8"))
UPDATED = "December 2026"

COURSE_ORDER = ["reliability", "vlsi", "comp-arch", "ai-ml", "ssd", "programming", "interviews", "future"]


def esc(s):
    return html.escape(s, quote=True)


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ---------------------------------------------------------------- parsing
def parse_course(slug):
    folder = CONTENT / slug
    meta = {"slug": slug, "intro": []}
    for line in (folder / "course.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\w+):\s*(.*)$", line)
        if m and m.group(1) in {"title", "icon", "blurb", "level", "kicker"}:
            meta[m.group(1)] = m.group(2).strip()
        else:
            meta["intro"].append(line)
    meta["intro"] = "\n".join(meta["intro"]).strip()
    chapters = []
    for f in sorted(folder.glob("[0-9][0-9]-*.txt")):
        chapters.append(parse_chapter(f, slug))
    meta["chapters"] = chapters
    lessons = []
    for ci, ch in enumerate(chapters, 1):
        ch["num"] = ci
        for li, le in enumerate(ch["lessons"], 1):
            le["num"] = li
            le["chapter"] = ch
            le["course"] = slug
            le["file"] = f"{slug}-{ch['slug']}-{le['slug']}.html"
            le["id"] = f"{slug}/{le['slug']}"
            lessons.append(le)
    meta["lessons"] = lessons
    return meta


def parse_chapter(path, course):
    text = path.read_text(encoding="utf-8")
    ch = {"title": "", "summary": "", "lessons": [], "slug": re.sub(r"^\d+-", "", path.stem)}
    current = None
    mode = "body"
    for raw in text.splitlines():
        line = raw.rstrip("\n")
        if line.startswith("# ") and not ch["title"]:
            ch["title"] = line[2:].strip()
            continue
        if line.startswith("> ") and current is None:
            ch["summary"] = line[2:].strip()
            continue
        m = re.match(r"^## lesson:\s*(.+?)\s*\|\s*([a-z0-9-]+)\s*$", line)
        if m:
            current = {"title": m.group(1), "slug": m.group(2), "body": [], "takeaways": [], "quiz": []}
            ch["lessons"].append(current)
            mode = "body"
            continue
        if current is None:
            continue
        if line.strip() == "@takeaways":
            mode = "take"; continue
        if line.strip() == "@quiz":
            mode = "quiz"; continue
        if mode == "body":
            current["body"].append(line)
        elif mode == "take":
            if line.startswith("- "):
                current["takeaways"].append(line[2:].strip())
        elif mode == "quiz":
            if line.startswith("? "):
                current["quiz"].append({"q": line[2:].strip(), "opts": [], "exp": ""})
            elif line.startswith(("- ", "+ ")) and current["quiz"]:
                current["quiz"][-1]["opts"].append((line[2:].strip(), line[0] == "+"))
            elif line.startswith("= ") and current["quiz"]:
                current["quiz"][-1]["exp"] = line[2:].strip()
    for le in ch["lessons"]:
        le["body"] = "\n".join(le["body"]).strip()
        for q in le["quiz"]:
            assert sum(1 for _, ok in q["opts"] if ok) == 1, f"{path.name}:{le['slug']}: quiz needs one right answer: {q['q']}"
    return ch


# ---------------------------------------------------------------- markdown-lite
class Ctx:
    def __init__(self, resolver, diagrams):
        self.resolver = resolver
        self.diagrams = diagrams
        self.images = []
        self.headings = []


def inline(text, ctx):
    parts = re.split(r"(`[^`]+`)", text)
    out = []
    for p in parts:
        if p.startswith("`") and p.endswith("`") and len(p) > 1:
            out.append(f"<code>{esc(p[1:-1])}</code>")
            continue
        s = esc(p)
        def link(m):
            label, url = m.group(1), html.unescape(m.group(2))
            if url.startswith("@"):
                target = ctx.resolver(url[1:])
                return f'<a href="{target}">{label}</a>'
            ext = url.startswith("http")
            attrs = ' rel="noopener noreferrer"' if ext else ""
            return f'<a href="{esc(url)}"{attrs}>{label}</a>'
        s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
        out.append(s)
    return "".join(out)


def figure_img(key, caption, ctx):
    im = IMAGES[key]
    ctx.images.append(key)
    lic = esc(im["license"])
    lic_html = f'<a href="{esc(im["license_url"])}" rel="noopener noreferrer">{lic}</a>' if im.get("license_url") else lic
    light = " figure-light" if im["kind"] == "diagram" else ""
    return (f'<figure class="figure{light}"><img src="{im["file"]}" width="{im["w"]}" height="{im["h"]}" loading="lazy" decoding="async" alt="{esc(caption)}">'
            f'<figcaption>{inline(caption, ctx)}<span class="credit">Image: {esc(im["artist"])} · {lic_html} · '
            f'<a href="{esc(im["page"])}" rel="noopener noreferrer">Wikimedia Commons</a></span></figcaption></figure>')



def md(text, ctx):
    lines = text.split("\n")
    out, para, i = [], [], 0
    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para), ctx)}</p>")
            para.clear()
    while i < len(lines):
        line = lines[i]
        st = line.strip()
        if st.startswith("```"):
            flush()
            lang = st[3:].strip()
            buf = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i]); i += 1
            label = f'<span class="code-lang">{esc(lang)}</span>' if lang else ""
            out.append(f'<pre>{label}<button class="copy-btn" type="button">Copy</button><code>{esc(chr(10).join(buf))}</code></pre>')
            i += 1
            continue
        if not st:
            flush(); i += 1; continue
        if st.startswith("!img "):
            flush(); key, _, cap = st[5:].partition("|")
            out.append(figure_img(key.strip(), cap.strip(), ctx)); i += 1; continue
        if st.startswith("!video "):
            raise SystemExit(f"Video embeds have been removed; leftover directive: {st}")
        if st.startswith("!svg "):
            flush(); name, _, cap = st[5:].partition("|")
            svg = ctx.diagrams[name.strip()]
            out.append(f'<figure class="figure figure-svg">{svg}<figcaption>{inline(cap.strip(), ctx)}<span class="credit">Diagram drawn for NishantVerse</span></figcaption></figure>')
            i += 1; continue
        if st.startswith("!q "):
            flush(); level, _, qtitle = st[3:].partition("|")
            level = level.strip(); qtitle = qtitle.strip()
            assert level in ("Easy", "Medium", "Hard"), f"bad difficulty: {st}"
            ctx.qcount = getattr(ctx, "qcount", 0) + 1
            ctx.headings.append(qtitle)
            out.append(f'<section class="qcard" id="q{ctx.qcount}"><header class="qhead"><h3><span class="qnum">Q{ctx.qcount}</span> {inline(qtitle, ctx)}</h3>'
                       f'<span class="level level-{level.lower()}">{level}</span></header><div class="qproblem">')
            i += 1; continue
        if st.startswith("!hint "):
            flush()
            out.append(f'</div><details class="qhint"><summary>Hint</summary><p>{inline(st[6:], ctx)}</p></details>')
            i += 1; continue
        if st == "!solution":
            flush()
            out.append('<details class="qsol"><summary>Show solution</summary><div class="qsol-body">')
            i += 1; continue
        if st.startswith("!key "):
            flush()
            out.append(f'<p class="qkey"><strong>Key idea:</strong> {inline(st[5:], ctx)}</p></div></details>')
            i += 1; continue
        if st == "!endq":
            flush(); out.append("</section>"); i += 1; continue
        if st.startswith("!meta "):
            flush(); parts = [x.strip() for x in st[6:].split(" | ")]
            assert len(parts) == 3, f"!meta needs level | prerequisites | type: {st}"
            out.append(f'<p class="lesson-facts"><span><b>Level:</b> {inline(parts[0], ctx)}</span><span><b>Prerequisites:</b> {inline(parts[1], ctx)}</span><span><b>Type:</b> {inline(parts[2], ctx)}</span></p>')
            i += 1; continue
        if st.startswith("!note ") or st.startswith("!tip "):
            flush(); kind = "note" if st.startswith("!note") else "tip"
            label = "Note" if kind == "note" else "Tip"
            out.append(f'<p class="callout callout-{kind}"><strong>{label}:</strong> {inline(st.split(" ",1)[1], ctx)}</p>')
            i += 1; continue
        m = re.match(r"^(#{3,4})\s+(.*)$", st)
        if m:
            flush(); lvl = len(m.group(1)); hid = slugify(m.group(2))
            ctx.headings.append(m.group(2))
            out.append(f'<h{lvl} id="{hid}">{inline(m.group(2), ctx)}</h{lvl}>'); i += 1; continue
        if st.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", lines[i].strip().strip("|"))]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head = "".join(f"<th>{inline(c, ctx)}</th>" for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{inline(c, ctx)}</td>" for c in r) + "</tr>" for r in rows[1:])
            out.append(f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
            continue
        if re.match(r"^(- |\d+\. )", st):
            flush(); ordered = bool(re.match(r"^\d+\. ", st)); items = []
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i].strip()):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i].strip())); i += 1
            tag = "ol" if ordered else "ul"
            first_no = int(re.match(r"^(\d+)\. ", st).group(1)) if ordered else 1
            tag_open = f'<ol start="{first_no}">' if ordered and first_no != 1 else f"<{tag}>"
            out.append(tag_open + "".join(f"<li>{inline(x, ctx)}</li>" for x in items) + f"</{tag}>")
            continue
        if st.startswith("<"):
            flush(); out.append(st); i += 1; continue
        para.append(st); i += 1
    flush()
    return "\n".join(out)


def plain(text):
    t = re.sub(r"```.*?```", " ", text, flags=re.S)
    t = re.sub(r"^!meta .*$", " ", t, flags=re.M)
    t = re.sub(r"^!(img|svg|note|tip|q|hint|key)\s+", "", t, flags=re.M)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"^!(solution|endq)\s*$", " ", t, flags=re.M)
    t = re.sub(r"[#*`|>]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def minutes(le):
    words = len(plain(le["body"]).split()) + 15 * len(le["quiz"]) + 10 * len(le["takeaways"])
    return max(3, round(words / 190))


# ---------------------------------------------------------------- rendering
def course_toc(course, current=None):
    parts = ['<ol class="toc-chapters">']
    for ch in course["chapters"]:
        parts.append(f'<li><span class="toc-ch"><span class="toc-num">{ch["num"]}</span>{esc(ch["title"])}</span><ol class="toc-lessons">')
        for le in ch["lessons"]:
            cur = ' aria-current="page" class="is-current"' if current is le else ""
            parts.append(f'<li><a href="{le["file"]}" data-lesson="{le["id"]}"{cur}>{esc(le["title"])}</a></li>')
        parts.append("</ol></li>")
    parts.append("</ol>")
    return "".join(parts)


def quiz_html(le):
    if not le["quiz"]:
        return ""
    qs = []
    for qi, q in enumerate(le["quiz"], 1):
        opts = "".join(
            f'<li><button type="button" class="quiz-opt" data-correct="{"1" if ok else "0"}">{esc(o)}</button></li>'
            for o, ok in q["opts"])
        right = next(o for o, ok in q["opts"] if ok)
        qs.append(f'<div class="quiz-q"><p class="quiz-question"><span>Q{qi}.</span> {esc(q["q"])}</p><ul class="quiz-opts">{opts}</ul>'
                  f'<p class="quiz-exp" hidden><strong>Answer:</strong> {esc(right)}. {esc(q["exp"])}</p></div>')
    return (f'<section class="quiz" aria-labelledby="quiz-h"><h2 id="quiz-h">Quick self-check</h2>'
            f'<p class="muted">Tap an answer. You will see right away if it is correct, with a short explanation.</p>{"".join(qs)}'
            f'<p class="quiz-score muted" aria-live="polite"></p>'
            f'<noscript><p class="muted">Turn on JavaScript to check your answers.</p></noscript></section>')


def lesson_page(site, course, le, prev, nxt, diagrams, resolver, stats):
    ctx = Ctx(resolver, diagrams)
    body_html = md(le["body"], ctx)
    stats["images"].update(ctx.images)
    take = "".join(f"<li>{inline(t, ctx)}</li>" for t in le["takeaways"])
    ch = le["chapter"]
    def navlink(x, label, cls):
        if not x:
            return f'<span class="{cls} is-empty"></span>'
        return f'<a class="{cls}" href="{x["file"]}"><small>{label}</small>{esc(x["title"])}</a>'
    body = f"""
    <div class="wrap lesson-layout">
      <aside class="course-sidebar" aria-label="Course contents">
        <details class="toc-box" open>
          <summary><span>{esc(course['title'])}</span><span class="toc-progress" data-course-progress="{course['slug']}"></span></summary>
          <a class="toc-overview" href="{course['slug']}.html">Course overview</a>
          {course_toc(course, le)}
        </details>
      </aside>
      <article class="lesson" data-lesson-id="{le['id']}" data-course="{course['slug']}">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="explore.html">Courses</a> / <a href="{course['slug']}.html">{esc(course['title'])}</a> / <span>Chapter {ch['num']}</span></nav>
        <p class="section-kicker">Chapter {ch['num']}: {esc(ch['title'])} · Lesson {le['num']}</p>
        <h1>{esc(le['title'])}</h1>
        <p class="lesson-meta"><span>About {minutes(le)} min read</span><span>Updated {UPDATED}</span><span class="done-flag" hidden>✓ Completed</span></p>
        <div class="prose lesson-body">{body_html}</div>
        <section class="takeaways"><h2>Key takeaways</h2><ul>{take}</ul></section>
        {quiz_html(le)}
        <div class="complete-row"><button class="btn btn-primary mark-done" type="button" data-lesson="{le['id']}">Mark lesson as complete</button></div>
        <nav class="pager" aria-label="Lesson navigation">{navlink(prev, "← Previous", "pager-prev")}{navlink(nxt, "Next →", "pager-next")}</nav>
      </article>
    </div>"""
    site.page(le["file"], le["title"], site.course_active(course["slug"]), body, f"{le['title']} — a lesson in the {course['title']} course on NishantVerse.")
    return {"t": le["title"], "u": le["file"], "c": course["title"], "h": ctx.headings,
            "x": plain(le["body"])[:2400] + " " + " ".join(le["takeaways"])}


def overview_page(site, course, diagrams, resolver):
    ctx = Ctx(resolver, diagrams)
    intro = md(course["intro"], ctx)
    total_min = sum(minutes(le) for le in course["lessons"])
    chapters = []
    for ch in course["chapters"]:
        items = "".join(
            f'<li><a href="{le["file"]}" data-lesson="{le["id"]}"><span>{ch["num"]}.{le["num"]} {esc(le["title"])}</span><small>{minutes(le)} min</small></a></li>'
            for le in ch["lessons"])
        chapters.append(f'<section class="chapter-card"><h3><span class="toc-num">{ch["num"]}</span>{esc(ch["title"])}</h3>'
                        f'<p class="muted">{esc(ch["summary"])}</p><ol class="lesson-list">{items}</ol></section>')
    first = course["lessons"][0]
    body = f"""
    <section class="page-hero">
      <div class="wrap">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="explore.html">Courses</a> / <span>{esc(course['title'])}</span></nav>
        <p class="section-kicker">{esc(course.get('kicker','Course'))}</p>
        <h1>{esc(course['title'])}</h1>
        <p class="lede">{esc(course['blurb'])}</p>
        <div class="course-stats"><span><b>{len(course['chapters'])}</b> chapters</span><span><b>{len(course['lessons'])}</b> lessons</span><span><b>~{round(total_min/60,1)}</b> hours of reading</span><span>Level: {esc(course.get('level','Beginner friendly'))}</span></div>
        <div class="progress-line" data-course-bar="{course['slug']}" data-total="{len(course['lessons'])}"><span></span></div>
        <p class="muted progress-text" data-course-text="{course['slug']}"></p>
        <div class="actions"><a class="btn btn-primary" href="{first['file']}">Start lesson 1</a><a class="btn btn-ghost" href="#chapters">See all chapters</a></div>
      </div>
    </section>
    <section class="section"><div class="wrap prose course-intro">{intro}</div></section>
    <section class="section" id="chapters"><div class="wrap"><h2>Chapters and lessons</h2><div class="chapter-grid">{''.join(chapters)}</div></div></section>
    """
    site.page(f"{course['slug']}.html", course["title"], site.course_active(course["slug"]), body, f"{course['title']}: {course['blurb']}")
    return {"t": course["title"] + " (course)", "u": f"{course['slug']}.html", "c": "Courses", "h": [c["title"] for c in course["chapters"]], "x": plain(course["intro"])[:1500]}


def load_all():
    courses = [parse_course(s) for s in COURSE_ORDER]
    index = {}
    for c in courses:
        for le in c["lessons"]:
            assert le["id"] not in index, f"duplicate lesson id {le['id']}"
            index[le["id"]] = le
    return courses, index


def build_courses(site, diagrams):
    courses, index = load_all()
    def resolver(key):
        if key not in index:
            raise KeyError(f"Broken internal lesson link: @{key}")
        return index[key]["file"]
    stats = {"images": set()}
    search = []
    for c in courses:
        search.append(overview_page(site, c, diagrams, resolver))
        ls = c["lessons"]
        for i, le in enumerate(ls):
            search.append(lesson_page(site, c, le, ls[i-1] if i else None, ls[i+1] if i + 1 < len(ls) else None, diagrams, resolver, stats))
    return courses, index, resolver, search, stats
