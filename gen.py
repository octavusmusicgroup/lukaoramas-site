#!/usr/bin/env python3
"""Gera lukaoramas.com (EN na raiz; /es /pt /it /fr). `python3 gen.py --prod` → public/ (links absolutos)."""
import os, sys, json, shutil, pathlib, html as H
from content import *

ROOT = pathlib.Path(__file__).parent
PROD = "--prod" in sys.argv
OUT = ROOT / ("public" if PROD else "preview")
SITE = "https://www.lukaoramas.com"
E = H.escape

def file_of(lang, page):
    return ("" if lang == "en" else lang + "/") + page + ".html"

def url_of(lang, page):
    base = "/" if lang == "en" else f"/{lang}"
    if page == "index":
        return base
    return (base.rstrip("/") + "/" + page)

class Ctx:
    def __init__(s, lang, page):
        s.lang, s.page = lang, page
        s.cur = file_of(lang, page)
    def t(s, k):
        v = S[k]
        return v[s.lang] if isinstance(v, dict) else v
    def tr(s, d):
        return d[s.lang] if isinstance(d, dict) else d
    def href(s, page, lang=None):
        lang = lang or s.lang
        if PROD:
            return url_of(lang, page)
        return os.path.relpath(file_of(lang, page), os.path.dirname(s.cur) or ".")
    def a(s, p):
        if PROD:
            return "/assets/" + p
        return os.path.relpath("assets/" + p, os.path.dirname(s.cur) or ".")

IMG_WH = {}
try:
    from PIL import Image
    for f in (ROOT / "assets/img").glob("*.webp"):
        IMG_WH[f.stem] = Image.open(f).size
except Exception:
    pass

def img(c, name, alt="", cls="", lazy=True, sizes=None, small=False):
    w, h = IMG_WH.get(name, (1200, 1200))
    src = c.a(f"img/{name}.webp")
    ss = ""
    if (ROOT / f"assets/img/{name}-sm.webp").exists():
        ws, _ = IMG_WH.get(name + "-sm", (640, 640))
        ss = f' srcset="{c.a(f"img/{name}-sm.webp")} {ws}w, {src} {w}w" sizes="{sizes or "100vw"}"'
        if small:
            src = c.a(f"img/{name}-sm.webp")
    return (f'<img{" class=" + chr(34) + cls + chr(34) if cls else ""} src="{src}"{ss} alt="{E(alt)}" width="{w}" height="{h}"'
            f'{" loading=lazy decoding=async" if lazy else " fetchpriority=high"}>')

ICON = {
 "spotify": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm4.6 14.4a.6.6 0 0 1-.9.2c-2.3-1.4-5.3-1.8-8.7-1a.6.6 0 1 1-.3-1.2c3.8-.9 7.1-.5 9.7 1.1.3.2.4.6.2.9Zm1.2-2.7a.8.8 0 0 1-1.1.3c-2.7-1.6-6.7-2.1-9.8-1.2a.8.8 0 1 1-.5-1.5c3.6-1.1 8-.6 11.1 1.3.4.2.5.7.3 1.1Zm.1-2.8C14.7 9 9.4 8.8 6.4 9.7a.9.9 0 1 1-.5-1.8c3.5-1 9.3-.8 13 1.4a.9.9 0 0 1-1 1.6Z"/>',
 "apple": '<path d="M16.4 2c.1 1-.3 2-1 2.8-.7.8-1.7 1.3-2.7 1.2-.1-1 .4-2 1-2.7.7-.8 1.8-1.3 2.7-1.3Zm3.4 15.6c-.5 1.1-.8 1.6-1.4 2.6-.9 1.4-2.2 3.1-3.8 3.1-1.4 0-1.8-.9-3.7-.9s-2.3.9-3.7.9c-1.6 0-2.8-1.6-3.7-3-2.5-3.9-2.8-8.4-1.2-10.8 1.1-1.7 2.9-2.7 4.6-2.7s2.8.9 4.2.9 2.3-.9 4.3-.9c1.5 0 3.1.8 4.2 2.2-3.7 2-3.1 7.3.2 8.6Z"/>',
 "youtube": '<path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8ZM9.7 15V9l5.8 3-5.8 3Z"/>',
 "instagram": '<path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10Zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4ZM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4ZM12 2.2c2.7 0 3 0 4 .1 2.7.1 4 1.4 4.1 4.1.1 1 .1 1.3.1 4s0 3-.1 4c-.1 2.7-1.4 4-4.1 4.1-1 .1-1.3.1-4 .1s-3 0-4-.1c-2.7-.1-4-1.4-4.1-4.1-.1-1-.1-1.3-.1-4s0-3 .1-4C4 3.7 5.3 2.4 8 2.3c1-.1 1.3-.1 4-.1ZM12 .4c-2.7 0-3.1 0-4.1.1C4.3.7 2.3 2.7 2.1 6.3 2 7.3 2 7.6 2 10.4v3.2c0 2.8 0 3.1.1 4.1.2 3.6 2.2 5.6 5.8 5.8 1 .1 1.4.1 4.1.1s3.1 0 4.1-.1c3.6-.2 5.6-2.2 5.8-5.8.1-1 .1-1.3.1-4.1v-3.2c0-2.8 0-3.1-.1-4.1C21.7 2.7 19.7.7 16.1.5 15.1.4 14.7.4 12 .4Z"/>',
}
def icon(k):
    return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor">{ICON[k]}</svg>'
