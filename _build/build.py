#!/usr/bin/env python3
"""Builds the Ovillo website into the repository folder (plain HTML, no build step on Cloudflare).
Run: python3 build.py /path/to/ovillo-site
Every claim here was checked against the app's own guide (src/help) at 0.107.0, December 29, 2026."""
import sys, json, pathlib, html

APP = "Ovillo"
SITE = "https://ovillo.team"
EMAIL = "support@ovillo.team"
TODAY = "2026-12-29"
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "out")
HERE = pathlib.Path(__file__).parent

LANG = "en"
NAV = [("/features", "Features"), ("/uses", "Uses"), ("/learn", "Learn"), ("/support", "Support")]
FOOT = [("/about", "About"), ("/features", "Features"), ("/uses", "Uses"), ("/learn", "Learn"), ("/support", "Support"), ("/privacy", "Privacy")]
T = {"skip": "Skip to content", "made": "is made by one person.", "other": "Español", "other_lang": "es"}

# The same page in each language: English path → Spanish path
ALT = {"/index": "/es", "/features": "/es/funciones", "/uses": "/es/usos",
       "/uses/church-history": "/es/usos/historia-de-la-iglesia", "/uses/world-history": "/es/usos/historia-universal",
       "/uses/teaching": "/es/usos/ensenanza", "/uses/family-history": "/es/usos/historia-familiar",
       "/learn": "/es/aprender", "/learn/synchronological-chart": "/es/aprender/cuadro-sincronologico",
       "/learn/church-history-timeline": "/es/aprender/linea-de-tiempo-historia-de-la-iglesia",
       "/learn/who-lived-at-the-same-time": "/es/aprender/quien-vivio-al-mismo-tiempo",
       "/learn/age-of-exploration-timeline": "/es/aprender/linea-de-tiempo-era-de-los-descubrimientos",
       "/learn/timeline-of-a-life": "/es/aprender/linea-de-tiempo-de-una-vida",
       "/about": "/es/acerca",
       "/support": "/es/soporte", "/privacy": "/es/privacidad", "/404": None}
ALT_BACK = {v: k for k, v in ALT.items() if v}

def url_of(path):
    if path == "/index": return SITE + "/"
    if path == "/es": return SITE + "/es/"
    return SITE + path

def page(path, title, desc, body, current=None, ld=None, og_type="website"):
    canon = url_of(path)
    en = path if LANG == "en" else ALT_BACK.get(path)
    es = ALT.get(path) if LANG == "en" else path
    alts = ""
    if en and es:
        alts = (f'<link rel="alternate" hreflang="en" href="{url_of(en)}">\n'
                f'<link rel="alternate" hreflang="es" href="{url_of(es)}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{url_of(en)}">')
    other = es if LANG == "en" else en
    other_link = f'<a href="{url_of(other).replace(SITE, "")}" hreflang="{T["other_lang"]}" lang="{T["other_lang"]}">{T["other"]}</a>' if other else ""
    home = "/" if LANG == "en" else "/es/"
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV)
    foot = "".join(f'<a href="{h}">{t}</a>' for h, t in FOOT) + other_link
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    doc = f"""<!DOCTYPE html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
{'<meta name="msvalidate.01" content="4A548C636B4D1A794315865E34C76973">' if path == "/index" else ""}
{alts}
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{APP}">
<meta property="og:locale" content="{"en_US" if LANG == "en" else "es_419"}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
{lds}
</head>
<body>
<a class="skip" href="#main">{T["skip"]}</a>
<header class="top"><div class="wrap">
  <a class="brand" href="{home}"><picture><source srcset="/logo-mark-dark.png" media="(prefers-color-scheme: dark)"><img src="/logo-mark.png" alt=""></picture>{APP}</a>
  <nav aria-label="Site">{nav}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <span>© 2026 Omar Arguelles · {APP} {T["made"]}</span>
  <nav aria-label="Footer">{foot}</nav>
</div></footer>
</body>
</html>
"""
    if path == "/index": f = OUT / "index.html"
    elif path == "/es": f = OUT / "es" / "index.html"
    else: f = OUT / (path.strip("/") + ".html")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc)
    return canon

# ───────────── pictures ─────────────
def X(yr):  # 300 → 110, 480 → 700
    return 110 + (yr - 300) * (590 / 180)

POPES = [(314, 335), (336, 336.7), (337, 352), (352, 366), (366, 384), (384, 399), (399, 401), (401, 417),
         (417, 418), (418, 422), (422, 432), (432, 440), (440, 461), (461, 468), (468, 480)]
EMPERORS = [(306, 337), (337, 361), (361, 363), (363, 364), (364, 378), (379, 395), (395, 408), (408, 450),
            (450, 457), (457, 474), (474, 480)]

L = {"aria": "Illustration of two Story Streams, Christianity and Rome, on one time scale from 300 to 480: the popes and the emperors as succession lines, writers as bars, and three councils as key events across both",
     "Christianity": "Christianity", "Rome": "Rome", "s1": "Story Stream 1", "s2": "Story Stream 2", "Popes": "Popes", "Emperors": "Emperors",
     "Nicaea": "Nicaea", "Constantinople": "Constantinople", "Chalcedon": "Chalcedon", "Athanasius": "Athanasius", "Ambrose": "Ambrose",
     "Jerome": "Jerome", "Augustine": "Augustine", "Constantine I": "Constantine I", "Theodosius I": "Theodosius I", "Theodosius II": "Theodosius II"}

