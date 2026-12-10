"""Static page generator: renders index.html (EN) and ja/index.html (JA).

Usage: python3 build/render.py
Design: fixed sidebar + scrolling content ("control room" layout).
"""
from __future__ import annotations

import json
import sys
from datetime import date
from html import escape as _esc
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).parent))
from content_en import EN, SHARED_LINKS  # noqa: E402
from content_ja import JA  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
Dict = dict[str, Any]

FONTS = (
    "https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700"
    "&family=JetBrains+Mono:wght@400;500&family=Noto+Sans+JP:wght@400;500;700&display=swap"
)
# Dark is the design's home theme; a saved choice or a light system preference wins.
THEME_BOOT = (
    "(function(){var s=null;try{s=localStorage.getItem('theme')}catch(e){}"
    "var d=s?s==='dark':!matchMedia('(prefers-color-scheme: light)').matches;"
    "document.documentElement.dataset.theme=d?'dark':'light'})();"
)
THEME_ICON = ('<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.8" '
              'stroke-linecap="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>')
SITE = "https://tanvirhaquesagor.github.io/"
OG_IMAGE = SITE + "assets/img/og-card.jpg"
SEO = {
    "en": {"locale": "en_US", "url": SITE, "job": "Full-stack Software Engineer and Team Lead",
           "alt": "Tanvir Haque Sagor — full-stack software engineer in Tokyo"},
    "ja": {"locale": "ja_JP", "url": SITE + "ja/", "job": "フルスタックエンジニア / チームリーダー",
           "alt": "Tanvir Haque Sagor（タンビール ホク シャゴル）— 東京のフルスタックエンジニア"},
}
SOCIALS = (("LinkedIn", "linkedin"), ("GitHub", "github"), ("Twitter", "twitter"),
           ("Facebook", "facebook"), ("Instagram", "instagram"))


def e(value: Any) -> str:
    return _esc(str(value), quote=True)


def tags(items: list[str]) -> str:
    return "".join(f"<li>{e(t)}</li>" for t in items)


def person_ld(c: Dict) -> str:
    seo = SEO[c["lang"]]
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Person", "@id": SITE + "#person", "name": "Tanvir Haque Sagor",
             "alternateName": ["Tanvir Haque", "タンビール ホク シャゴル"],
             "url": SITE, "image": SITE + "assets/img/portrait.jpg", "jobTitle": seo["job"],
             "description": c["desc"],
             "worksFor": {"@type": "Organization", "name": "Sustainable Lab Inc.", "url": "https://suslab.net/"},
             "address": {"@type": "PostalAddress", "addressLocality": "Tokyo", "addressCountry": "JP"},
             "nationality": {"@type": "Country", "name": "Bangladesh"},
             "alumniOf": {"@type": "CollegeOrUniversity", "name": "Patuakhali Science and Technology University"},
             "knowsLanguage": ["bn", "en", "ja"],
             "knowsAbout": ["Laravel", "PHP", "Vue.js", "AWS", "Terraform", "C++", "Embedded systems",
                            "ASP.NET", "Android", "AI-assisted software development"],
             "sameAs": [SHARED_LINKS[k] for _, k in SOCIALS]},
            {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "Tanvir Haque Sagor",
             "inLanguage": ["en", "ja"], "publisher": {"@id": SITE + "#person"}},
        ],
    }
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def head(c: Dict) -> str:
    r, seo = c["root"], SEO[c["lang"]]
    other = SEO["ja" if c["lang"] == "en" else "en"]
    return f"""<!DOCTYPE html>
<html lang="{c['lang']}" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(c['title'])}</title>
  <meta name="description" content="{e(c['desc'])}">
  <meta name="author" content="Tanvir Haque Sagor">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#0b0d10">
  <link rel="canonical" href="{seo['url']}">
  <link rel="alternate" hreflang="en" href="{SEO['en']['url']}">
  <link rel="alternate" hreflang="ja" href="{SEO['ja']['url']}">
  <link rel="alternate" hreflang="x-default" href="{SEO['en']['url']}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Tanvir Haque Sagor">
  <meta property="og:title" content="{e(c['title'])}">
  <meta property="og:description" content="{e(c['desc'])}">
  <meta property="og:url" content="{seo['url']}">
  <meta property="og:locale" content="{seo['locale']}">
  <meta property="og:locale:alternate" content="{other['locale']}">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(seo['alt'])}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(c['title'])}">
  <meta name="twitter:description" content="{e(c['desc'])}">
  <meta name="twitter:image" content="{OG_IMAGE}">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230b0d10'/%3E%3Cpath d='M16 20h32M32 20v28' stroke='%23c6ff3d' stroke-width='8' stroke-linecap='square' fill='none'/%3E%3C/svg%3E">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONTS}" rel="stylesheet">
  <link rel="stylesheet" href="{r}css/style.css">
  <script type="application/ld+json">{person_ld(c)}</script>
  <script>{THEME_BOOT}</script>
</head>"""