def social_row(cls="soc"):
    return f'<ul class="{cls}">' + "".join(f'<li><a href="{LINKS[k]}" target="_blank" rel="noopener">{icon(k)}<span>{n}</span></a></li>' for n, k in SOCIAL) + "</ul>"

LOGO = open(ROOT / "assets/logo.svg").read().replace('<svg ', '<svg class="wm" ', 1)
MONO = open(ROOT / "assets/mono.svg").read().replace('<svg ', '<svg class="mono" ', 1)

BAG = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M5 8h14l-1 13H6L5 8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>'
NAV = [("index", "nav_home"), ("music", "nav_music"), ("credits", "nav_credits"), ("sessions", "nav_sessions"), ("about", "nav_about"), ("store", "nav_store"), ("contact", "nav_contact")]

def head(c, title, desc, og="og.jpg", cls=""):
    alts = "".join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{SITE}{url_of(l, c.page)}">' for l in LANGS)
    i18n = {"search": {"en": "Search country or code", "pt": "Procurar país ou indicativo", "es": "Buscar país o prefijo", "fr": "Chercher un pays", "it": "Cerca paese"}[c.lang],
            "none": {"en": "No results", "pt": "Sem resultados", "es": "Sin resultados", "fr": "Aucun résultat", "it": "Nessun risultato"}[c.lang],
            "need": c.t("f_need"), "err": c.t("f_err"), "now": c.t("clock_now"), "left": c.t("clock_left"),
            "lang": c.lang, "langs": LANGS, "root": "" if PROD else os.path.relpath(".", os.path.dirname(c.cur) or ".")}
    return f'''<!DOCTYPE html>
<html lang="{HTML_LANG[c.lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}{url_of(c.lang, c.page)}">
{alts}<link rel="alternate" hreflang="x-default" href="{SITE}{url_of("en", c.page)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Luka Oramas">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}{url_of(c.lang, c.page)}"><meta property="og:image" content="{SITE}/assets/img/{og}">
<meta property="og:locale" content="{OG_LOCALE[c.lang]}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121A1B">
<link rel="icon" href="{c.a("favicon.png")}" type="image/png"><link rel="apple-touch-icon" href="{c.a("apple-touch-icon.png")}">
<link rel="preload" href="{c.a("fonts/tenor-sans-latin-400-normal.woff2")}" as="font" type="font/woff2" crossorigin><link rel="preload" href="{c.a("fonts/jost-latin-300-normal.woff2")}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{c.a("site.css")}">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "MusicGroup", "name": "Luka Oramas", "url": SITE, "genre": ["Latin pop"], "foundingLocation": "Porto, Portugal", "sameAs": [LINKS["spotify"], LINKS["apple"], LINKS["youtube"], LINKS["instagram"], "https://musicbrainz.org/artist/75802dff-0c73-4d53-9a0f-6bff83d7cc11"]})}</script>
<script>window.LOI18N={json.dumps(i18n, ensure_ascii=False)};document.documentElement.classList.add('js')</script>
</head>
<body class="{cls}">
'''

def langsw(c):
    pg = "index" if c.page == "404" else c.page
    return "".join((f'<b aria-current="true">{l.upper()}</b>' if l == c.lang else f'<a href="{c.href(pg, l)}" lang="{HTML_LANG[l]}" title="{LANG_NAMES[l]}" data-lang="{l}">{l.upper()}</a>') for l in LANGS)

def header(c):
    li = "".join(f'<li><a href="{c.href(p)}"{" aria-current=page" if p == c.page else ""}>{c.t(k)}</a></li>' for p, k in NAV[1:])
    ml = "".join(f'<a href="{c.href(p)}">{c.t(k)}</a>' for p, k in NAV)
    return f'''<a class="skip" href="#main">Skip</a>
<header class="top" id="top"><div class="bar">
<a class="logo" href="{c.href("index")}" aria-label="Luka Oramas">{LOGO}</a>
<nav aria-label="Main"><ul>{li}</ul></nav>
<div class="right"><span class="langs">{langsw(c)}</span><a class="btn btn-s btn-aqua" href="{LINKS["spotify"]}" target="_blank" rel="noopener">{icon("spotify")}{c.t("listen")}</a>
<button type="button" class="cartbtn" data-cart-open aria-label="{c.t("bag")}">{BAG}<span class="cart-n" data-cart-n>0</span></button>
<button class="burger" id="burger" aria-label="{c.t("menu")}" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button></div>
</div></header>
<nav class="mnav" id="mnav" aria-label="Menu">{ml}<span class="langs">{langsw(c)}</span>{social_row()}</nav>
<main id="main">
'''