def streams_svg():
    """Two Story Streams on one time scale, as the app draws them: time left to right."""
    s = [f'<svg viewBox="0 0 720 360" role="img" aria-label="{L["aria"]}">']
    # ruler
    s.append('<rect x="110" y="8" width="590" height="24" rx="6" fill="var(--band)"/>')
    for yr in range(300, 481, 30):
        x = X(yr)
        s.append(f'<line x1="{x:.0f}" x2="{x:.0f}" y1="32" y2="352" stroke="var(--line)" stroke-width="1"/>')
        anchor, dx = ("end", -4) if yr == 480 else ("start", 4)
        s.append(f'<text x="{x+dx:.0f}" y="25" font-size="12" text-anchor="{anchor}" fill="var(--muted)">{yr}</text>')
    # key events: councils
    for yr, n, ty in [(325, L["Nicaea"], 47), (381, L["Constantinople"], 47), (451, L["Chalcedon"], 47)]:
        x = X(yr)
        anchor, dx = ("start", 8)
        s.append(f'<line x1="{x:.0f}" x2="{x:.0f}" y1="40" y2="352" stroke="var(--thread)" stroke-width="2" stroke-dasharray="3 4"/>')
        s.append(f'<rect x="{x-4:.0f}" y="38" width="8" height="8" transform="rotate(45 {x:.0f} 42)" fill="var(--thread)"/>')
        s.append(f'<text x="{x+dx:.0f}" y="{ty}" font-size="11" text-anchor="{anchor}" fill="var(--ink)">{n} {yr}</text>')
    # stream 1: Christianity
    s.append('<rect x="10" y="58" width="94" height="170" rx="8" fill="var(--wool)"/>')
    s.append(f'<text x="20" y="80" font-size="13" font-weight="600" fill="var(--bg)" font-family="Poppins,system-ui,sans-serif">{L["Christianity"]}</text>')
    s.append(f'<text x="20" y="96" font-size="11" fill="var(--bg)" opacity=".8">{L["s1"]}</text>')
    s.append('<rect x="110" y="58" width="590" height="170" rx="8" fill="var(--band)" opacity=".6"/>')
    s.append(f'<text x="118" y="74" font-size="11" fill="var(--muted)">{L["Popes"]}</text>')
    for i, (a, b) in enumerate(POPES):
        s.append(f'<rect x="{X(a):.1f}" y="80" width="{max(2, X(b)-X(a)-1):.1f}" height="14" fill="var(--wool)" opacity="{0.95 if i % 2 else 0.7}"/>')
    rows = [(L["Athanasius"], 300, 373, 112), (L["Ambrose"], 339, 397, 140), (L["Jerome"], 347, 420, 168), (L["Augustine"], 354, 430, 196)]
    for n, a, b, yy in rows:
        s.append(f'<rect x="{X(a):.0f}" y="{yy}" width="{X(b)-X(a):.0f}" height="20" rx="5" fill="var(--wool-2)"/>')
        s.append(f'<text x="{X(a)+6:.0f}" y="{yy+14}" font-size="12" fill="var(--ink)">{n}</text>')
    # stream 2: Rome
    s.append('<rect x="10" y="240" width="94" height="108" rx="8" fill="var(--muted)"/>')
    s.append(f'<text x="20" y="262" font-size="13" font-weight="600" fill="var(--bg)" font-family="Poppins,system-ui,sans-serif">{L["Rome"]}</text>')
    s.append(f'<text x="20" y="278" font-size="11" fill="var(--bg)" opacity=".8">{L["s2"]}</text>')
    s.append('<rect x="110" y="240" width="590" height="108" rx="8" fill="var(--band)" opacity=".6"/>')
    s.append(f'<text x="118" y="256" font-size="11" fill="var(--muted)">{L["Emperors"]}</text>')
    for i, (a, b) in enumerate(EMPERORS):
        s.append(f'<rect x="{X(a):.1f}" y="262" width="{max(2, X(b)-X(a)-1):.1f}" height="14" fill="var(--muted)" opacity="{0.95 if i % 2 else 0.65}"/>')
    for n, a, yy in [(L["Constantine I"], 306, 298), (L["Theodosius I"], 379, 298), (L["Theodosius II"], 408, 322)]:
        s.append(f'<text x="{X(a):.0f}" y="{yy}" font-size="12" fill="var(--ink)">{n}</text>')
    s.append('</svg>')
    return "".join(s)

def map_svg():
    pts = [(150, 170, "Rome"), (330, 130, "Constantinople"), (420, 230, "Jerusalem"), (360, 280, "Alexandria"), (250, 120, "Milan"), (520, 120, "Antioch")]
    s = ['<svg viewBox="0 0 640 340" role="img" aria-label="Illustration of places on a map as heat, with the play slider below">']
    s.append('<rect x="0" y="0" width="640" height="300" rx="16" fill="var(--band)"/>')
    s.append('<path d="M40 210 C90 150 140 140 200 150 C260 160 280 110 340 100 C400 90 470 80 600 95 L600 300 L40 300 Z" fill="var(--bg)" opacity=".75"/>')
    for i, (x, yy, n) in enumerate(pts):
        r = 9 + (i % 3) * 5
        s.append(f'<circle cx="{x}" cy="{yy}" r="{r+10}" fill="var(--thread)" opacity=".18"/><circle cx="{x}" cy="{yy}" r="{r/2+3}" fill="var(--thread)"/>')
        s.append(f'<text x="{x}" y="{yy-r-8}" text-anchor="middle" font-size="13" fill="var(--ink)">{n}</text>')
    s.append('<rect x="70" y="318" width="530" height="6" rx="3" fill="var(--line)"/><rect x="70" y="318" width="230" height="6" rx="3" fill="var(--thread)"/><circle cx="300" cy="321" r="10" fill="var(--wool)"/>')
    s.append('<path d="M36 312 L52 321 L36 330 Z" fill="var(--wool)"/>')
    s.append('</svg>')
    return "".join(s)

def lanes_svg():
    s = ['<svg viewBox="0 0 600 190" role="img" aria-label="Illustration of a succession lane: one office as a thin strip, each holder a piece of it, with a gap where the office was vacant">']
    s.append('<text x="30" y="40" font-size="14" font-weight="600" fill="var(--ink)" font-family="Poppins,system-ui,sans-serif">One office, one lane</text>')
    for a, b, n in [(30, 150, "Holder A"), (150, 290, "Holder B"), (330, 470, "Holder C"), (470, 570, "Holder D")]:
        s.append(f'<rect x="{a+1}" y="64" width="{b-a-2}" height="40" rx="6" fill="var(--wool)"/><text x="{a+12}" y="89" font-size="13" fill="var(--bg)">{n}</text>')
    s.append('<rect x="292" y="64" width="36" height="40" rx="6" fill="none" stroke="var(--thread)" stroke-width="2" stroke-dasharray="4 4"/>')
    s.append('<text x="310" y="132" text-anchor="middle" font-size="13" fill="var(--ink)">the gap: vacant</text>')
    s.append('<line x1="30" x2="570" y1="160" y2="160" stroke="var(--line)" stroke-width="2"/>')
    s.append('</svg>')
    return "".join(s)

