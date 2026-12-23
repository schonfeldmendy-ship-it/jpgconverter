"""Translated pages for jpgconverter.app: one converter page, one HEIC guide and the Windows-app page per language.

Each language lives in build/i18n/<lang>.py as a dict D (site text, converter text, the three pages and the
Microsoft Store listing). English pages stay where they are; every translated page points to its English twin and to
the other languages with hreflang, so search engines show each visitor the right language. Nothing redirects."""
import json, os, re, html, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["ja", "es", "de", "fr", "zh_hans", "zh_hant", "pt_br", "it", "ko", "nl", "pl", "tr"]
LANGS = [importlib.import_module("i18n." + m).D for m in ORDER]

# kind -> (English slug, translated slug)
KINDS = {"home": ("heic-to-jpg", ""), "guide": ("open-heic-files-on-windows", "open-heic-files-on-windows"), "app": ("windows-app", "windows-app")}
EN_SLUG_TO_KIND = {v[0]: k for k, v in KINDS.items()}
ALL_CODES = ["en"] + [d["hreflang"] for d in LANGS]
LANG_NAMES = {"en": "English", **{d["hreflang"]: d["name"] for d in LANGS}}


def esc(s):
    return html.escape(s, quote=True)


def loc_path(d, kind):
    slug = KINDS[kind][1]
    return f"/{d['path']}/" + slug


def en_path(kind):
    return "/" + KINDS[kind][0]


def alternates(site, kind):
    """(hreflang, absolute URL) for every language version of a page kind, plus x-default (English)."""
    out = [("en", site + en_path(kind))]
    out += [(d["hreflang"], site + loc_path(d, kind)) for d in LANGS]
    out.append(("x-default", site + en_path(kind)))
    return out


def hreflang_links(site, kind):
    return "".join(f'<link rel="alternate" hreflang="{h}" href="{u}">\n' for h, u in alternates(site, kind))


def lang_switch(site, kind, current):
    """Footer list of languages. kind=None links to each language's converter page."""
    items = []
    for code in ALL_CODES:
        if kind is None:
            href = "/heic-to-jpg" if code == "en" else loc_path(next(d for d in LANGS if d["hreflang"] == code), "home")
        else:
            href = en_path(kind) if code == "en" else loc_path(next(d for d in LANGS if d["hreflang"] == code), kind)
        cur = ' aria-current="true"' if code == current else ""
        items.append(f'<a href="{href}" hreflang="{code}" lang="{code}"{cur}>{esc(LANG_NAMES[code])}</a>')
    return '<nav class="langs" aria-label="Languages">' + "".join(items) + "</nav>"


class Site:
    """The bits of gen.py this module needs (passed in to avoid a circular import)."""
    def __init__(self, **kw):
        self.__dict__.update(kw)


def build_all(S):
    """Writes every translated page and returns (sitemap entries, llms lines, md texts)."""
    entries, llms, mds = [], [], []
    for d in LANGS:
        os.makedirs(os.path.join(S.OUT, d["path"]), exist_ok=True)
        for kind in ("home", "guide", "app"):
            html_text = page(S, d, kind)
            name = KINDS[kind][1] or "index"
            with open(os.path.join(S.OUT, d["path"], name + ".html"), "w") as f:
                f.write(S.no_obfuscate(html_text))
            md_text = page_md(S, d, kind)
            with open(os.path.join(S.OUT, d["path"], name + ".md"), "w") as f:
                f.write(md_text)
            mds.append(md_text)
            entries.append((S.SITE + loc_path(d, kind), kind))
        p = d["home"]
        llms.append(f"- [{d['name']}: {p['h1']}]({S.SITE}/{d['path']}/index.md) · "
                    f"[{d['guide']['h1']}]({S.SITE}/{d['path']}/open-heic-files-on-windows.md) · "
                    f"[{d['app']['h1']}]({S.SITE}/{d['path']}/windows-app.md)")
    return entries, llms, mds


# ───────────────────────────── page parts ─────────────────────────────

def js_text(d):
    t = dict(d["js"])
    t["appPath"] = f"/{d['path']}/windows-app"
    return "<script>window.JC_T=" + json.dumps(t, ensure_ascii=False).replace("</", "<\\/") + ";</script>\n"


def _width(t):
    """Rough display width: CJK characters take about two Latin characters of space in a search result."""
    import unicodedata
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in t)