def footer(c):
    nav = "".join(f'<li><a href="{c.href(p)}">{c.t(k)}</a></li>' for p, k in NAV)
    return f'''</main>
<footer class="sitef"><div class="w">
<div class="f-top"><a class="f-logo" href="{c.href("index")}" aria-label="Luka Oramas">{LOGO}</a><p class="f-sign" lang="es">{SIGN}</p></div>
<div class="f-cols">
<div><h4>{c.t("follow")}</h4>{social_row("soc soc-col")}</div>
<div><h4>Menu</h4><ul>{nav}<li><a href="{c.href("list")}">{c.t("nav_list")}</a></li></ul></div>
<div><h4>{c.t("nav_contact")}</h4><ul><li class="sel">{EMAIL}</li><li>Porto · Portugal</li><li><a href="{LINKS["omg"]}" target="_blank" rel="noopener">OMG · Octavus Music Group</a></li></ul></div>
</div>
<div class="legal"><span class="links"><a href="{c.href("privacy")}">{c.t("privacy")}</a><a href="{c.href("cookies")}">{c.t("cookies")}</a><a href="{c.href("terms")}">{c.t("terms")}</a><a href="{c.href("legal-notice")}">{c.t("legal")}</a><a href="{LIVRO}" target="_blank" rel="noopener">Livro de Reclamações</a><button type="button" class="linkbtn" data-cookie-open>{c.t("cookie_settings")}</button></span>
<span>{c.t("operator")} · © 2026</span></div>
</div></footer>
{overlays(c)}<script src="{c.a("site.js")}"></script>
</body></html>
'''

def TEL(c, i, req=True):
    dflt = {"en": "PT", "pt": "PT", "es": "MX", "fr": "FR", "it": "IT"}[c.lang]
    return (f'<label for="{i}">{c.t("f_phone")}{" *" if req else ""}</label><div class="tel" data-tel data-default="{dflt}"><button type="button" class="cc" aria-haspopup="listbox" aria-expanded="false">+</button>'
            f'<input type="hidden" id="{i}-cc"><input id="{i}" type="tel"{" required" if req else ""} inputmode="tel" autocomplete="tel-national" placeholder="{c.t("f_phone_ph")}"></div>')

def priv_a(c):
    return f'<a href="{c.href("privacy")}">{c.t("priv_link")}</a>'

def consent(c, mkt=True):
    legal = c.t("f_legal").replace("{priv}", priv_a(c)).replace("{terms}", f'<a href="{c.href("terms")}">{c.t("terms_link")}</a>')
    out = f'<label class="check"><input type="checkbox" required data-consent="legal"><span>{legal}</span></label>'
    if mkt:
        out += f'<label class="check"><input type="checkbox" data-consent="marketing"><span>{c.t("f_mkt")}</span></label>'
    return out

def nl_form(c, fid, cls=""):
    return (f'<form class="nlform {cls}" data-form="newsletter" data-nl data-title="{E(c.t("nl_ok_t"))}" data-contact="{E(c.t("nl_ok"))}" novalidate>'
            f'<div class="field"><label for="{fid}-name">{c.t("f_name")} *</label><input id="{fid}-name" required autocomplete="given-name"></div>'
            f'<div class="field"><label for="{fid}-mail">{c.t("f_email")} *</label><input id="{fid}-mail" type="email" required autocomplete="email"></div>'
            f'<label class="check"><input type="checkbox" required data-consent="marketing"><span>{c.t("nl_c").replace("{priv}", priv_a(c))}</span></label>'
            f'<div><button class="btn btn-ink" type="submit">{c.t("nl_b")}</button></div></form>')

def overlays(c):
    def ck(key, name, desc, fixed=False):
        inp = '<input type="checkbox" checked disabled>' if fixed else f'<input type="checkbox" data-ck="{key}">'
        return f'<label class="ck"><span><b>{name}</b><small>{desc}</small></span>{inp}</label>'
    order = cart_drawer(c)
    return (f'<div class="cookie" id="cookiebar" hidden role="region" aria-label="Cookies"><div class="cookie-in"><div><b>{c.t("ck_bar_t")}</b><p>{c.t("ck_bar_p")} <a href="{c.href("cookies")}">{c.t("learn_more")}</a></p></div>'
            f'<div class="cookie-btns"><button type="button" class="btn btn-s" data-cookie-open>{c.t("ck_settings")}</button><button type="button" class="btn btn-s" data-cookie="reject">{c.t("ck_reject")}</button><button type="button" class="btn btn-s btn-aqua" data-cookie="all">{c.t("ck_accept")}</button></div></div></div>'
            f'<div class="modal" id="cookiemodal" hidden role="dialog" aria-modal="true" aria-labelledby="ck-title"><div class="modal-bg" data-close></div><div class="modal-box">'
            f'<button type="button" class="x" data-close aria-label="{c.t("close")}">&times;</button><h3 id="ck-title">{c.t("cookie_settings")}</h3><div class="cks">'
            + ck("", c.t("ck_ess"), c.t("ck_ess_d"), True) + ck("analytics", c.t("ck_an"), c.t("ck_an_d")) + ck("marketing", c.t("ck_mk"), c.t("ck_mk_d")) +
            f'</div><div class="cookie-btns"><button type="button" class="btn btn-s" data-cookie="save">{c.t("ck_save")}</button><button type="button" class="btn btn-s btn-aqua" data-cookie="all">{c.t("ck_accept")}</button></div></div></div>\n'
            f'<div class="modal nl" id="nlmodal" hidden role="dialog" aria-modal="true" aria-labelledby="nl-title"><div class="modal-bg" data-close></div><div class="modal-box aqua">'
            f'<button type="button" class="x" data-close aria-label="{c.t("close")}">&times;</button><p class="big2222" aria-hidden="true">22:22</p><h3 id="nl-title">{c.t("nl_pop_h")}</h3><p>{c.t("nl_p")}</p>'
            + nl_form(c, "pop") + '</div></div>\n' + popups(c) + order)