def fig(inner, cap, wide=False):
    cls = ' class="hscroll"' if wide else ''
    return f'<figure style="margin:0"><div{cls}>{inner}</div><figcaption class="illus">{cap}</figcaption></figure>'

def shot(name, alt, cap, w, h):
    return fig(f'<img class="shot" src="/screens/{name}" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy">', cap)

SHOT_CHART = shot("chart-exploration.jpg", "Ovillo's chart: the Age of Exploration example, with the Kings of Portugal, the Monarchs of Spain and the Explorers on top, and voyages and treaties as bars across the years 1385 to 1598",
                  "The Age of Exploration, one of the examples that come with Ovillo", 1280, 800)
SHOT_STUDY = shot("study-stage.jpg", "A study of the Arian controversy, stage 1 of 4, 318 to 325: Arius and Eusebius of Nicomedia under Origin, Alexander of Alexandria under Response, and the Council of Nicaea and Constantine I under Councils and resolution",
                  "A study, step by step: the Arian controversy, from a timeline of the history of Christianity", 1600, 567)
SHOT_PRINT = shot("print-window.jpg", "The Print window: paper, plan sheets or a plotter roll, true scale of one century to three inches, and a preview of the wall chart",
                  "The Print window, with a wall chart at true scale", 1192, 764)
SHOT_LEARN = shot("learn-tours.jpg", "The Learn Ovillo window: tours for a first timeline, places and pictures, lanes and kinds, a study, the map and a wall chart",
                  "Learn Ovillo: short tours on a practice timeline", 676, 660)

COMING = '<span class="status">Coming soon to the Mac App Store · iPad later</span>'

SOFTWARE = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": APP,
            "applicationCategory": "EducationalApplication", "operatingSystem": "macOS 11 or later",
            "description": "A timeline app for history, a life, a family or a company. Read many stories side by side on one time scale, study any event in depth, and see it on the map. Timelines are files on your own Mac.",
            "url": SITE + "/", "image": SITE + "/screens/chart-exploration.jpg", "author": {"@type": "Person", "name": "Omar Arguelles"}}

def article_ld(path, title, desc):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
            "datePublished": "2026-12-16", "dateModified": TODAY, "mainEntityOfPage": SITE + path,
            "author": {"@type": "Person", "name": "Omar Arguelles"}, "publisher": {"@type": "Organization", "name": APP}}

def crumbs(*items):
    parts = [f'<a href="{h}">{t}</a>' if h else t for h, t in items]
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, **({"item": SITE + h} if h else {})} for i, (h, t) in enumerate(items)]}
    return f'<p class="crumbs">{" › ".join(parts)}</p>', ld

urls = []

# ───────────── Home ─────────────
home = f"""
<section class="hero"><div class="wrap">
  <div>
    <p class="eyebrow">A timeline app for Mac</p>
    <h1>See history side by side, on the map, and in depth.</h1>
    <p class="lede">{APP} draws people, events, places and books on one time scale, so you can see what was happening everywhere at once. Each timeline is a file on your own Mac.</p>
    <div class="cta"><a class="btn" href="/features">See what it does</a>{COMING}</div>
  </div>
  {SHOT_CHART}
</div></section>

<section class="band"><div class="wrap">
  <h2 style="margin-top:0">Three ways to read a timeline</h2>
  <div class="cards">
    <a class="card" href="/features#story-streams"><h3>Side by side</h3><p>Story Streams put peoples, places and institutions on one time scale. Read down the chart to see what happened at the same time.</p></a>
    <a class="card" href="/features#studies"><h3>In depth</h3><p>Make a study of any event: who and what was around it, in stages, as a map of its links, and step by step.</p></a>
    <a class="card" href="/features#maps"><h3>On the map</h3><p>See where things happened for the years on screen, and press Play to watch history move.</p></a>
  </div>
</div></section>

<section><div class="wrap">
  <h2>Made for</h2>
  <div class="cards">
    <a class="card" href="/uses/church-history"><h3>Church history</h3><p>Popes, emperors, councils and the Fathers of the Church, on one time scale.</p></a>
    <a class="card" href="/uses/world-history"><h3>World history</h3><p>Kingdoms and empires side by side, from the Age of Exploration to today.</p></a>
    <a class="card" href="/uses/teaching"><h3>Teaching and study</h3><p>Tell a period as a slideshow, print it as a wall chart, and hear it read aloud.</p></a>
  </div>
  <p style="margin-top:20px"><strong>Family history is coming after launch:</strong> your family's people and generations, beside the history they lived through. <a href="/uses/family-history">What's planned</a></p>
</div></section>

<section class="band"><div class="wrap read">
  <h2 style="margin-top:0">Your timelines stay yours</h2>
  <p>There are no accounts and no server of ours. Each timeline is a <code>.tmln</code> file on your Mac, which you can back up, copy and send like any document. The <a href="/privacy">privacy policy</a> lists every case where {APP} goes online, and what it sends.</p>
</div></section>

<section><div class="wrap read">
  <h2>Easy to start</h2>
  <p>{APP} comes with finished examples to explore, and short tours that teach it on a practice timeline of its own. New to this kind of timeline? Read <a href="/learn/synchronological-chart">what a synchronological chart is</a>: the 19th-century idea behind {APP}'s chart.</p>
</div></section>
"""
urls.append(page("/index", f"{APP} · Timeline app for Mac: history side by side, on the map, in depth",
                 f"{APP} is a timeline app for Mac. Read many stories side by side on one time scale, make a study of any event, see it on the map, and print it as a wall chart. Timelines are files on your own Mac.",
                 home, ld=[SOFTWARE]))

# ───────────── Features ─────────────
def feature(fid, title, text, picture):
    wide = " wide" if fid in ("story-streams", "studies") else ""
    return f'<div class="feature{wide}" id="{fid}"><div><h2>{title}</h2>{text}</div>{picture}</div>'