def seo_title(t):
    """Search-result title: keyword first, brand last, and no site-name suffix when it would push the title
    past about 60 characters (Google shows the site name on its own line anyway)."""
    import re as _re
    m = _re.match(r"^Offline Photo Converter\s*(?:—|–|:)\s*(.+?)(\s*\|\s*jpgconverter\.app)?$", t)
    if m:
        rest = m.group(1)
        t = rest[:1].upper() + rest[1:] + " – Offline Photo Converter" + (m.group(2) or "")
    if t.endswith(" | jpgconverter.app") and _width(t) > 62:
        t = t[: -len(" | jpgconverter.app")]
    return t

def head(S, d, kind, p):
    u = S.SITE + loc_path(d, kind)
    md_url = u + ("index.md" if kind == "home" else ".md")
    og_type = "article" if kind == "guide" else "website"
    others = "".join(f'<meta property="og:locale:alternate" content="{x["og"]}">' for x in LANGS if x is not d)
    return f'''<!DOCTYPE html>
<html lang="{d["hreflang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(seo_title(p["title"]))}</title>
<meta name="description" content="{esc(p["desc"])}">
<link rel="canonical" href="{u}">
{hreflang_links(S.SITE, kind)}<link rel="alternate" type="text/markdown" href="{md_url}" title="Markdown">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="jpgconverter.app">
<meta property="og:locale" content="{d["og"]}"><meta property="og:locale:alternate" content="en_US">{others}
<meta property="og:title" content="{esc(seo_title(p["title"]))}">
<meta property="og:description" content="{esc(p["desc"])}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{S.SITE}/img/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#4b67ff">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/img/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/assets/style.css?v=3">
<script type="application/ld+json">{jsonld(S, d, kind, p)}</script>
{js_text(d)}<script src="/assets/t.js?v=4" defer></script>
</head>
<body>
'''


def jsonld(S, d, kind, p):
    u = S.SITE + loc_path(d, kind)
    lang = d["hreflang"]
    g = []
    if kind == "home":
        g.append({"@type": "WebApplication", "name": p["h1"], "url": u, "description": p["desc"], "inLanguage": lang,
                  "applicationCategory": "MultimediaApplication", "operatingSystem": "Any (web browser)",
                  "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                  "publisher": S.ORG, "image": S.SITE + "/img/og.jpg"})
    elif kind == "guide":
        g.append({"@type": "Article", "headline": p["h1"], "description": p["desc"], "url": u, "inLanguage": lang,
                  "datePublished": "2026-12-14", "dateModified": "2026-12-14", "image": S.SITE + "/img/og.jpg",
                  "author": S.ORG, "publisher": S.ORG, "mainEntityOfPage": u})
    else:
        g.append({"@type": "SoftwareApplication", "name": "Offline Photo Converter", "url": u, "description": p["desc"],
                  "inLanguage": ALL_CODES, "applicationCategory": "MultimediaApplication",
                  "operatingSystem": "Windows 10 (1809 or later), Windows 11", "softwareVersion": S.VERSION,
                  "downloadUrl": S.STORE, "installUrl": S.STORE, "image": S.SITE + f"/img/app-{d['path']}.jpg", "publisher": S.ORG,
                  "offers": [{"@type": "Offer", "name": "Free (first 20 photos)", "price": "0", "priceCurrency": "USD"},
                             {"@type": "Offer", "name": "Unlimited (one-time)", "price": "9.99", "priceCurrency": "USD"}]})
    if p.get("faq"):
        g.append({"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", S.md(a)).strip()}}
            for q, a in p["faq"]]})
    if kind != "home":
        g.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": d["ui"]["home_crumb"], "item": S.SITE + loc_path(d, "home")},
            {"@type": "ListItem", "position": 2, "name": p["h1"], "item": u}]})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def header(d):
    u = d["ui"]
    home = loc_path(d, "home")
    return f'''<header class="top"><div class="wrap">
<a class="logo" href="{home}" aria-label="jpgconverter.app"><i>JPG</i><b>jpg<span>converter.app</span></b></a>
<nav class="nav" aria-label="Main"><a href="{home}">{esc(u["nav_home"])}</a><a class="hide-m" href="{loc_path(d, "guide")}">{esc(u["nav_guide"])}</a><a class="nav-app" href="{loc_path(d, "app")}">{esc(u["nav_app"])}</a></nav>
</div></header>'''