def popups(c):
    store = ("" if c.page == "store" else
        f'<div class="modal pop" id="storepop" hidden role="dialog" aria-modal="true" aria-labelledby="sp-title"><div class="modal-bg" data-close></div><div class="modal-box pop-box">'
        f'<button type="button" class="x" data-close aria-label="{c.t("close")}">&times;</button><div class="pop-img">{img(c, "mx-polo", "Baseball Polo Oramas 24", sizes="300px", small=True)}</div>'
        f'<div class="pop-t"><p class="lbl">{c.t("store_label")}</p><h3 id="sp-title">{c.t("pop_store_h")}</h3><p>{c.t("pop_store_p")}</p>'
        f'<div class="ctas"><a class="btn btn-aqua" href="{c.href("store")}">{c.t("store_cta")}</a><button type="button" class="btn" data-close>{c.t("later")}</button></div></div></div></div>\n')
    links = [("spotify", "Spotify", LINKS["spotify"], "follow_on"), ("youtube", "YouTube", LINKS["youtube"] + "?sub_confirmation=1", "subscribe_yt"), ("instagram", "Instagram", LINKS["instagram"], "follow_on"), ("apple", "Apple Music", LINKS["apple"], "follow_on")]
    soc = "".join(f'<a class="soc-big{" first" if i == 0 else ""}" href="{u}" target="_blank" rel="noopener">{icon(k)}<span><small>{c.t(lab)}</small>{n}</span></a>' for i, (k, n, u, lab) in enumerate(links))
    return store + (f'<div class="modal pop" id="socpop" hidden role="dialog" aria-modal="true" aria-labelledby="so-title"><div class="modal-bg" data-close></div><div class="modal-box">'
        f'<button type="button" class="x" data-close aria-label="{c.t("close")}">&times;</button><p class="lbl">luka oramas</p><h3 id="so-title">{c.t("pop_soc_h")}</h3><p>{c.t("pop_soc_p")}</p>'
        f'<div class="soc-grid">{soc}</div></div></div>\n')

def ext(href):
    return ' target="_blank" rel="noopener"' if href.startswith("http") else ""

def section_head(c, label, h, p="", tag="h2"):
    return f'<div class="shead"><p class="lbl">{label}</p><{tag}>{h}</{tag}>' + (f'<p class="lead">{p}</p>' if p else "") + "</div>"

# ---------------------------------------------------------------- blocos
HERO = [("ph-homehero", "ph-homehero", "52% 40%"), ("ph-autumn", "ph-autumn", "45% 30%")]
def hero(c):
    pics = "".join(f'<picture class="hpic{" on" if i == 0 else ""}" style="--mpos:{pos}">' + (f'<source media="(max-width:700px)" srcset="{c.a("img/" + m + ".webp")}">' if m != d else "") +
                   f'{img(c, d, "Luka Oramas" if i == 0 else "", lazy=i > 0)}</picture>' for i, (d, m, pos) in enumerate(HERO))
    sub = c.t("sign_tr")
    return (f'<section class="hero" id="hero"><div class="hero-media" aria-hidden="false">{pics}<div class="hero-shade"></div></div>'
            f'<div class="hero-in w"><p class="kick">{c.t("hero_kicker")}</p><h1 class="hero-h"><span class="sr">Luka Oramas</span>{LOGO}</h1>'
            f'<p class="sign" lang="es">{SIGN}</p>' + (f'<p class="sign-tr">{sub}</p>' if sub else "") +
            f'<div class="clock" id="clock" aria-live="polite"><span class="c-t" id="c-t">22:22</span><span class="c-l" id="c-l"></span></div>'
            f'<div class="hero-ctas"><a class="btn btn-aqua" href="{RELEASES[0]["links"][0][1]}" target="_blank" rel="noopener">{icon("spotify")}VALÉRIA</a><a class="btn" href="{RELEASES[0]["links"][1][1]}" target="_blank" rel="noopener">{icon("youtube")}{c.t("watch")}</a></div>'
            f'</div><p class="the-hour" id="the-hour" lang="es" hidden>Son las 22:22. Esta es para ustedes.</p></section>')

def latest(c):
    r = RELEASES[0]
    links = "".join(f'<a class="btn{" btn-aqua" if i == 0 else ""}" href="{u}" target="_blank" rel="noopener">{icon(n.lower())}{n}</a>' for i, (n, u) in enumerate(r["links"]))
    return (f'<section class="latest" id="latest"><div class="w latest-g">'
            f'<a class="cover big" href="{r["links"][0][1]}" target="_blank" rel="noopener">{img(c, r["img"], "VALÉRIA — Luka Oramas", sizes="(max-width:800px) 92vw, 46vw")}</a>'
            f'<div class="latest-t"><p class="lbl">{c.t("out_now")} · {r["year"]}</p><h2 class="rel-h">{r["title"]}</h2><p class="who">{r["who"]}</p>'
            f'<p class="lead">{c.t(r["p"])}</p><div class="ctas">{links}</div>'
            f'<div class="embed" data-embed="https://open.spotify.com/embed/track/3gkLtWM65HrpSDmvWC9X1P?utm_source=generator&theme=0"><button type="button" class="linkbtn" data-load-embed>{icon("spotify")} {c.t("listen")} · Spotify player</button></div>'
            f'</div></div></section>')