def sidebar(c: Dict) -> str:
    u, h = c["ui"], c["hero"]
    links = "".join(
        f'<a href="#{i}"><span class="n">{n:02d}</span>{e(t)}</a>' for n, (i, t) in enumerate(c["nav"], 1))
    soc = "".join(
        f'<a href="{e(SHARED_LINKS[k])}" target="_blank" rel="noopener" aria-label="{n}">{n[:2]}</a>' for n, k in SOCIALS)
    return f"""
  <aside class="side" id="side">
    <a class="brand" href="#top" aria-label="{e(u['home'])}"><span class="mark" aria-hidden="true">T</span><span class="brand-text"><strong>Tanvir Haque Sagor</strong><small>{e(h['role'])}</small></span></a>
    <nav class="nav" id="nav" aria-label="{e(u['nav_label'])}">{links}</nav>
    <div class="side-foot">
      <div class="tools">
        <a class="pill lang-switch" href="{c['alt_url']}" hreflang="{c['alt_lang']}" lang="{c['alt_lang']}" aria-label="{e(u['lang_switch'])}">{e(c['alt_label'])}</a>
        <button class="pill icon" id="theme-toggle" type="button" aria-label="{e(u['theme'])}">{THEME_ICON}</button>
      </div>
      <div class="soc">{soc}</div>
    </div>
  </aside>"""


def topbar(c: Dict) -> str:
    u = c["ui"]
    return f"""
    <header class="topbar" id="top">
      <a class="brand-sm" href="#top"><span class="mark" aria-hidden="true">T</span>Tanvir</a>
      <button class="pill icon menu-btn" id="menu-btn" type="button" aria-label="{e(u['menu_open'])}" aria-expanded="false" aria-controls="side" data-open="{e(u['menu_open'])}" data-close="{e(u['menu_close'])}"><span></span><span></span></button>
    </header>"""


def hero(c: Dict) -> str:
    h = c["hero"]
    name = "<br>".join(h["name"])  # trusted markup (<em>) from content files
    stats = "".join(f'<li><strong>{e(n)}</strong><span>{e(l)}</span></li>' for n, l in h["stats"])
    return f"""
      <section class="hero" aria-labelledby="hero-title">
        <div class="hero-grid">
          <div class="hero-copy">
            <p class="status"><span class="dot" aria-hidden="true"></span>{e(h['eyebrow'])}</p>
            <h1 id="hero-title">{name}</h1>
            <p class="lede">{e(h['lede'])}</p>
            <div class="cta">
              <a class="btn primary" href="#projects">{e(h['cta1'])} <span aria-hidden="true">→</span></a>
              <a class="btn" href="#contact">{e(h['cta2'])}</a>
            </div>
          </div>
          <figure class="portrait">
            <span class="corner tl" aria-hidden="true"></span><span class="corner br" aria-hidden="true"></span>
            <img src="{c['root']}assets/img/portrait.jpg" width="864" height="1152" alt="{e(h['alt'])}" fetchpriority="high">
            <figcaption><span>{e(h['cap'][0])}</span><span>{e(h['cap'][1])}</span></figcaption>
          </figure>
        </div>
        <ul class="stats">{stats}</ul>
      </section>"""


def section(c: Dict, sid: str, title: str, body: str, cls: str = "") -> str:
    idx = [i for i, _ in c["nav"]].index(sid) + 1
    return f"""
      <section class="block {cls}" id="{sid}" aria-labelledby="{sid}-title">
        <header class="block-head reveal"><span class="idx">{idx:02d}</span><h2 id="{sid}-title">{e(title)}</h2></header>{body}
      </section>"""


