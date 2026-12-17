"""Référencement Google : à relancer après chaque génération du site.
python3 _sources/seo.py  (depuis la racine du dépôt)
- ajoute <link rel="canonical"> et hreflang x-default sur chaque page
- ajoute une fiche JSON-LD SoftwareApplication sur les pages logiciels
- régénère sitemap.xml (avec les versions FR/EN liées)"""
import json, re, datetime
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BASE = "https://martelwav.github.io/french-av/"
PAIRS = [("index.html", "en/index.html"), ("point-video.html", "en/point-video.html"),
         ("bal.html", "en/bal.html"), ("a-propos.html", "en/a-propos.html"),
         ("manuel-point-video.html", "en/manual-point-video.html"),
         ("manuel-bal.html", "en/manual-bal.html")]
site_js = (ROOT / "assets/site.js").read_text(encoding="utf-8")
def ver(key):
    m = re.search(key + r':\s*\{\s*version:\s*"([^"]+)"', site_js)
    return m.group(1) if m else None
APPS = {
  "point-video.html": dict(name="Point Vidéo", key="pv", os="Windows, macOS",
     fr="Lecture vidéo de régie : liste de cues, GO instantané, fondus, jusqu'à 4 sorties, mapping, ATEM, Stream Deck, PC de secours.",
     en="Show video playback: cue list, instant GO, fades, up to 4 outputs, mapping, ATEM, Stream Deck, backup computer."),
  "bal.html": dict(name="BAL – La Boîte A Live", key="bal", os="Windows, macOS",
     fr="Hôte de plugins audio pour le live : racks VST3, snapshots, lecteur, pads, multipiste, télécommande.",
     en="Audio plugin host for live shows: VST3 racks, snapshots, player, pads, multitrack, remote control."),
}
def patch(rel, fr, en, lang):
    f = ROOT / rel
    h = f.read_text(encoding="utf-8")
    h = re.sub(r'<link rel="canonical"[^>]*>\n?', "", h)
    h = re.sub(r'<link rel="alternate" hreflang="x-default"[^>]*>\n?', "", h)
    h = re.sub(r'<script type="application/ld\+json" id="seo">.*?</script>\n?', "", h, flags=re.S)
    h = re.sub(r'<meta name="google-site-verification"[^>]*>\n?', "", h)
    add = f'<link rel="canonical" href="{BASE}{rel}">\n<link rel="alternate" hreflang="x-default" href="{BASE}{fr}">\n'
    if rel == "index.html":  # validation Google Search Console
        add += '<meta name="google-site-verification" content="nMc-bdiMcIsx-aY35-ipNJZFh6QxOoAGfXUEDdf9e9Q">\n'
    app = APPS.get(Path(fr).name)
    if app:
        ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": app["name"],
              "applicationCategory": "MultimediaApplication", "operatingSystem": app["os"],
              "softwareVersion": ver(app["key"]), "description": app[lang], "url": BASE + rel,
              "inLanguage": ["fr", "en"], "isAccessibleForFree": True,
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
              "publisher": {"@type": "Organization", "name": "French AV", "url": BASE + "index.html"}}
        add += '<script type="application/ld+json" id="seo">' + json.dumps(ld, ensure_ascii=False) + "</script>\n"
    h = h.replace("</head>", add + "</head>", 1)
    f.write_text(h, encoding="utf-8")
today = datetime.date.today().isoformat()
urls = []
for fr, en in PAIRS:
    patch(fr, fr, en, "fr"); patch(en, fr, en, "en")
    alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{BASE}{p}"/>' for l, p in (("fr", fr), ("en", en), ("x-default", fr)))
    for p in (fr, en):
        urls.append(f"  <url>\n    <loc>{BASE}{p}</loc>\n    <lastmod>{today}</lastmod>{alts}\n  </url>")
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
print("ok", len(urls), "urls")