def discog(c, all_=False, head=True):
    items = RELEASES[1:] if not all_ else RELEASES
    cards = "".join(f'<article class="rel"><a class="cover" href="{r["links"][0][1]}" target="_blank" rel="noopener">{img(c, r["img"], r["title"] + " — " + r["who"], sizes="(max-width:700px) 92vw, 30vw", small=True)}</a>'
                    f'<h3>{r["title"]}</h3><p class="who">{r["who"]} · {r["year"]}</p><p>{c.t(r["p"])}</p>'
                    f'<p class="rl">' + " ".join(f'<a href="{u}" target="_blank" rel="noopener">{icon(n.lower())}{n}</a>' for n, u in r["links"]) + '</p></article>' for r in items)
    hd = section_head(c, c.t("as_artist"), c.t("discog_h")) if head else ""
    return (f'<section class="discog"><div class="w">{hd}<div class="rels">{cards}</div>'
            f'<p class="more"><a class="btn" href="{LINKS["spotify"]}" target="_blank" rel="noopener">{icon("spotify")}{c.t("all_spotify")}</a></p></div></section>')

def credits(c, full=False, head=True):
    cards = []
    for t, who, yr, im in CREDITS:
        if not im and not full:
            continue
        pic = img(c, im, f"{t} — {who}", sizes="240px", small=True, lazy=False).replace(" fetchpriority=high", " decoding=async") if im else f'<span class="noimg">{t}</span>'
        cards.append(f'<li class="cr"><div class="cover">{pic}</div><h3>{t}</h3><p>{who}{" · " + yr if yr else ""}</p><span class="role">{c.t("songwriter")}</span></li>')
    hd = f'<div class="w">{section_head(c, c.t("credits_label"), c.t("credits_h"), c.t("credits_p"))}</div>' if head else ""
    return (f'<section class="credits{"" if head else " nohead"}" id="credits">{hd}'
            f'<div class="scroller" tabindex="0" aria-label="{c.t("credits_h")}"><ul class="crs">{"".join(cards)}</ul></div>'
            f'<div class="w cr-foot"><div class="gold"><span class="g-badge">{c.t("gold")}</span><p>{c.t("gold_p")}</p></div>'
            f'<div><p class="muted small">{c.t("alias")}</p><a class="btn" href="{LINKS["playlist"]}" target="_blank" rel="noopener">{icon("spotify")}{c.t("full_playlist")}</a></div></div></section>')

def sessions(c, n=None, head=True):
    items = SESSIONS[:n] if n else SESSIONS
    figs = "".join(f'<figure class="ss ss{i}">{img(c, im, f"{st}, {city}", sizes="(max-width:700px) 92vw, 33vw", small=True)}<figcaption><b>{st}</b><span>{city}{" · " + w if w else ""}</span></figcaption></figure>' for i, (im, st, city, w) in enumerate(items))
    hd = section_head(c, c.t("sessions_label"), c.t("sessions_h"), c.t("sessions_p")) if head else ""
    return f'<section class="sessions{"" if head else " nohead"}"><div class="w">{hd}<div class="ssg">{figs}</div></div></section>'

def hour_band(c, h1=False):
    ht = "h1" if h1 else "h2"
    return (f'<section class="hour{" hour-page" if h1 else ""}" id="list"><div class="w hour-g"><div class="hour-t"><p class="big2222" aria-hidden="true">22:22</p>'
            f'<{ht}>{c.t("hour_h")}</{ht}><h3>{c.t("nl_h")}</h3><p>{c.t("nl_p")}</p></div>{nl_form(c, "band")}</div></section>')

def store_teaser(c):
    cards = "".join(f'<a class="prod" href="{c.href("store")}#{p["id"]}"><div class="pimg">{img(c, p["img"], p["name"], sizes="(max-width:700px) 46vw, 24vw", small=True)}</div><h3>{p["name"]}</h3><p>{p["price"]}</p></a>' for p in PRODUCTS)
    return (f'<section class="store-t"><div class="w st-g"><div>{section_head(c, c.t("store_label"), c.t("store_h"), c.t("store_p"))}<a class="btn" href="{c.href("store")}">{c.t("store_cta")}</a></div>'
            f'<div class="prods">{cards}</div></div></section>')

def contact_band(c):
    return (f'<section class="cband"><div class="w cb-g"><div><h2>{c.t("contact_h")}</h2><p class="lead">{c.t("contact_p")}</p></div>'
            f'<div class="cb-r"><a class="btn btn-aqua" href="{c.href("contact")}">{c.t("write")}</a><span class="sel mail">{EMAIL}</span></div></div></section>')

