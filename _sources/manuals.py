"""Manuels Point Vidéo et BAL : pages web (FR / EN) + PDF, à partir des fichiers Markdown de build/manuels."""
import re
from pathlib import Path
import markdown

SITE = Path(__file__).resolve().parent.parent
SRC = Path(__file__).resolve().parent / "manuels"

MANUALS = [
    # (source, langue, page de sortie, page produit, pdf, page de l'autre langue)
    ("pv-fr.md",  "fr", "manuel-point-video.html",    "point-video.html", "Manuel-Point-Video-3.2.1.pdf",      "en/manual-point-video.html"),
    ("bal-fr.md", "fr", "manuel-bal.html",            "bal.html",         "Manuel-BAL-1.7.0.pdf",              "en/manual-bal.html"),
    ("pv-en.md",  "en", "en/manual-point-video.html", "point-video.html", "Point-Video-3.2.1-User-Guide.pdf",  "manuel-point-video.html"),
    ("bal-en.md", "en", "en/manual-bal.html",         "bal.html",         "BAL-1.7.0-User-Guide.pdf",          "manuel-bal.html"),
]

L = {
    "fr": dict(toc="Sommaire", pdf="Télécharger le PDF", dl="Télécharger", back="Page du logiciel", ver="Version",
               updated="Mis à jour le 16 décembre 2026", print="Imprimer"),
    "en": dict(toc="Contents", pdf="Download the PDF", dl="Download", back="Software page", ver="Version",
               updated="Updated 16 December 2026", print="Print"),
}

def parse(md):
    m = re.match(r"---\n(.*?)\n---\n", md, re.S)
    meta = dict(l.split(": ", 1) for l in m.group(1).splitlines())
    return meta, md[m.end():]

for src, lang, out, prod, pdf, other in MANUALS:
    meta, body = parse((SRC / src).read_text(encoding="utf-8"))
    t = L[lang]
    pre = "../" if lang == "en" else ""
    is_pv = meta["product"] == "Point Vidéo"
    html = markdown.markdown(body, extensions=["tables", "fenced_code", "attr_list", "sane_lists"])
    # images : chemin selon la langue, et légende
    html = re.sub(r'<p><img alt="([^"]*)" src="([^"]+)" ?/?></p>',
                  lambda m: f'<figure><img src="{pre}{m.group(2)}" alt="{m.group(1)}" loading="lazy"><figcaption>{m.group(1)}</figcaption></figure>', html)
    html = html.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")
    # sommaire à partir des h2
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', html)
    toc_html = "".join(f'<li><a href="#{i}">{re.sub("<.*?>", "", h)}</a></li>' for i, h in toc)

    # en-tête et pied repris de la page produit de la même langue
    page = (SITE / (("en/" if lang == "en" else "") + prod)).read_text(encoding="utf-8")
    head_nav = page[:page.index('<header class="hero">')]
    foot = page[page.index("<footer>"):]
    head_nav = re.sub(r"<title>.*?</title>", f"<title>{meta['title']} {meta['version']} · French AV</title>", head_nav, count=1)
    head_nav = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{meta["lead"]}">', head_nav, count=1)
    head_nav = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{meta["title"]}">', head_nav, count=1)
    head_nav = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{meta["lead"]}">', head_nav, count=1)
    head_nav = re.sub(r'<meta name="claude:search" content="[^"]*">', "", head_nav, count=1)
    head_nav = re.sub(r'<link rel="alternate" hreflang="(fr|en)" href="[^"]*">\n', "", head_nav)
    fr_url = out if lang == "fr" else other
    en_url = other if lang == "fr" else out
    head_nav = head_nav.replace("</head>", f'<link rel="alternate" hreflang="fr" href="https://martelwav.github.io/french-av/{fr_url}">\n<link rel="alternate" hreflang="en" href="https://martelwav.github.io/french-av/{en_url}">\n</head>', 1)
    # bouton de langue vers le manuel correspondant
    other_href = ("../" + other) if lang == "en" else other
    head_nav = re.sub(r'<a class="lang" href="[^"]*"', f'<a class="lang" href="{other_href}"', head_nav, count=1)
    head_nav = head_nav.replace('<body class="pv">', '<body class="pv manual">').replace('<body class="bal">', '<body class="bal manual">')
    # liens « Télécharger » du menu vers la page produit
    head_nav = head_nav.replace('<a class="cta" href="#telecharger">', f'<a class="cta" href="{prod}#telecharger">')

    logo = (f'<img class="appicon m" src="{pre}assets/brand/pv-icon-128.png" alt="Point Vidéo">' if is_pv else f'<img class="appicon m" src="{pre}assets/brand/bal-icon-128.png" alt="BAL">')
    pdf_href = f"{pre}assets/manuels/{pdf}"
    doc = head_nav + f"""<header class="mhead"><div class="wrap">
  <div class="mtitle">{logo}<div><div class="caption">{t['ver']} {meta['version']} · {meta.get('updated', t['updated'])}</div><h1>{meta['title']}</h1></div></div>
  <p class="lead">{meta['lead']}</p>
  <div class="btns">
    <a class="btn" href="{pdf_href}" download>{t['pdf']}</a>
    <a class="btn ghost" href="{prod}#telecharger">{t['dl']} {meta['product']}</a>
  </div>
</div></header>
<div class="wrap mbody">
  <aside class="mtoc"><nav><div class="caption">{t['toc']}</div><ol>{toc_html}</ol></nav></aside>
  <article class="manual-text">
{html}
  </article>
</div>
""" + foot
    (SITE / out).write_text(doc, encoding="utf-8")
    print("page", out, len(toc), "sections")