feat = f"""
<section class="page"><div class="wrap">
  <h1>Features</h1>
  <p class="lede">What {APP} does, one part at a time.</p>
  <p class="toc scroll"><a href="#story-streams">Story Streams</a><a href="#lanes">Lanes</a><a href="#studies">Studies</a><a href="#maps">Map</a><a href="#organize">Kinds and levels</a><a href="#key-events">Key events</a><a href="#slideshow">Slideshow</a><a href="#books">Books and sources</a><a href="#print">Wall charts</a><a href="#files">Files and sharing</a><a href="#start">Getting started</a></p>
""" + "".join([
feature("story-streams", "Side by side: Story Streams",
  "<p>A Story Stream is a people, a place or an institution with a story of its own, such as Christianity, Rome or Spain. Each is drawn as a band on the same time scale, so you can read down the chart and see what was happening at the same time.</p><p>Each stream shows only while its story lasts. Open one for all its rows, or show just its highlights. The idea is old and proven: <a href=\"/learn/synchronological-chart\">read the story</a>.</p>",
  fig(streams_svg(), "Illustration: Christianity and Rome, 300 to 480, with three councils as key events", wide=True)),
feature("lanes", "Lanes for offices",
  "<p>A lane is a row pinned on top of the chart. A <em>succession</em> lane holds one office, such as popes, emperors, kings or CEOs, as a thin strip with each holder a piece of it. Gaps show when the office was vacant, and holders at the same time share the strip.</p><p>Other lanes hold works of art with their pictures, or any entries you choose.</p>",
  fig(lanes_svg(), "Illustration")),
feature("studies", "In depth: studies",
  "<p>A study looks closely at one entry and everything around it: who and what, how and when. See it as a map of its links, as a timeline, or in <strong>stages</strong>, the course of the topic in columns, which Ovillo proposes from your dates.</p><p>Follow it as a <strong>river</strong> drawn on its real dates or as a <strong>path</strong>, one station per entry. Then go through it <strong>step by step</strong>, and end with how it turned out.</p>",
  SHOT_STUDY),
feature("maps", "On the map",
  "<p>The map follows the chart: it shows where things happened in the years on screen, as heat or as dots, with the borders of the time. Press <strong>▶ Play</strong> and the chart slides through time while the map follows.</p><p>Play a journey place by place. Draw today's streets under the places, add your own Esri key for satellite pictures, or keep an area for when you're offline.</p>",
  fig(map_svg(), "Illustration")),
feature("organize", "Kinds, labels and levels",
  "<p>Each entry is a <strong>kind</strong> of thing, such as a person, a voyage or a work of art, with its own drawing. <strong>Sets</strong> keep entries together, such as the popes or the explorers. <strong>Labels</strong> add role, region and tradition, and one of them can choose the colours.</p><p>A <strong>level</strong>, A to E, says how much an entry matters, so you can show only the most important ones when you zoom out.</p>",
  '<div class="note">Ready-made collections of kinds, for history, the modern world, family and life, or religion, give a new timeline a start.</div>'),
feature("key-events", "Key events and periods",
  "<p>A <strong>key event</strong>, such as a council or a treaty, is drawn as a line across the whole chart, so you can see what it cut through. <strong>Periods</strong> with a name, such as the Patristic Age, are shaded behind everything.</p>",
  '<div class="note">Link two entries with a role, such as teacher and student or patron and work, and the links are drawn on the chart in their roles\' colours.</div>'),
feature("slideshow", "A slideshow from the chart",
  "<p><strong>▶ Slideshow</strong> tells the timeline in order of time, one slide per entry, with its picture, its dates, its story and what it is connected to. Choose the levels, the years and the sections, by century, by period or by Story Stream. A slide can be read aloud.</p>",
  '<div class="note">Made for a class, a talk or a family evening: the story of a period, told from your own timeline.</div>'),
feature("books", "Books, sources and reading aloud",
  "<p>Keep each entry's references, typed or pasted from Zotero and library catalogues, and its media: pictures, books, PDFs, audio and videos, each with its credit. Read EPUB books and PDFs right beside the entries they belong to.</p><p>Have notes, books and PDFs read aloud, a sentence at a time, with your Mac's own voices. Optional natural voices read English and Spanish.</p>",
  '<div class="note">Your place is kept: stop reading and come back to it later.</div>'),
feature("print", "Wall charts and PDFs",
  "<p>Print a timeline as a <strong>wall chart</strong> at true scale, for example one century to three inches, on Letter sheets to put together, on plan sheets, or on a plotter roll. Or fit it to one page, print part of it, or save it as a PDF.</p>",
  SHOT_PRINT),
feature("files", "Files, versions and sharing",
  "<p>Each timeline is a <code>.tmln</code> file you own. It is saved as you work. Save a version before a big change and go back to it any time. Keep it in iCloud Drive to open it on another Mac.</p><p><strong>Share a copy</strong> sends a whole timeline as one file, and <strong>Share entries</strong> sends just some entries to another Ovillo user. You choose what to leave out. Export and import CSV, too.</p>",
  '<div class="note">No account, no subscription to keep your data alive, no server of ours. <a href="/privacy">Privacy policy</a></div>'),
feature("start", "Easy to start",
  f"<p>Home has finished examples to explore, such as the Age of Exploration: open one and you get a copy of your own to change. Short tours teach {APP} on a practice timeline, and templates, such as Rulers, a life or a company, start a new one.</p>",
  SHOT_LEARN),
]) + "</div></section>"
urls.append(page("/features", f"Features · {APP}: Story Streams, studies, maps and wall charts",
                 f"{APP}'s features: Story Streams on one time scale, succession lanes, studies in stages, maps that play through time, slideshows, wall charts, books and sources, and timelines kept as files.",
                 feat, current="/features"))

# ───────────── Uses ─────────────
uses_cards = """
<div class="cards">
  <a class="card" href="/uses/church-history"><h3>Church history</h3><p>Popes, emperors, councils and the Fathers, on one time scale.</p></a>
  <a class="card" href="/uses/world-history"><h3>World history</h3><p>Kingdoms and empires as Story Streams, side by side.</p></a>
  <a class="card" href="/uses/teaching"><h3>Teaching and study</h3><p>Slideshows, wall charts and reading aloud.</p></a>
  <a class="card" href="/uses/family-history"><h3>Family history <span class="tag">Coming</span></h3><p>Your family's generations beside the history they lived through.</p></a>
</div>"""
urls.append(page("/uses", f"Uses · What people make with {APP}",
                 f"What {APP} is for: church history, world history, teaching and study, and, after launch, family history.",
                 f'<section class="page"><div class="wrap"><h1>What it’s for</h1><p class="lede">{APP} works for any story told in years. These are the ones it was built around.</p>{uses_cards}</div></section>',
                 current="/uses"))