def pintro(c, label, h1, lead="", bg=None):
    style = ""
    media = f'<div class="pi-media">{img(c, bg, "", lazy=False)}</div>' if bg else ""
    return f'<section class="pintro{" has-bg" if bg else ""}">{media}<div class="w"><p class="lbl">{label}</p><h1>{h1}</h1>' + (f'<p class="lead">{lead}</p>' if lead else "") + "</div></section>"

# ---------------------------------------------------------------- páginas
TILES = [("music", "nav_music", "tile_music", "rel-valeria"), ("credits", "nav_credits", "tile_credits", "cr-writings"), ("sessions", "nav_sessions", "tile_sessions", "ss-05"),
         ("about", "nav_about", "tile_about", "ph-facade"), ("store", "nav_store", "tile_store", "mx-polo"), ("list", "nav_list", "tile_list", "ph-lamp")]
def tiles(c):
    t = "".join(f'<a class="tile t{i}" href="{c.href(p)}">{img(c, im, "", sizes="(max-width:700px) 92vw, 33vw", small=True)}<span class="tt"><b>{c.t(k)}</b><span>{c.t(d)}</span></span></a>' for i, (p, k, d, im) in enumerate(TILES))
    return f'<section class="tiles"><div class="w"><p class="lbl">{c.t("explore")}</p><div class="tgrid">{t}</div></div></section>'

def page_index(c):
    return hero(c) + latest(c) + tiles(c)

def page_music(c):
    return pintro(c, c.t("nav_music"), c.t("discog_h"), c.tr(S["sign_tr"]) or SIGN, "ph-rec2") + latest(c) + discog(c, head=False) + next_band(c, "credits", "nav_credits", "tile_credits")

def page_credits(c):
    return pintro(c, c.t("credits_label"), c.t("credits_h"), c.t("credits_p")) + credits(c, full=True, head=False) + next_band(c, "sessions", "nav_sessions", "tile_sessions")

def page_sessions(c):
    return pintro(c, c.t("sessions_label"), c.t("sessions_h"), c.t("sessions_p")) + sessions(c, head=False) + next_band(c, "about", "nav_about", "tile_about")

def page_list(c):
    return hour_band(c, h1=True)

def next_band(c, page, k, d):
    return (f'<section class="nextp"><div class="w"><a href="{c.href(page)}"><span class="lbl">{c.t("explore")}</span><b>{c.t(k)}</b><span class="np-d">{c.t(d)}</span></a></div></section>')

def page_about(c):
    paras = "".join(f"<p>{c.tr(p)}</p>" for p in S["about_p"])
    facts = "".join(f'<li><b>{c.tr(a)}</b><span>{c.tr(b)}</span></li>' for a, b in S["facts"])
    return (pintro(c, c.t("nav_about"), c.t("about_h"), "", "ph-facade")
            + f'<section class="about"><div class="w ab-g"><div class="ab-pic">{img(c, "ph-brickell", "Luka Oramas", sizes="(max-width:800px) 92vw, 40vw")}</div>'
            f'<div class="ab-t"><p class="sign" lang="es">{SIGN}</p>{paras}<ul class="facts">{facts}</ul>'
            f'<div class="omgbox">{MONO}<p>{c.t("omg_p")}</p><a class="btn btn-s" href="{LINKS["omg"]}" target="_blank" rel="noopener">{c.t("omg_cta")}</a></div></div></div></section>'
            + f'<section class="strip"><div class="w strip-g">' + "".join(f'<figure>{img(c, p, "Luka Oramas", sizes="(max-width:700px) 46vw, 24vw", small=True)}</figure>' for p in ["ph-redstage", "ph-goldstage", "ph-richmusic", "ph-sitting"]) + "</div></section>"
            + contact_band(c))

def page_store(c):
    def sizes(p):
        return "".join(f'<label class="sz"><input type="radio" name="sz-{p["id"]}" value="{s}"{" checked" if s == "M" else ""}><span>{s}</span></label>' for s in ["S", "M", "L", "XL"])
    cards = "".join(f'<article class="prod-l" id="{p["id"]}"><div class="pimg">{img(c, p["img"], p["name"], sizes="(max-width:700px) 92vw, 32vw")}</div>'
                    f'<h2>{p["name"]}</h2><p class="price">{p["price"]}</p><p>{c.tr(p["p"])}</p>'
                    f'<div class="pick" data-prod="{p["id"]}"><div class="pick-row"><span class="pk-l">{c.t("size")}</span><div class="szs">{sizes(p)}</div></div>'
                    f'<div class="pick-row"><span class="pk-l">{c.t("qty")}</span><div class="qty"><button type="button" data-q="-1" aria-label="-">−</button><input type="number" min="1" max="20" value="1" aria-label="{c.t("qty")}"><button type="button" data-q="1" aria-label="+">+</button></div></div>'
                    f'<button type="button" class="btn btn-aqua add" data-add="{p["id"]}" data-added="{E(c.t("added"))}">{c.t("add_bag")}</button></div></article>' for p in PRODUCTS)
    steps = "".join(f"<li><span>{i + 1}</span>{c.tr(s)}</li>" for i, s in enumerate(S["how_steps"]))
    return (pintro(c, c.t("store_label"), c.t("store_h"), c.t("store_p"))
            + f'<nav class="storenav w" aria-label="{c.t("store_label")}"><a href="#wardrobe">{c.t("wardrobe")}</a><a href="#oramas-audio">ORAMAS AUDIO</a></nav>'
            + f'<section class="store" id="wardrobe"><div class="w"><div class="prods-l">{cards}</div>'
            f'<div class="how"><h2>{c.t("how")}</h2><ol>{steps}</ol><p class="muted small">{c.t("shipping")}</p></div></div></section>'
            + oramas_audio(c))