def about(c: Dict) -> str:
    a = c["about"]
    paras = "".join(f"<p>{e(t)}</p>" for t in a["text"])
    facts = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in a["facts"])
    body = f"""
        <div class="about-grid">
          <div class="reveal"><p class="big">{a['big']}</p><div class="prose">{paras}</div></div>
          <dl class="facts reveal">{facts}</dl>
        </div>"""
    return section(c, "about", a["h"], body)


def experience(c: Dict) -> str:
    x, rows = c["experience"], []
    for i, (start, end, co, place, role, desc, stack) in enumerate(x["items"]):
        now = "is-now" if i == 0 else ""
        rows.append(f"""
          <li class="xp {now} reveal">
            <span class="xp-dot" aria-hidden="true"></span>
            <p class="xp-when"><time>{e(start)}</time> → <time>{e(end)}</time></p>
            <h3>{e(co)}</h3>
            <p class="xp-role">{e(role)}<span> / {e(place)}</span></p>
            <p class="xp-desc">{e(desc)}</p>
            <ul class="tags">{tags(stack)}</ul>
          </li>""")
    return section(c, "experience", x["h"], f'\n        <ol class="xp-list">{"".join(rows)}\n        </ol>')


def cards_html(c: Dict, items: list[Dict], featured: bool) -> str:
    u, cards = c["ui"], []
    for i, it in enumerate(items, 1):
        links = "".join(
            f'<a class="pill" href="{e(url)}" target="_blank" rel="noopener">{e(label)} ↗</a>' for label, url in it["links"])
        links_html = f'<p class="p-links">{links}</p>' if links else ""
        feat = " feature" if featured and i == 1 else ""
        team = f"<span>{e(u['team_of'])} {it['team']}</span>" if it.get("team") else ""
        cards.append(f"""
          <li class="pcard{feat} reveal">
            <span class="p-num" aria-hidden="true">{i:02d}</span>
            <p class="p-meta"><span>{e(it['p'])}</span>{team}</p>
            <h3>{e(it['t'])}</h3>
            <p class="p-kind">{e(it['k'])}</p>
            <p class="p-desc">{e(it['d'])}</p>
            <ul class="tags">{tags(it['s'])}</ul>{links_html}
          </li>""")
    return f'\n        <ul class="pgrid">{"".join(cards)}\n        </ul>'


def projects(c: Dict) -> str:
    p = c["projects"]
    return section(c, "projects", p["h"], cards_html(c, p["items"], True))


def personal(c: Dict) -> str:
    p = c["personal"]
    note = f'\n        <p class="sec-note reveal">{e(p["note"])}</p>'
    return section(c, "personal", p["h"], note + cards_html(c, p["items"], False))


def ai(c: Dict) -> str:
    a = c["ai"]
    prose = "".join(f"<p>{e(t)}</p>" for t in a["text"])
    flow = "".join(
        f'<li class="step reveal"><span class="step-n" aria-hidden="true">{n:02d}</span><h4>{e(t)}</h4><p>{e(d)}</p></li>'
        for n, (t, d) in enumerate(a["flow"], 1))
    princ = "".join(
        f'<article class="panel reveal"><h4>{e(t)}</h4><p>{e(d)}</p></article>' for t, d in a["principles"])
    helps = "".join(f"<li>{e(t)}</li>" for t in a["helps"])
    body = f"""
        <div class="ai-intro reveal"><p class="big">{a['big']}</p><div class="prose">{prose}</div></div>
        <h3 class="sub reveal">{e(a['flow_h'])}</h3>
        <ol class="flow">{flow}</ol>
        <h3 class="sub reveal">{e(a['pr_h'])}</h3>
        <div class="principles">{princ}</div>
        <h3 class="sub reveal">{e(a['helps_h'])}</h3>
        <ul class="chips reveal">{helps}</ul>
        <div class="callout reveal">
          <p class="proof">{e(a['proof'])}</p>
          <p class="ask">{e(a['cta'])}</p>
          <a class="btn primary" href="#contact">{e(a['cta_label'])} <span aria-hidden="true">→</span></a>
        </div>"""
    return section(c, "ai", a["h"], body)