def use_page(path, title, desc, h1, lede, sections, crumb):
    cb, cld = crumbs(("/", "Home"), ("/uses", "Uses"), (None, crumb))
    body = f'<section class="page"><div class="wrap read"><article>{cb}<h1>{h1}</h1><p class="lede">{lede}</p>{sections}</article></div></section>'
    urls.append(page(path, title, desc, body, current="/uses", ld=[cld]))

use_page("/uses/church-history", f"Church history timeline · popes, councils and Fathers on one time scale · {APP}",
         f"Build a church history timeline in {APP}: the popes in a succession lane, emperors in a Story Stream of their own, councils as key events, the Fathers with their life dates, and studies of each controversy.",
         "A church history timeline you can read across", "Twenty centuries are a lot to hold in your head. On one time scale, the popes, the emperors, the councils and the writers of each age line up, so you can see who was alive and what was being decided.",
         f"""
<div style="margin:18px 0 8px">{fig(streams_svg(), "Illustration: the age of the first great councils", wide=True)}</div>
<h2>What you can follow at a glance</h2>
<ul>
  <li><strong>Succession:</strong> the popes in a lane of their own, with the vacancies between them.</li>
  <li><strong>Councils as key events:</strong> a line across the chart, so you see who reigned in Rome and in Constantinople at the time.</li>
  <li><strong>Writers:</strong> the Fathers and Doctors of the Church, with life dates, beside the events they wrote about.</li>
  <li><strong>Places:</strong> the sees, councils and journeys on the map, as time moves forward.</li>
</ul>
<h2>Each controversy, in depth</h2>
<p>Make a study of a controversy or a council, and {APP} lays it out in stages: who started it, who answered, and how it was settled. Keep the documents as PDFs or books beside each entry, with their sources.</p>
<div style="margin:18px 0">{SHOT_STUDY}</div>
<div class="note">{APP} grew out of a timeline of the history of Christianity, so it was tested on a large history from the start.</div>
<p>Getting started? Read <a href="/learn/church-history-timeline">how to make a church history timeline</a>.</p>
""", "Church history")

use_page("/uses/world-history", f"World history timeline app · kingdoms and empires side by side · {APP}",
         f"Compare world history across peoples and places in {APP}: Story Streams on one time scale, succession lanes for rulers, events on a map that plays through time.",
         "World history, across the same years", "History books tell one country at a time. Story Streams tell them together, so you can see that two stories, usually told apart, happened in the same century.",
         f"""
<div style="margin:18px 0 8px">{SHOT_CHART}</div>
<h2>Ways to lay it out</h2>
<ul>
  <li><strong>A Story Stream per people or place:</strong> Portugal, Spain, Rome. Read down the chart to compare them.</li>
  <li><strong>A lane per office:</strong> kings, emperors, presidents, with vacancies and shared reigns.</li>
  <li><strong>Levels:</strong> show only the turning points when you look at centuries, and everything when you zoom in.</li>
</ul>
<h2>Where it happened</h2>
<p>Give entries their places and journeys, press Play, and watch the map follow the years.</p>
<p>The idea is old and proven: see <a href="/learn/synchronological-chart">the history of the synchronological chart</a>, and <a href="/learn/who-lived-at-the-same-time">how to show who lived at the same time</a>. Or start with <a href="/learn/age-of-exploration-timeline">a timeline of the Age of Exploration</a>.</p>
""", "World history")

use_page("/uses/teaching", f"History timeline for teachers and students · {APP}",
         f"Teach and study history with {APP}: a slideshow from the chart, wall charts at true scale, one-file sharing, and reading aloud in English or Spanish.",
         "Timelines for teaching and study", "Students remember dates better when they see them in relation to each other. A timeline on one scale shows what came before, what came after, and what happened at the same time.",
         """
<h2>In the classroom</h2>
<ul>
  <li><strong>Tell it as a slideshow:</strong> one slide per entry, in order of time, with its picture and story.</li>
  <li><strong>Put it on the wall:</strong> print a wall chart at true scale, on sheets to put together, or save it as a PDF.</li>
  <li><strong>Share one file:</strong> Share a copy sends the whole timeline, and Share entries sends just a part.</li>
  <li><strong>Listen:</strong> notes, books and PDFs can be read aloud, in English or Spanish.</li>
</ul>
<h2>For study</h2>
<ul>
  <li>Make a study of a key event: its people, its causes and its stages.</li>
  <li>Keep the reading, as a PDF or EPUB, beside the entry it belongs to.</li>
  <li>Save a version before reorganizing, and go back if needed.</li>
</ul>
<p>Background for a lesson: <a href="/learn/synchronological-chart">the history of the synchronological chart</a>, from Priestley's 18th-century charts to Adams' 23-foot classroom chart.</p>
""", "Teaching and study")

use_page("/uses/family-history", f"Family history timeline (coming) · {APP}",
         f"Family history is coming to {APP} after launch: your family's people and generations on a timeline, beside the history they lived through.",
         "Family history <span class=\"tag\">Coming after launch</span>", "Family history is planned for after the first release. Here is what it's meant to do, so you know what's coming.",
         f"""
<h2>What it's meant to do</h2>
<ul>
  <li>Place your family's people and generations on a timeline: births, marriages, moves and deaths.</li>
  <li>Show the places they lived on the map.</li>
  <li>Put your family's story beside the history they lived through.</li>
</ul>
<div class="note">This is a plan, not a feature yet. Today you can already make a timeline of a life with the template for it.</div>
<p>Questions or wishes for it? Write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""", "Family history")