def oramas_audio(c):
    feats = "".join(f"<li>{c.tr(f)}</li>" for f in S["oa_feats"])
    form = (f'<form class="nlform" data-form="waitlist" data-nl data-title="{E(c.t("oa_ok_t"))}" data-contact="{E(c.t("oa_ok"))}" novalidate>'
            f'<div class="two"><div class="field"><label for="w-name">{c.t("f_name")} *</label><input id="w-name" required autocomplete="given-name"></div>'
            f'<div class="field"><label for="w-mail">{c.t("f_email")} *</label><input id="w-mail" type="email" required autocomplete="email"></div></div>'
            f'<label class="check"><input type="checkbox" required data-consent="marketing"><span>{c.t("oa_c").replace("{priv}", priv_a(c))}</span></label>'
            f'<div><button class="btn btn-aqua" type="submit">{c.t("oa_b")}</button></div></form>')
    return (f'<section class="oaudio" id="oramas-audio"><div class="w"><p class="lbl">{c.t("oa_label")}</p>'
            f'<figure class="oa-pic">{img(c, "ox-habana-hero", "Habana 2A — ORAMAS AUDIO", sizes="(max-width:1240px) 92vw, 1200px")}</figure>'
            f'<div class="oa-g"><div><span class="oa-soon">{c.t("oa_soon")}</span><h2>{c.t("oa_h")}</h2><p class="oa-sub">{c.t("oa_sub")}</p><p class="lead">{c.t("oa_p")}</p><ul class="oa-f">{feats}</ul></div>'
            f'<div class="oa-w"><p>{c.t("oa_wait_p")}</p>{form}</div></div></div></section>')

def cart_drawer(c):
    prods = {p["id"]: {"name": p["name"], "price": p["price"], "cents": p["cents"], "img": c.a("img/" + p["img"] + "-sm.webp")} for p in PRODUCTS}
    return (f'<div class="drawer" id="cart" hidden role="dialog" aria-modal="true" aria-labelledby="cart-t"><div class="drawer-bg" data-cart-close></div>'
            f'<aside class="drawer-box"><header class="dr-h"><h3 id="cart-t">{c.t("bag")} <span data-cart-n>0</span></h3><button type="button" class="x" data-cart-close aria-label="{c.t("close")}">&times;</button></header>'
            f'<div class="dr-body"><div class="dr-empty" data-cart-empty><p>{c.t("bag_empty")}</p><a class="btn" href="{c.href("store")}">{c.t("bag_shop")}</a></div>'
            f'<ul class="dr-items" data-cart-items></ul>'
            f'<div class="dr-sum" data-cart-sum><div class="dr-tot"><span>{c.t("subtotal")}</span><b data-cart-total>€0,00</b></div><p class="muted small">{c.t("bag_note")}</p>'
            f'<form class="cform" data-form="order" data-title="{E(c.t("bag_ok_t"))}" data-contact="{E(c.t("bag_ok"))}" novalidate><h4>{c.t("your_details")}</h4>'
            f'<div class="field"><label for="b-name">{c.t("f_name")} *</label><input id="b-name" required autocomplete="name"></div>'
            f'<div class="field"><label for="b-mail">{c.t("f_email")} *</label><input id="b-mail" type="email" required autocomplete="email"></div>'
            f'<div class="field">{TEL(c, "b-tel")}</div>'
            f'<div class="field"><label for="b-street">{c.t("f_street")} *</label><input id="b-street" required autocomplete="street-address"></div>'
            f'<div class="two"><div class="field"><label for="b-zip">{c.t("f_zip")} *</label><input id="b-zip" required autocomplete="postal-code"></div>'
            f'<div class="field"><label for="b-city">{c.t("f_city")} *</label><input id="b-city" required autocomplete="address-level2"></div></div>'
            f'<div class="field"><label for="b-country">{c.t("f_country")} *</label><input id="b-country" required autocomplete="country-name"></div>'
            f'{consent(c)}<div><button class="btn btn-aqua wide" type="submit">{c.t("order_send")}</button></div></form></div></div></aside></div>'
            f'<script>window.LOPROD={json.dumps(prods, ensure_ascii=False)};window.LOREM={json.dumps(c.t("remove"), ensure_ascii=False)}</script>\n')