def footer(S, d, kind):
    u = d["ui"]
    return f'''<footer><div class="wrap">
<div class="cols">
<div><h4>{esc(u["f_tools"])}</h4><a href="{loc_path(d, "home")}">{esc(u["nav_home"])}</a></div>
<div><h4>{esc(u["f_guides"])}</h4><a href="{loc_path(d, "guide")}">{esc(d["guide"]["h1"])}</a></div>
<div><h4>{esc(u["f_company"])}</h4><a href="{loc_path(d, "app")}">{esc(u["nav_app"])}</a><a href="/about">{esc(u["f_about"])}</a><a href="/privacy">{esc(u["f_privacy"])}</a><a href="/llms.txt">{esc(u["f_llms"])}</a><a href="mailto:mendy@alchemforge.com">{esc(u["f_contact"])}</a></div>
<div><h4>{esc(u["f_langs"])}</h4>{lang_switch(S.SITE, kind, d["hreflang"])}</div>
</div>
<p class="fine">{u["f_fine"]}</p>
</div></footer>'''


def app_cta(S, d, kind="section"):
    u = d["ui"]
    store = f'<a class="btn primary" href="{S.STORE_GO}" rel="noopener" target="_blank">{esc(u["store_btn"])}</a>'
    if kind == "upsell":
        return f'<div class="acts" data-app>{store}<a class="btn white" href="{loc_path(d, "app")}">{esc(u["see_app"])}</a></div>'
    if kind == "hero":
        return (f'<div class="acts" data-app style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:22px">'
                f'<a class="btn white" href="{S.STORE_GO}" rel="noopener" target="_blank">{esc(u["store_btn"])}</a>'
                f'<a class="btn dark" href="{S.EXE}">{esc(u["direct_btn"])}</a></div>')
    return f'<div class="acts" data-app>{store}<a class="btn white" href="{S.EXE}">{esc(u["direct_btn"])}</a></div>'


def app_section(S, d):
    u = d["ui"]
    bullets = "".join(f"<li>{b}</li>" for b in u["app_bullets"])
    return f'''<section class="app" id="windows-app" aria-labelledby="app-h">
<div>
<span class="eyebrow">{esc(u["app_eyebrow"])}</span>
<h2 id="app-h">{esc(u["app_h2"])}</h2>
<p>{u["app_intro"]}</p>
<ul>{bullets}</ul>
{app_cta(S, d)}
<small>{esc(u["app_small"])} <a href="{loc_path(d, "app")}" style="color:#b9bdf5">{esc(u["app_more"])}</a></small>
</div>
<img class="shot" src="/img/app-{d["path"]}.jpg" width="1200" height="675" loading="lazy" alt="{esc(u["app_alt"])}">
</section>'''


def tool_widget(S, d):
    u = d["ui"]
    qv = ["1", "0.92", "0.85", "0.75"]
    qopts = "".join(f'<option value="{v}"{" selected" if v == "0.92" else ""}>{esc(t)}</option>' for v, t in zip(qv, u["qual"]))
    sopts = f'<option value="0" selected>{esc(u["size_orig"])}</option>' + "".join(f'<option value="{v}">{v} px</option>' for v in ("2560", "1920", "1280"))
    segs = "".join(f'<button type="button" role="radio" data-type="{t}" aria-checked="false">{n}</button>'
                   for t, n in [("image/jpeg", "JPG"), ("image/png", "PNG"), ("image/webp", "WebP"), ("application/pdf", "PDF")])
    return f'''<section class="tool" id="tool" data-out="image/jpeg" aria-label="{esc(u["nav_home"])}">
<div class="drop" id="drop" tabindex="0" role="button" aria-label="{esc(u["choose"])}">
<input type="file" id="file" multiple accept="{S.ACCEPT}">
<div class="ico">{S.SVG_UP}</div>
<p class="drop-title">{esc(u["drop_title"])}</p>
<p class="drop-sub">{esc(u["drop_sub"])}</p>
<span class="btn primary">{esc(u["choose"])}</span>
</div>
<p class="sample-line"><a href="#" id="sample">{esc(u["sample"])}</a></p>
<div class="opts"><span class="to">{esc(u["convert_to"])}</span><div class="seg" role="radiogroup" aria-label="{esc(u["out_label"])}">{segs}</div>
<label>{esc(u["quality"])} <select id="q">{qopts}</select></label><label>{esc(u["size"])} <select id="size">{sopts}</select></label></div>
<div class="notice" id="notice" hidden></div>
<div class="results" id="results" hidden>
<div class="results-head"><span id="summary" aria-live="polite"></span><div><button type="button" class="btn primary" id="dlall" disabled>{esc(u["dl_all"])}</button><button type="button" class="btn ghost" id="clear">{esc(u["start_over"])}</button></div></div>
<ul id="list"></ul>
</div>
<div class="upsell" id="upsell" hidden>
<div><h3 data-done>{esc(u["done_h"])}</h3><p data-pitch>{u["pitch"]}</p></div>
{app_cta(S, d, "upsell")}
</div>
<p class="privacy-line">{u["privacy_line"]}</p>
</section>'''