# ───────────── Learn ─────────────
GUIDES = [
    ("/learn/synchronological-chart", "What is a synchronological chart?", "The idea of reading histories side by side on one time scale, from Joseph Priestley's charts of the 1760s to Adams' 23-foot chart of 1871."),
    ("/learn/church-history-timeline", "How to make a church history timeline", "A step-by-step way to lay out popes, councils, emperors and the Fathers so the centuries stay readable."),
    ("/learn/who-lived-at-the-same-time", "How to show who lived at the same time", "Life spans as bars, the method Priestley used in 1765, and how to use it to see who could have met whom."),
    ("/learn/age-of-exploration-timeline", "A timeline of the Age of Exploration", "From Ceuta in 1415 to the first voyage around the world in 1522: the key dates, and how Portugal's and Spain's stories run side by side."),
    ("/learn/timeline-of-a-life", "How to make a timeline of a person's life", "Birth, offices, journeys, works and the history around them: a simple method for a biography, or for someone in your family."),
]
cards = "".join(f'<a class="card" href="{p}"><h3>{t}</h3><p>{d}</p></a>' for p, t, d in GUIDES)
urls.append(page("/learn", f"Learn · Guides to timelines and history · {APP}",
                 "Guides to reading and making history timelines: synchronological charts, church history timelines, and how to show who lived at the same time.",
                 f'<section class="page"><div class="wrap"><h1>Learn</h1><p class="lede">Short guides to reading and making timelines, with or without {APP}.</p><div class="cards">{cards}</div></div></section>',
                 current="/learn"))

def guide(path, title, desc, body_html, sources):
    t = next(g[1] for g in GUIDES if g[0] == path)
    cb, cld = crumbs(("/", "Home"), ("/learn", "Learn"), (None, t))
    src = "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in sources)
    others = "".join(f'<li><a href="{p}">{tt}</a></li>' for p, tt, _ in GUIDES if p != path)
    body = f"""<section class="page"><div class="wrap read"><article>{cb}<h1>{t}</h1>
<p class="small">Updated December 29, 2026 · Omar Arguelles</p>
{body_html}
<h2>Sources</h2><ul class="sources">{src}</ul>
<h2>More guides</h2><ul>{others}</ul>
</article></div></section>"""
    urls.append(page(path, title, desc, body, current="/learn", ld=[cld, article_ld(path, t, desc)], og_type="article"))

guide("/learn/synchronological-chart", f"What is a synchronological chart? Priestley, Adams and history side by side · {APP}",
      "A synchronological chart lays out several histories on one time scale so events of the same years line up. Its history, from Joseph Priestley's charts (1765, 1769) to Adams' 23-foot chart (1871).",
      f"""
<p class="lede">A synchronological chart puts several histories on one time scale, so that events from the same years line up. "Synchronological" just means "arranged by what happened at the same time."</p>
{fig(streams_svg(), "Illustration: two histories on one time scale, 300 to 480", wide=True)}
<h2>The problem it solves</h2>
<p>A book tells one story at a time. By the time you reach the history of a second kingdom, you have lost track of what the first was doing in the same years. A chart with both on one scale shows them at once, and the eye does the comparing.</p>
<h2>Priestley's charts: time drawn to scale</h2>
<p>In 1765 the English scientist and teacher Joseph Priestley published <em>A Chart of Biography</em>, which is often called the first modern timeline. It drew the lives of about 2,000 famous people as bars along a measured scale of years, so you could compare life spans at a glance. In 1769 his <em>New Chart of History</em> laid out the rise and fall of empires on a similar grid. The two charts were widely copied and went through more than twenty editions between them.</p>
<h2>Adams' chart: 6,000 years on one long sheet</h2>
<p>In 1871 Sebastian C. Adams, an educator and Presbyterian minister, published his <em>Synchronological Chart of Universal History</em>. It ran from the biblical creation, dated by the chronology of his day to 4004 BC, to his own time, folding out to about 23 feet and made for schoolrooms. Kingdoms flow as parallel streams along the years, with pictures of rulers and events placed at their dates. It is still reprinted today.</p>
<h2>Why it still works</h2>
<ul>
  <li><strong>Comparison without effort:</strong> one glance answers "what else was happening?"</li>
  <li><strong>Proportion:</strong> long and short reigns look long and short.</li>
  <li><strong>Memory:</strong> a date becomes a place on the page, next to its neighbours.</li>
</ul>
<h2>Making one today</h2>
<p>On paper, a synchronological chart is hard to change: one new stream means drawing everything again. In an app the streams can be added, reordered, opened or folded, and an entry can open into a study. That is how {APP}'s Story Streams work, and it can still print the result as a wall chart. See <a href="/features#story-streams">how it works</a>.</p>
""", [("The time charts of Joseph Priestley, University of Oregon", "https://pages.uoregon.edu/infographics/dev/timeline/pages/index.html"),
      ("Joseph Priestley created revolutionary “maps” of time, National Endowment for the Humanities", "https://www.neh.gov/article/joseph-priestley-created-revolutionary-maps-time"),
      ("Adams' Synchronological Chart, David Rumsey Historical Map Collection", "https://davidrumsey.com/luna/servlet/detail/RUMSEY~8~1~226099~5505934:Composite--Adams--Synchronological"),
      ("Adams Synchronological Chart or Map of History, Wikipedia", "https://en.wikipedia.org/wiki/Adams_Synchronological_Chart_or_Map_of_History")])

guide("/learn/church-history-timeline", f"How to make a church history timeline: popes, councils, emperors · {APP}",
      "A step-by-step way to build a church history timeline: choose the span, give the popes and emperors their own lines, mark the councils, add the Fathers' life dates, places and sources, and keep it readable.",
      f"""
<p class="lede">A church history timeline gets crowded fast: more than 260 popes, dozens of councils, emperors in two capitals, and the writers who shaped doctrine. The way to keep it readable is to give each line of history its own place on one time scale.</p>
<ol class="steps">
  <li><strong>Choose the span.</strong> Start with one age, for example the first great councils (300–500), before you take on twenty centuries.</li>
  <li><strong>Give each office its own line.</strong> The popes in one succession line, the emperors in another. In {APP} the empire can be a Story Stream of its own, and the gaps between holders show as vacancies.</li>
  <li><strong>Enter the anchors first.</strong> These are dates everyone agrees on, such as the councils of Nicaea (325), Constantinople (381), Ephesus (431) and Chalcedon (451). Make them key events, drawn across the whole chart, and fill in around them.</li>
  <li><strong>Add life dates to the writers.</strong> Ambrose (c. 339–397) and Augustine (354–430) overlapped, and seeing it changes how you read their letters. Write "c." when a date is approximate.</li>
  <li><strong>Put places on the map.</strong> Rome, Constantinople, Alexandria, Antioch and Jerusalem were the great sees of the age, and the councils met in cities you can show.</li>
  <li><strong>Note your sources.</strong> Dates for early popes differ between lists. Note which list or book you followed, so a reader can check it.</li>
  <li><strong>Study the big controversies.</strong> A study lays a controversy out in stages: who started it, who answered, and how it was settled.</li>
</ol>
{SHOT_STUDY}
<h2>Common mistakes</h2>
<ul>
  <li>Putting everything in one row, which turns the timeline into a long list.</li>
  <li>Mixing reign dates and life dates without saying which is which.</li>
  <li>Treating approximate early dates as exact.</li>
</ul>
<p>See also: <a href="/uses/church-history">{APP} for church history</a>.</p>
""", [("Adams' Synchronological Chart, a 19th-century chart that merged biblical and world history (David Rumsey Map Collection)", "https://davidrumsey.com/luna/servlet/detail/RUMSEY~8~1~226099~5505934:Composite--Adams--Synchronological")])