def page_contact(c):
    types = "".join(f"<option>{c.tr(o)}</option>" for o in S["f_types"])
    form = (f'<form class="cform" data-form="contact" data-contact="{E(c.t("f_ok"))}" data-title="{E(c.t("f_ok_t"))}" novalidate>'
            f'<div class="two"><div class="field"><label for="c-name">{c.t("f_name")} *</label><input id="c-name" required autocomplete="name"></div>'
            f'<div class="field"><label for="c-mail">{c.t("f_email")} *</label><input id="c-mail" type="email" required autocomplete="email"></div></div>'
            f'<div class="two"><div class="field">{TEL(c, "c-tel")}</div><div class="field"><label for="c-org">{c.t("f_org")}</label><input id="c-org" autocomplete="organization"></div></div>'
            f'<div class="two"><div class="field"><label for="c-type">{c.t("f_type")} *</label><select id="c-type" required><option value="">{c.t("f_choose")}</option>{types}</select></div>'
            f'<div class="field"><label for="c-date">{c.t("f_date")}</label><input id="c-date"></div></div>'
            f'<div class="field"><label for="c-msg">{c.t("f_msg")} *</label><textarea id="c-msg" rows="6" required></textarea></div>'
            f'{consent(c)}<div><button class="btn btn-aqua" type="submit">{c.t("f_send")}</button></div></form>')
    return (pintro(c, c.t("nav_contact"), c.t("contact_h"), c.t("contact_p"))
            + f'<section class="contact"><div class="w ct-g">{form}<aside class="ct-side"><h3>Email</h3><p class="sel">{EMAIL}</p><h3>{c.t("follow")}</h3>{social_row("soc soc-col")}'
            f'<figure>{img(c, "ph-phone", "Luka Oramas", sizes="(max-width:800px) 92vw, 30vw", small=True)}</figure></aside></div></section>')

def page_legal(c, key):
    d = LEGAL[key]; body = ""
    for h, items in d["secs"]:
        body += f"<h2>{c.tr(h)}</h2>"
        for it in items:
            txt = c.tr(it)
            if txt == "{cookiebtn}":
                body += f'<p><button type="button" class="btn btn-s" data-cookie-open>{c.t("cookie_settings")}</button></p>'
            elif txt == "{livro}":
                body += f'<p><a href="{LIVRO}" target="_blank" rel="noopener">Livro de Reclamações Eletrónico</a></p>'
            elif txt.startswith("•"):
                body += f"<ul><li>{txt[1:]}</li></ul>"
            else:
                body += f"<p>{txt}</p>"
    body = body.replace("</ul><ul>", "")
    return pintro(c, "Legal", c.tr(d["title"]), c.tr(d["intro"])) + f'<section class="legalsec"><div class="w"><article class="legaltext">{body}<p class="muted small">{c.t("updated")}</p></article></div></section>'

def page_404(c):
    return pintro(c, "404", c.t("nf_h"), c.t("nf_p")) + f'<section class="legalsec"><div class="w"><div class="ctas"><a class="btn btn-aqua" href="/">{c.t("back_home")}</a><a class="btn" href="/es">Español</a><a class="btn" href="/pt">Português</a></div></div></section>'

PAGES = ["index", "music", "credits", "sessions", "list", "about", "store", "contact", "privacy", "cookies", "terms", "legal-notice"]

def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    n = 0
    for lang in LANGS:
        pages = [("index", page_index, lambda c: "Luka Oramas — " + c.t("hero_kicker")),
                 ("music", page_music, lambda c: c.t("nav_music") + " · Luka Oramas"),
                 ("credits", page_credits, lambda c: c.t("credits_h") + " · Luka Oramas"),
                 ("sessions", page_sessions, lambda c: c.t("nav_sessions") + " · Luka Oramas"),
                 ("list", page_list, lambda c: c.t("nav_list") + " · Luka Oramas"),
                 ("about", page_about, lambda c: c.t("nav_about") + " · Luka Oramas"),
                 ("store", page_store, lambda c: c.t("nav_store") + " Porto — Havana · Luka Oramas"),
                 ("contact", page_contact, lambda c: c.t("nav_contact") + " · Luka Oramas"),
                 ("privacy", lambda c: page_legal(c, "privacy"), lambda c: c.tr(LEGAL["privacy"]["title"]) + " · Luka Oramas"),
                 ("cookies", lambda c: page_legal(c, "cookies"), lambda c: c.tr(LEGAL["cookies"]["title"]) + " · Luka Oramas"),
                 ("terms", lambda c: page_legal(c, "terms"), lambda c: c.tr(LEGAL["terms"]["title"]) + " · Luka Oramas"),
                 ("legal-notice", lambda c: page_legal(c, "legal"), lambda c: c.tr(LEGAL["legal"]["title"]) + " · Luka Oramas")]
        if lang == "en":
            pages.append(("404", page_404, lambda c: "404 · Luka Oramas"))
        for page, fn, title in pages:
            c = Ctx(lang, page)
            cls = "p-" + page + (" over" if page in ("index", "music", "about") else "")
            html = head(c, title(c), c.t("desc"), "og.jpg", cls) + header(c) + fn(c) + footer(c)
            f = OUT / file_of(lang, page)
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(html)
            n += 1
    shutil.copytree(ROOT / "assets", OUT / "assets", dirs_exist_ok=True)
    if PROD:
        urls = []
        for lang in LANGS:
            for page in PAGES:
                alts = "".join(f'<xhtml:link rel="alternate" hreflang="{HTML_LANG[l]}" href="{SITE}{url_of(l, page)}"/>' for l in LANGS)
                urls.append(f"<url><loc>{SITE}{url_of(lang, page)}</loc>{alts}</url>")
        (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + "".join(urls) + "</urlset>\n")
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print(n, "pages →", OUT)

if __name__ == "__main__":
    build()