def skills(c: Dict) -> str:
    s, u, cols = c["skills"], c["ui"], []
    for name, note, items in s["groups"]:
        chips = "".join(f'<li class="{"lead" if lead else ""}">{e(t)}</li>' for t, lead in items)
        cols.append(f'\n          <article class="panel reveal"><h3>{e(name)}</h3><p class="note">{e(note)}</p><ul class="chips">{chips}</ul></article>')
    legend = f'<p class="legend"><i aria-hidden="true"></i>{e(u["lead_note"])}</p>'
    return section(c, "skills", s["h"], f'\n        <div class="panels">{"".join(cols)}\n        </div>\n        {legend}')


def background(c: Dict) -> str:
    b = c["background"]
    edu = "".join(f"<li><strong>{e(d)}</strong><span>{e(s)}</span><em>{e(w)}</em></li>" for d, s, w in b["edu"])
    langs = "".join(f"<li><strong>{e(n)}</strong><span>{e(v)}</span></li>" for n, v in b["langs"])
    train = "".join(f"<li><time>{e(y)}</time><span>{e(t)}</span></li>" for y, t in b["train"])
    body = f"""
        <div class="bg-grid">
          <article class="panel reveal"><h3>{e(b['edu_h'])}</h3><ul class="plain">{edu}</ul></article>
          <article class="panel reveal"><h3>{e(b['lang_h'])}</h3><ul class="plain">{langs}</ul></article>
          <article class="panel wide reveal"><h3>{e(b['train_h'])}</h3><ul class="train">{train}</ul></article>
          <article class="panel wide award reveal"><h3>{e(b['ach_h'])}</h3><p>{e(b['ach'])}</p></article>
        </div>"""
    return section(c, "background", b["h"], body)


def contact(c: Dict) -> str:
    k, mail = c["contact"], SHARED_LINKS["email"]
    pills = "".join(
        f'<li><a class="pill" href="{e(SHARED_LINKS[key])}" rel="noopener" target="_blank">{n} ↗</a></li>' for n, key in SOCIALS)
    body = f"""
        <div class="contact-body reveal">
          <p class="contact-lede">{k['lede']}</p>
          <a class="mail" href="mailto:{e(mail)}"><span>{e(mail)}</span><b aria-hidden="true">↗</b></a>
          <ul class="pills" aria-label="{e(k['aria'])}">{pills}</ul>
        </div>"""
    return section(c, "contact", k["h"], body, "contact")


def footer(c: Dict) -> str:
    return f"""
    <footer class="foot">
      <p>© <span id="year">2026</span> {e(c['footer'])}</p>
      <a href="#top">{e(c['ui']['back_top'])}</a>
    </footer>
  </div>
  </div>
  <script src="{c['root']}js/main.js"></script>
</body>
</html>
"""


def render(c: Dict) -> str:
    skip = f'<a class="skip" href="#main">{e(c["ui"]["skip"])}</a>'
    main = "".join([hero(c), about(c), experience(c), projects(c), personal(c), ai(c),
                    skills(c), background(c), contact(c)])
    return "\n".join([
        head(c), "<body>", "  " + skip, '  <div class="shell">', sidebar(c),
        '  <div class="content">', topbar(c), '    <main id="main">', main, "    </main>", footer(c)])


def sitemap() -> str:
    today = date.today().isoformat()
    alts = "".join(
        f'\n    <xhtml:link rel="alternate" hreflang="{code}" href="{SEO[code]["url"]}"/>' for code in ("en", "ja"))
    alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SEO["en"]["url"]}"/>'
    urls = "".join(
        f"\n  <url>\n    <loc>{SEO[code]['url']}</loc>\n    <lastmod>{today}</lastmod>"
        f"\n    <changefreq>monthly</changefreq>\n    <priority>{'1.0' if code == 'en' else '0.9'}</priority>{alts}\n  </url>"
        for code in ("en", "ja"))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
            f"{urls}\n</urlset>\n")


def main() -> None:
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    for content in (EN, JA):
        out = ROOT / content["out"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(content), encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