guide("/learn/who-lived-at-the-same-time", f"How to show who lived at the same time (contemporaries on a timeline) · {APP}",
      "Draw each life as a bar along the same scale of years, and contemporaries become visible at once. The method of Priestley's Chart of Biography (1765), and how to use it today.",
      f"""
<p class="lede">Did two people's lives overlap? Could they have met? The clearest answer is a picture: draw each life as a bar along the same scale of years, and the overlaps show themselves.</p>
<h2>The idea, from 1765</h2>
<p>Joseph Priestley's <em>Chart of Biography</em> did exactly this for about 2,000 people across three thousand years. Each life is a line from birth to death, and people are grouped by what they were known for, such as statesmen, poets or philosophers. Anyone looking at it could see which thinkers were contemporaries.</p>
<h2>How to do it</h2>
<ol class="steps">
  <li><strong>Collect birth and death years</strong>, marking uncertain ones with "c."</li>
  <li><strong>Put everyone on one shared scale of years.</strong> The comparison only works if the scale is the same for all.</li>
  <li><strong>Group the lives</strong> by role, region or tradition.</li>
  <li><strong>Look along one year:</strong> any year line that crosses two bars marks a time both people were alive.</li>
</ol>
<h2>An example</h2>
<p>Ambrose of Milan (c. 339–397) and Augustine (354–430) were alive together for over 40 years, and Augustine was baptized by Ambrose in 387. Jerome (c. 347–420) overlaps both. On a chart, three bars together make the friendships and rivalries of a generation easy to see.</p>
<h2>In {APP}</h2>
<p>Each person's entry holds their life and their offices. Their bars sit on one time scale, and labels group them by role, region or tradition. See <a href="/features#story-streams">the chart</a>.</p>
""", [("A Chart of Biography, about Priestley's 1765 chart (History of Information)", "https://historyofinformation.com/detail.php?entryid=2932"),
      ("Priestley's Chart of Biography, University of Oregon", "https://pages.uoregon.edu/infographics/dev/timelineV2/pages/chartofBiography.html")])

guide("/learn/age-of-exploration-timeline", f"Age of Exploration timeline: key dates from 1415 to 1522 · {APP}",
      "A timeline of the Age of Exploration: Ceuta (1415), Dias at the Cape (1488), Columbus (1492), Tordesillas (1494), da Gama in India (1498), Cabral in Brazil (1500) and the Magellan–Elcano voyage (1519–1522).",
      f"""
<p class="lede">In just over a century, sailors from Portugal and Spain reached Africa's southern tip, the Americas, India and the far side of the world. The story is easiest to follow with the two kingdoms side by side, on one time scale.</p>
{SHOT_CHART}
<h2>The key dates</h2>
<table>
  <thead><tr><th>Year</th><th>Event</th></tr></thead>
  <tbody>
    <tr><td>1394–1460</td><td>Prince Henry the Navigator, who sponsored the early Portuguese voyages along Africa.</td></tr>
    <tr><td>1415</td><td>Portugal captures Ceuta, in North Africa, and begins its push south along the coast.</td></tr>
    <tr><td>1488</td><td>Bartolomeu Dias rounds the Cape of Good Hope.</td></tr>
    <tr><td>1492</td><td>Columbus sails from Palos for Spain in August, and reaches the Caribbean in October.</td></tr>
    <tr><td>1494</td><td>The Treaty of Tordesillas divides the newly found lands between Spain and Portugal.</td></tr>
    <tr><td>1498</td><td>Vasco da Gama reaches Calicut, in India, by sea around Africa.</td></tr>
    <tr><td>1500</td><td>Pedro Álvares Cabral reaches Brazil in April.</td></tr>
    <tr><td>1507</td><td>Waldseemüller's world map names the new continent "America".</td></tr>
    <tr><td>1519–1522</td><td>The Magellan–Elcano expedition sails around the world. Magellan is killed at Mactan in 1521; the <em>Victoria</em> returns to Spain in September 1522.</td></tr>
  </tbody>
</table>
<h2>Why side by side helps</h2>
<p>Read as two separate stories, Portugal's route around Africa and Spain's route west seem unrelated. On one time scale you see the race: Dias reaches the Cape four years before Columbus sails, Tordesillas comes two years after Columbus, and da Gama reaches India six years after him. The kings and queens in each lane show who sent whom.</p>
<h2>Making your own</h2>
<ol class="steps">
  <li><strong>Give each kingdom its own line</strong> of rulers: the Kings of Portugal, the Monarchs of Spain.</li>
  <li><strong>Put the explorers in a lane</strong>, so their careers line up with the kings who sent them.</li>
  <li><strong>Add each voyage as an entry</strong> with its places in order, and play it on the map.</li>
  <li><strong>Mark the treaties as key events</strong>, drawn across the whole chart.</li>
</ol>
<p>{APP} comes with this timeline as an example: open it from Home and you get a copy of your own to explore and change.</p>
""", [("Age of Discovery, Wikipedia", "https://en.wikipedia.org/wiki/Age_of_Discovery"),
      ("Treaty of Tordesillas, Wikipedia", "https://en.wikipedia.org/wiki/Treaty_of_Tordesillas"),
      ("Magellan expedition, Wikipedia", "https://en.wikipedia.org/wiki/Magellan_expedition")])