def howto(d):
    cells = "".join(f"<div><em>{i + 1}</em><b>{esc(t)}</b><p>{x}</p></div>" for i, (t, x) in enumerate(d["ui"]["howto"]))
    return f'<div class="howto">{cells}</div>'


def faq_html(S, d, faq):
    items = "".join(f"<details><summary>{esc(q)}</summary><div>{S.md(a)}</div></details>" for q, a in faq)
    return f'<section class="faq" id="faq"><h2>{esc(d["ui"]["faq_h"])}</h2>{items}</section>'


def page(S, d, kind):
    p = d[kind]
    u = d["ui"]
    top = head(S, d, kind, p) + header(d)
    end = footer(S, d, kind) + "\n"
    if kind == "home":
        badges = "".join(f"<li>{esc(b)}</li>" for b in u["badges"])
        return top + f'''<main>
<div class="hero"><div class="wrap"><h1>{esc(p["h1"])}</h1><p class="sub">{esc(p["sub"])}</p>
<ul class="badges">{badges}</ul></div></div>
<div class="wrap">{tool_widget(S, d)}</div>
<div class="narrow content">
{howto(d)}
{S.md(p["body"])}
</div>
<div class="wrap">{app_section(S, d)}</div>
<div class="narrow content">{faq_html(S, d, p["faq"])}</div>
</main>
''' + end + '<script src="/assets/converter.js?v=4" defer></script>\n</body>\n</html>\n'
    if kind == "guide":
        crumbs = f'<p class="crumbs"><a href="{loc_path(d, "home")}">{esc(u["home_crumb"])}</a></p>'
        cta = (f'<div class="cta-inline"><img src="/img/icon-192.png" width="56" height="56" alt=""><div><b>{esc(u["cta_title"])}</b>'
               f'<span>{esc(u["cta_sub"])}</span></div><a class="btn primary" href="{loc_path(d, "home")}">{esc(u["cta_btn"])}</a></div>')
        return top + f'''<main>
<div class="narrow page-head">{crumbs}<h1>{esc(p["h1"])}</h1>
<p class="meta-line">{esc(u["byline"])}</p>
<p class="lede">{esc(p["lede"])}</p>
<div class="answer"><p><b>{esc(u["quick"])}</b></p>{S.md(p["answer"])}</div></div>
<div class="narrow content">{S.md(p["body"])}{cta}</div>
<div class="wrap">{app_section(S, d)}</div>
<div class="narrow content">{faq_html(S, d, p["faq"])}</div>
</main>
''' + end + "</body>\n</html>\n"
    return top + f'''<main>
<div class="hero"><div class="wrap"><h1>{esc(p["h1"])}</h1><p class="sub">{esc(p["lede"])}</p>
{app_cta(S, d, "hero")}
<p style="margin-top:12px;opacity:.9;font-size:14.5px">{esc(u["hero_line"])}</p></div></div>
<div class="wrap"><img class="hero-shot" src="/img/app-{d["path"]}.jpg" width="1200" height="675" alt="{esc(u["hero_alt"])}"></div>
<div class="narrow content">{S.md(p["body"])}{faq_html(S, d, p["faq"])}</div>
</main>
''' + end + "</body>\n</html>\n"


def page_md(S, d, kind):
    p = d[kind]
    u = S.SITE + loc_path(d, kind)
    def absl(s):
        return re.sub(r"\]\(/([^)]*)\)", lambda m: f"]({S.SITE}/{m.group(1)})", s)
    out = [f"# {p['h1']}", "", f"> {p['desc']}", "", f"Language: {d['name']} ({d['hreflang']}) · Canonical page: {u}",
           f"English version: {S.SITE}{en_path(kind)}", ""]
    if kind == "home":
        out += [p["sub"], ""]
    if p.get("lede"):
        out += [p["lede"], ""]
    if p.get("answer"):
        out += [f"**{d['ui']['quick']}:** " + absl(p["answer"]), ""]
    out += [absl(p["body"]).strip(), ""]
    if p.get("faq"):
        out += [f"## {d['ui']['faq_h']}", ""]
        for q, a in p["faq"]:
            out += [f"### {q}", "", absl(a), ""]
    out += ["## Offline Photo Converter (Windows)", "", d["ui"]["app_small"],
            f"{S.SITE}{loc_path(d, 'app')} · Microsoft Store: {S.STORE} · {S.EXE}", "",
            "---", "jpgconverter.app · Alchemforge Inc. · 2026-12-14"]
    return "\n".join(out) + "\n"