guide("/learn/timeline-of-a-life", f"How to make a timeline of a person's life (a biography timeline) · {APP}",
      "A simple method for a timeline of one person's life: their dates, the offices they held, their journeys and works, the people around them, and the history of their time.",
      f"""
<p class="lede">A life is easier to understand as a picture than as a list of dates. A timeline shows how long each part of it lasted, what overlapped, and what was happening in the world around it.</p>
<h2>What to put in</h2>
<ul>
  <li><strong>The life itself:</strong> birth and death, with "c." where a date is uncertain.</li>
  <li><strong>Offices and roles:</strong> the years someone was a bishop, a king, a teacher or a director.</li>
  <li><strong>Moments inside the life:</strong> a book written, a journey begun, a marriage. In {APP} these are milestones inside the person's entry.</li>
  <li><strong>Places:</strong> where they were born, lived and travelled, in order, so the journey can be played on the map.</li>
  <li><strong>People around them:</strong> teachers, students, rivals and patrons, each linked with their role.</li>
  <li><strong>Sources:</strong> where each date comes from.</li>
</ul>
<h2>Then add the world around it</h2>
<p>A life makes sense against its time. Add a few key events of the age, such as a war, a council or an invention, and the periods it falls in. Seeing that Augustine wrote <em>The City of God</em> after the sack of Rome in 410 says more than either date alone.</p>
<h2>In {APP}</h2>
<p>New Timeline offers a template for a life. Each person's entry holds their life, their offices and their milestones, and a study can gather the people around them. For your own family, see what's planned for <a href="/uses/family-history">family history</a>.</p>
""", [("Joseph Priestley's Chart of Biography, an early timeline of lives (University of Oregon)", "https://pages.uoregon.edu/infographics/dev/timelineV2/pages/chartofBiography.html")])

# ───────────── About (Omar's own words, December 29, 2026) ─────────────
about = f"""
<section class="page"><div class="wrap read">
  <h1>About {APP}</h1>
  <p class="lede">{APP} is a timeline tool for studying and understanding history.</p>
  <p>See what was happening in different places at the same moment. {APP}'s synchronological view sets parallel histories side by side, so connections that are easy to miss in a book become visible.</p>
  <div style="margin:22px 0">{fig(streams_svg(), "Illustration: Christianity and Rome, side by side from 300 to 480", wide=True)}</div>
  <p>Every entry can hold the full story: detailed text, photos, videos, books, PDFs, and links to related entries. When you want to go deeper, optional <a href="/features#studies">studies</a> add visual detail for research and analysis.</p>
  <p>{APP} is made for history enthusiasts, students, academics, and researchers. It also suits other work that depends on chronology, from organizing the events and documents of a legal case to keeping a screenplay's story straight.</p>
  <h2>Who makes it</h2>
  <p>{APP} is made by one person, Omar Arguelles. Write to <a href="mailto:{EMAIL}">{EMAIL}</a> with questions, problems or ideas, in English or Spanish.</p>
  <p><a href="/features">See the features</a> · <a href="/learn">Read the guides</a></p>
</div></section>
"""
urls.append(page("/about", f"About · {APP}, a timeline tool for studying and understanding history",
                 f"{APP} is a timeline tool for studying and understanding history: parallel histories side by side, entries that hold the full story, and studies for research. Made for history enthusiasts, students, academics and researchers.",
                 about, ld=[SOFTWARE]))

# ───────────── Support ─────────────
support = f"""
<section class="page"><div class="wrap read">
  <h1>Support</h1>
  <p class="lede">A question, a problem or an idea? Write to me. I'm the person who makes {APP}.</p>
  <div class="contact">
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    <p class="small" style="margin:6px 0 0">Please tell me which version you have and what you were doing when it happened. I usually answer within a few days, in English or Spanish.</p>
  </div>
  <p>{APP} has its own guide: press <strong>?</strong> at the top of the window, or open <strong>Learn {APP}</strong> for short tours.</p>
  <h2>Common questions</h2>
  <details><summary>Where are my timelines kept?</summary><p>Each timeline is a <code>.tmln</code> file, kept wherever you chose, like any document. File › Open Recent shows the ones you used last, and Home shows them too.</p></details>
  <details><summary>Do I need to save?</summary><p>No. A timeline is saved as you work. The line under the chart says when it was last saved.</p></details>
  <details><summary>How do I back up a timeline?</summary><p>Copy the <code>.tmln</code> file like any other document; Time Machine backs it up too. Inside {APP}, save a version before a big change and you can go back to it.</p></details>
  <details><summary>Can I use the same timeline on two Macs?</summary><p>Yes. Keep it in iCloud Drive and open it on either. If it was changed on both, {APP} asks which to keep.</p></details>
  <details><summary>How do I share a timeline?</summary><p>File › Share a Copy makes one file of the whole timeline. File › Share Entries sends just some entries. You choose what to leave out. The other person needs {APP} to open them.</p></details>
  <details><summary>Does it work without the internet?</summary><p>Yes. Timelines, books, PDFs and reading aloud work offline. Maps need a connection, unless you keep an area for offline use first, and so do place searches and online lookups.</p></details>
  <details><summary>How do I turn on satellite pictures?</summary><p>Satellite pictures come from Esri and need your own ArcGIS key, made in an Esri developer account and pasted into {APP}'s map settings. The key stays on your Mac and is never saved inside a timeline.</p></details>
  <details><summary>What are the natural voices?</summary><p>Ten optional reading voices, five female and five male, that read English and Spanish. They are a one-time download of about 400 MB, then they run on your Mac, and they need macOS 13 or later. Without them, {APP} reads with your Mac's own voices.</p></details>
  <details><summary>What do I need to run {APP}?</summary><p>A Mac with macOS 11 Big Sur or later. An iPad version is planned.</p></details>
</div></section>
"""
urls.append(page("/support", f"Support · {APP}", f"Help with {APP}: contact, saving and backups, two Macs, sharing, offline use, satellite maps and reading voices.", support, current="/support"))

# Privacy: its text lives in privacy-body.html beside this script
pbody = (HERE / "privacy-body.html").read_text()
urls.append(page("/privacy", f"Privacy Policy · {APP}", f"{APP} collects no personal data. Timelines stay on your Mac. Every service the app contacts, and what it sends, is listed here.",
                 f'<section class="page">{pbody}</section>'))

page("/404", f"Not found · {APP}", "This page isn't here.",
     '<section class="page"><div class="wrap read"><h1>This page isn\'t here.</h1><p class="lede">Try the <a href="/">home page</a>, <a href="/features">features</a> or <a href="/learn">guides</a>.</p></div></section>')

sm = "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls)
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print(len(urls), "pages")
