"""Génère les pages du site French AV (index, point-video, bal) à partir de fragments communs."""
from pathlib import Path

OUT = Path("/home/claude/site")

# ---------------------------------------------------------------- fragments
def head(title, desc, body_cls):
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Site vitrine sombre de deux logiciels de régie gratuits et open source, Point Vidéo (lecture vidéo) et BAL (hôte de plugins audio). Aperçus animés de leur interface, listes de fonctions et boutons de téléchargement Windows et Mac. Ressemble à une page produit de logiciel.">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#0e1118">
<link rel="icon" href="assets/brand/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="assets/brand/favicon-64.png" sizes="64x64" type="image/png">
<link rel="apple-touch-icon" href="assets/brand/apple-touch-icon.png">
<meta property="og:image" content="https://martelwav.github.io/french-av/assets/brand/og-image.jpg">
<meta property="og:site_name" content="FAV · French AV">
<link rel="preload" href="assets/fonts/barlow-condensed-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="{body_cls}">
"""

def nav(active):
    def a(href, label, key):
        return f'<a href="{href}"{" class=\"on\"" if key == active else ""}>{label}</a>'
    cta = {"home": "#telecharger", "pv": "#telecharger", "bal": "#telecharger", "about": "index.html#telecharger"}[active]
    return f"""<nav class="top"><div class="wrap">
  <a class="brand" href="index.html" aria-label="FAV · French AV, accueil"><img src="assets/brand/fav-mark-240.png" alt="FAV" width="60" height="25"><span>French AV</span></a>
  <div class="links">
    {a("index.html", "Accueil", "home")}
    {a("point-video.html", "Point Vidéo", "pv")}
    {a("bal.html", "BAL", "bal")}
    {a("a-propos.html", "À propos", "about")}
    <a class="ig" href="https://www.instagram.com/fav_french.av/" target="_blank" rel="noopener" aria-label="Instagram @fav_french.av"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/></svg></a>
    <a class="cta" href="{cta}">Télécharger</a>
  </div>
</div></nav>
"""

def remarks(prod=""):
    dp = f' data-prod="{prod}"' if prod else ""
    return f"""<section id="remarques"><div class="wrap">
  <div class="remarks rv">
    <div><div class="caption accent">Remarques</div><h2>Un bug ? Une idée ?</h2>
      <p>Dites-le-nous : chaque remarque est lue et aide à améliorer les logiciels. Il suffit d'un compte GitHub gratuit.</p></div>
    <div class="btns">
      <a class="btn" data-issue="bug"{dp}><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 2l1.9 1.9M16 2l-1.9 1.9M9 7.1V6a3 3 0 0 1 6 0v1.1M12 20c-3.3 0-6-2.7-6-6v-3a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v3c0 3.3-2.7 6-6 6zM12 20v-9M6.5 13H3M21 13h-3.5M6 9l-3-1M18 9l3-1M6 17l-3 1M18 17l3 1"/></svg><span>Signaler un bug<small>Décrire le problème rencontré</small></span></a>
      <a class="btn ghost" data-issue="suggestion"{dp}><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/></svg><span>Proposer une idée<small>Une fonction, une amélioration</small></span></a>
      <a class="btn ghost" data-issues><span>Voir les remarques<small>Bugs et idées déjà envoyés</small></span></a>
    </div>
  </div>
</div></section>
"""

BOOK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4h7a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H2zM22 4h-7a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h8z"/></svg>'

def mlinks(page, pdf, name):
    return f'<div class="mlinks">{BOOK}<span>Manuel de {name}</span><a href="{page}">Lire en ligne</a><a href="assets/manuels/{pdf}" download>Télécharger le PDF</a></div>'

FOOT = """<footer><div class="wrap">
  <a class="flogo" href="index.html"><img src="assets/brand/fav-logo-640.png" alt="FAV · French AV" width="160" height="92"></a>
  <span class="made">made by French AV 🇫🇷 <span class="x">x</span> <span class="claude">Claude</span></span>
  <a class="igl" href="https://www.instagram.com/fav_french.av/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/></svg><span>@fav_french.av</span></a>
  <nav><a href="index.html">Accueil</a><a href="point-video.html">Point Vidéo</a><a href="bal.html">BAL</a><a href="a-propos.html">À propos</a><a href="#remarques">Remarques</a><a data-gh href="#">GitHub</a></nav>
</div></footer>
<script src="assets/site.js"></script>
</body>
</html>
"""

def bar(title, right=""):
    return f'<div class="win-bar"><i></i><i></i><i></i><b>{title}</b><em>{right}</em></div>'

def vu(n=2, h=46):
    return f'<div class="vu" style="height:{h}px">' + '<div class="bar" style="--h:%dpx"></div>' % h * n + '</div>'

# -------- Point Vidéo : fenêtre principale
PV_MAIN = f"""<div class="win" data-anim="pv-main">
  {bar("Concert de gala.pvshow – Point Vidéo", "made by French AV 🇫🇷")}
  <div class="body">
    <div class="pv-head"><img class="appicon xs" src="assets/brand/pv-icon-128.png" alt="Point Vidéo"><span class="lbl">Show · 6 cues</span>
      <div class="pv-seg"><span class="on">Liste</span><span>Pads</span></div></div>
    <div class="pv-ui">
      <div class="pv-list"></div>
      <div>
        <div class="pv-mons">
          <div class="pv-mon pvw"><span class="lbl">Suivant</span><div class="scr"></div></div>
          <div class="pv-mon pgm"><span class="lbl" style="color:#e5484d">● Antenne</span><div class="scr"></div></div>
        </div>
        <div class="pv-remain"><div><span class="lbl">Temps restant</span><div class="tc">00:00</div></div>{vu(2, 40)}</div>
        <div class="pv-prog"><div></div></div>
        <div class="pv-note">Note : <span>…</span></div>
        <div class="pv-transport"><span class="k">◀</span><span class="k">▶</span><div class="pv-go">GO</div><span class="k">❚❚</span><span class="k">■</span></div>
      </div>
    </div>
    <div class="pv-foot"><span>Sortie 1 · 1920×1080 · 50 Hz</span><span>CPU 12 %</span><span style="margin-left:auto">Audio</span>
      <div class="vu"><div class="bar"></div><div class="bar"></div></div></div>
  </div>
</div>"""

PV_PADS = f"""<div class="win">
  {bar("Vue pads – Point Vidéo")}
  <div class="body"><div class="pads" data-anim="pv-pads"></div>
    <div class="pv-foot"><span>Touches 1 à 0 du clavier · Stream Deck · MIDI</span></div></div>
</div>"""

PV_STAGE = """<div class="stage-ret" data-anim="stage">
  <div class="top"><span>Intervenant · Salle A</span><span class="clock">--:--</span></div>
  <div class="big tc">07:12</div>
  <div class="msg">…</div>
</div>"""

PV_OUTS = """<div class="outs">
  <div class="out"><div class="h"><b>Sortie 1 · Écran central</b><span>● NDI</span></div><div class="scr"><div class="scene s1"><div class="drift"></div></div></div></div>
  <div class="out"><div class="h"><b>Sortie 2 · Vidéoprojecteur</b><span>● TRAPÈZE</span></div><div class="scr ks"><div class="scene s0"><div class="drift"></div></div><svg viewBox="0 0 100 100" preserveAspectRatio="none"><polygon points="0,0 100,0 100,100 0,100"/></svg></div></div>
  <div class="out"><div class="h"><b>Sortie 3 · Écran lointain</b><span>● MIROIR</span></div><div class="scr"><div class="scene s1"><div class="drift"></div></div></div></div>
  <div class="out"><div class="h"><b>Sortie 4 · Retour</b><span>● FOND</span></div><div class="scr"><div class="scene s3"></div></div></div>
</div>"""

# -------- BAL : rack d'effets
def slot(name, vend, gfx, tags, lat, cls=""):
    tg = "".join(f'<span class="{c}">{t}</span>' for t, c in tags)
    crash = '<div class="crashed"><div><b>Plugin planté</b>isolé dans sa sandbox<br>le son continue · redémarrage…</div></div>' if "can-crash" in cls else ""
    return f"""<div class="slot {cls}"><div class="nm">{name}<i></i></div><div class="vend">{vend}</div>
      <div class="gfx {gfx}"><svg viewBox="0 0 100 40" preserveAspectRatio="none"></svg></div>
      <div class="tg">{tg}</div><div class="meta"><span>lat. <b>{lat}</b></span><span>CPU <b class="cpu">1.2 %</b></span></div>{crash}</div>"""

BAL_RACK = f"""<div class="win" data-anim="bal-rack">
  {bar("Concert.bal – La Boîte A Live", "made by French AV 🇫🇷")}
  <div class="body">
    <div class="bal-top"><img class="appicon xs" src="assets/brand/bal-icon-128.png" alt="BAL"><span class="lbl">Racks d'effets</span>
      <div class="pv-seg" style="margin-left:14px"><span class="on">Racks</span><span>Lecteur</span><span>Performances</span></div>
      <div class="tcbox tc">01:12:00:00</div></div>
    <div class="bal-ui">
      <div class="bal-racks">
        <div class="bal-rack on"><b>Voix lead</b><small>In 1 → Out 1-2</small><div class="m"><div></div></div></div>
        <div class="bal-rack"><b>Choeurs</b><small>In 2-3 → Out 1-2</small><div class="m"><div></div></div></div>
        <div class="bal-rack"><b>Retours</b><small>In 1 → Out 5-6</small><div class="m"><div></div></div></div>
      </div>
      <div>
        <div class="bal-chain">
          {slot("EQ8", "Banque BAL", "eq", [("BYP",""),("M",""),("S","")], "0 ms")}
          {slot("Comp", "Banque BAL", "gr", [("BYP",""),("M",""),("S","y")], "0 ms")}
          {slot("DeFeed", "Banque BAL", "sp", [("BYP",""),("M",""),("S","")], "5,1 ms")}
          {slot("Reverb", "Plugin tiers · VST3", "eq", [("BYP",""),("M",""),("S","")], "0 ms", "can-crash")}
          <div class="slot add">+ Ajouter<br>un plugin</div>
        </div>
        <div class="bal-io">
          <div class="box">{vu(2, 46)}<div><b>Entrée</b><small>RME · In 1</small></div></div>
          <div class="box"><div><b>Latence de la chaîne</b><small>5,1 ms · entrée → sortie 7,8 ms</small></div></div>
          <div class="box">{vu(2, 46)}<div><b>Sortie</b><small>Out 1-2</small></div></div>
        </div>
        <div class="snaps"><span>Intro</span><span>Couplet</span><span>Refrain</span><span>Ballade</span><span>Rappel</span></div>
      </div>
    </div>
  </div>
</div>"""

BAL_PLAYER = f"""<div class="win" data-anim="bal-player">
  {bar("Lecteur audio – La Boîte A Live")}
  <div class="body"><div class="player">
    <div>
      <span class="lbl">Cue list · GO = Espace</span>
      <div style="margin-top:6px">
        <div class="cue"><span class="n">1</span><span>Musique d'entrée</span><span class="o">Out 1-2</span><span class="d">03:12</span></div>
        <div class="cue"><span class="n">2</span><span>Annonce off</span><span class="o">Out 3</span><span class="d">00:24</span></div>
        <div class="cue"><span class="n">3</span><span>Ambiance pluie</span><span class="o">Out 5-6</span><span class="d">∞</span></div>
        <div class="cue"><span class="n">4</span><span>Tonnerre</span><span class="o">Out 5-6</span><span class="d">00:07</span></div>
        <div class="cue"><span class="n">5</span><span>Final</span><span class="o">Out 1-2</span><span class="d">02:48</span></div>
      </div>
      <span class="lbl" style="display:block;margin-top:10px">Inspecteur · points d'entrée et de sortie</span>
      <div class="wave"><canvas></canvas><div class="shade l"></div><div class="shade r"></div><div class="mk mi"></div><div class="mk mo"></div><div class="ph"></div></div>
    </div>
    <div><span class="lbl">16 pads</span><div class="bpads" data-anim="bal-pads" style="margin-top:6px"></div></div>
  </div></div>
</div>"""

BAL_PERF = f"""<div class="win" data-anim="perf">
  {bar("Performances – La Boîte A Live")}
  <div class="body"><div class="perf">
    <div class="perf-row" data-min="2" data-max="6"><b>Voix lead</b><div class="bar"><div></div></div><span>–</span><em>5,1 ms</em></div>
    <div class="perf-row" data-min="1" data-max="4"><b>Choeurs</b><div class="bar"><div></div></div><span>–</span><em>1,3 ms</em></div>
    <div class="perf-row" data-min="3" data-max="9"><b>Retours</b><div class="bar"><div></div></div><span>–</span><em>0,7 ms</em></div>
    <div class="perf-row" data-min=".5" data-max="2"><b>Lecteur audio</b><div class="bar"><div></div></div><span>–</span><em>0 ms</em></div>
    <div class="perf-tot"><span>Total · moteur RME 48 kHz / 64 éch.</span><span>CPU <span class="v">–</span></span></div>
  </div></div>
</div>"""

BAL_BRIDGE = """<div class="bridge" data-anim="bridge">
  <div class="dev"><span class="led"></span><b>Carte son A</b><small>Entrées · 48 000 Hz</small><div class="tc">48.000 kHz</div></div>
  <div class="pipe"><div class="flow"></div><div class="lab"><div>Pont d'horloge<b class="ppm">+21.4 ppm</b>corrigé en continu</div></div></div>
  <div class="dev"><span class="led"></span><b>Carte son B</b><small>Sorties · 44 100 Hz</small><div class="tc">44.100 kHz</div></div>
</div>"""

def appshot(src, alt):
    return f'<div class="appshot"><img src="assets/captures/{src}" alt="{alt}" loading="lazy"></div>'

def appvid(name, alt):
    return (f'<div class="appshot"><video autoplay muted loop playsinline preload="metadata" poster="assets/captures/{name}.jpg" aria-label="{alt}">'
            f'<source src="assets/captures/{name}.mp4" type="video/mp4"></video></div>')

VID_PV = appvid("pv-regie", "La régie de Point Vidéo en direct")
VID_BAL = appvid("bal-live", "BAL en direct : racks, snapshots et lecteur")

def ic(path):
    return f'<div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{path}</svg></div>'

IC = {
 "play": '<path d="M6 4l14 8-14 8z"/>', "list": '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
 "screen": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>', "audio": '<path d="M11 5 6 9H2v6h4l5 4zM15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/>',
 "remote": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M12 6h.01M10 10h4M10 14h4"/>', "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 "plug": '<path d="M9 2v6M15 2v6M6 8h12v4a6 6 0 0 1-12 0zM12 18v4"/>', "sliders": '<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>', "cpu": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v3M15 1v3M9 20v3M15 20v3M20 9h3M20 14h3M1 9h3M1 14h3"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>', "grid": '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/>',
}

def feat(icon, title, text):
    return f'<div class="feat rv">{ic(IC[icon])}<h4>{title}</h4><p>{text}</p></div>'

def show(cap, title, text, items, visual, figcap="", rev=False):
    li = "".join(f"<li>{i}</li>" for i in items)
    fc = f"<figcaption>{figcap}</figcaption>" if figcap else ""
    return f"""<div class="show{' rev' if rev else ''}">
  <div class="txt rv"><div class="caption accent">{cap}</div><h3>{title}</h3><p>{text}</p><ul>{li}</ul></div>
  <figure class="shot rv">{visual}{fc}</figure>
</div>"""

FIRST_RUN_PV = """<details><summary>Premier lancement : un avertissement Windows ou Mac ?</summary>
  <p><b>Windows</b> : le logiciel n'est pas signé. Si « Windows a protégé votre ordinateur » s'affiche, cliquez sur « Informations complémentaires » puis « Exécuter quand même ».</p>
  <p><b>Mac</b> : décompressez le zip, puis glissez Point Vidéo dans Applications. Au premier lancement, ouvrez Réglages Système › Confidentialité et sécurité › « Ouvrir quand même ». Choisissez la version Apple Silicon (M1 à M4) ou Intel selon votre Mac.</p>
</details>"""

FIRST_RUN_BAL = """<details><summary>Premier lancement : un avertissement Windows ou Mac ?</summary>
  <p><b>Windows</b> : le logiciel n'est pas signé. Si « Windows a protégé votre ordinateur » s'affiche, cliquez sur « Informations complémentaires » puis « Exécuter quand même ».</p>
  <p><b>Mac</b> : glissez « La Boite A Live » dans Applications, puis Réglages Système › Confidentialité et sécurité › « Ouvrir quand même ». Autorisez l'accès au micro pour les entrées audio.</p>
</details>"""

# ---------------------------------------------------------------- accueil
index = head("FAV · French AV · Point Vidéo & BAL, logiciels de régie gratuits",
             "Point Vidéo (lecture vidéo de régie) et BAL – La Boîte A Live (hôte de plugins audio pour le live). Gratuits, pour Windows et Mac.", "home") + nav("home") + f"""
<header class="hero"><div class="wrap">
  <img class="hero-logo rv" src="assets/brand/fav-logo-640.png" alt="FAV · French AV" width="320" height="184">
  <div class="caption rv">Logiciels de régie · gratuits · open source · Windows &amp; Mac</div>
  <h1 class="rv">L'image et le son,<br><span class="accent">prêts pour le live.</span></h1>
  <p class="lead rv">Deux logiciels pensés par des techniciens du spectacle et de l'événementiel : <b style="color:var(--text)">Point Vidéo</b> pour envoyer vos vidéos à l'écran, <b style="color:var(--text)">BAL</b> pour faire tourner vos plugins audio sur scène.</p>
  <div class="products">
    <a class="pcard pv rv" href="point-video.html">
      <div class="stage">{VID_PV}</div>
      <div class="pbody"><img class="appicon m" src="assets/brand/pv-icon-128.png" alt="Point Vidéo"><div><h2>Point Vidéo</h2><p>Lecture vidéo de régie pour conférences, concerts et événements.</p><span class="chip" data-ver="pv" style="display:inline-block;margin-top:10px">Version</span><div class="more">Découvrir</div></div></div>
    </a>
    <a class="pcard bal rv" href="bal.html">
      <div class="stage">{VID_BAL}</div>
      <div class="pbody"><img class="appicon m" src="assets/brand/bal-icon-128.png" alt="BAL"><div><h2>BAL · La Boîte A Live</h2><p>Hôte de plugins audio et lecteur de sons pour le spectacle vivant.</p><span class="chip" data-ver="bal" style="display:inline-block;margin-top:10px">Version</span><div class="more">Découvrir</div></div></div>
    </a>
  </div>
</div></header>

<section class="alt"><div class="wrap">
  <div class="sec-head center rv"><div class="caption">Pourquoi ces outils</div><h2>Faits pour le jour J</h2>
    <p>Des interfaces lisibles dans le noir d'une régie, des réglages qui ne surprennent pas, et la sécurité avant tout.</p></div>
  <div class="grid">
    {feat("shield", "Sûrs en direct", "Mode live verrouillé, sauvegarde automatique, PC de secours pour Point Vidéo, plugins isolés en sandbox pour BAL.")}
    {feat("remote", "Pilotables", "Clavier, Stream Deck, MIDI, OSC, HTTP pour Companion, timecode : ils s'intègrent à votre régie.")}
    {feat("globe", "Gratuits et open source", "Sans abonnement ni compte, pour Windows et Mac. Le code des deux logiciels est ouvert : Point Vidéo en GPLv3, BAL en AGPLv3.")}
  </div>
</div></section>

<section id="telecharger"><div class="wrap">
  <div class="sec-head rv"><div class="caption">Téléchargement</div><h2>Installez-les en deux minutes</h2></div>
  <div class="dl rv" style="margin-top:36px;--accent:var(--amber)">
    <div class="top"><img class="appicon m" src="assets/brand/pv-icon-128.png" alt="Point Vidéo"><h2>Point Vidéo</h2><span class="ver" data-ver="pv"></span></div>
    <div class="btns" data-downloads="pv"></div>
    {mlinks("manuel-point-video.html", "Manuel-Point-Video-3.1.0.pdf", "Point Vidéo")}
  </div>
  <div class="dl rv baldl" style="margin-top:20px;--accent:#8f86ff">
    <div class="top"><img class="appicon m" src="assets/brand/bal-icon-128.png" alt="BAL"><h2>BAL · La Boîte A Live</h2><span class="ver" data-ver="bal"></span></div>
    <div class="btns" data-downloads="bal"></div>
    {mlinks("manuel-bal.html", "Manuel-BAL-1.7.0.pdf", "BAL")}
  </div>
</div></section>
""" + remarks() + FOOT

# ---------------------------------------------------------------- Point Vidéo
pv = head("Point Vidéo · lecture vidéo de régie · French AV",
          "Point Vidéo : liste de cues, GO instantané, fondus, jusqu'à 4 sorties, retour plateau, ATEM, Stream Deck, PC de secours. Gratuit, Windows et Mac.", "pv") + nav("pv") + f"""
<header class="hero"><div class="wrap prod-hero">
  <div>
    <div class="title rv"><img class="appicon l" src="assets/brand/pv-icon-256.png" alt="Point Vidéo"><div><div class="caption">Lecture vidéo de régie</div><h1>Point Vidéo</h1></div></div>
    <p class="lead rv">Préparez vos vidéos, images et sons, puis lancez-les à l'écran d'une touche : fondus, boucles et temps restant toujours sous les yeux. Simple quand il faut, complet quand il le faut.</p>
    <div class="chips rv"><span class="chip" data-ver="pv">Version</span><span class="chip">Windows &amp; Mac</span><span class="chip">Français · English</span><span class="chip">Open source · GPLv3</span></div>
    <div class="btns rv" style="margin-top:28px"><a class="btn" href="#telecharger">Télécharger Point Vidéo</a><a class="btn ghost" href="#fonctions">Voir les fonctions</a></div>
  </div>
  <figure class="shot rv">{VID_PV}<figcaption>La vraie régie de Point Vidéo : GO, fondus, retour Master et vue pads.</figcaption></figure>
</div></header>

<section class="alt" id="fonctions"><div class="wrap">
  {show("Lecture", "Un GO, et c'est parti.", "Le cue suivant est préchargé : il part instantanément, avec son fondu enchaîné image et son. Le temps restant passe à l'orange puis au rouge à l'approche de la fin.",
        ["Fondus enchaînés, fondu ou coupe au noir", "Boucles sans coupure, fin de clip au choix", "ProRes, DNxHD, HEVC, MXF lus directement, alpha conservé", "Note de régie affichée au-dessus du GO"],
        '<div class="stats" style="margin-top:0;grid-template-columns:1fr 1fr">'
        '<div class="stat"><b>0 s</b><span>de délai au GO : le cue suivant est déjà chargé</span></div>'
        '<div class="stat"><b>4</b><span>sorties vidéo, en miroir ou en éclaté</span></div>'
        '<div class="stat"><b>100</b><span>annulations possibles (Ctrl+Z)</span></div>'
        '<div class="stat"><b>2</b><span>langues : français et anglais</span></div></div>')}
  {show("Vue pads", "Des grosses touches pour le direct.", "Passez de la liste aux pads pour lancer jingles, logos et comptes à rebours à la volée, au clavier (1 à 0), au Stream Deck ou en MIDI.",
        ["Couleur et touche personnalisée par cue", "Compte à rebours sur l'image de fond", "Séparateurs pour découper un long show"],
        appshot("pv-pads.jpg", "Vue pads de Point Vidéo"), "Vue pads, avec le retour Master en haut à gauche.", rev=True)}
  {show("Retour plateau", "L'intervenant sait où il en est.", "Un écran pour la scène : temps restant géant, heure, et messages de la régie qui peuvent clignoter pour attirer l'œil.",
        ["Temps restant lisible de loin", "Messages tapés depuis la régie", "Orange puis rouge à l'approche de la fin"],
        appshot("pv-stage.jpg", "Retour plateau de Point Vidéo"), "Retour plateau, tel que le voit l'intervenant.")}
  {show("Sorties et image", "Plusieurs écrans, un seul show.", "Jusqu'à quatre sorties, chacune avec son image de fond, son cadrage et sa correction de trapèze pour un vidéoprojecteur de biais.",
        ["Miroir, éclaté (médias différents par écran) ou mapping (bêta) sur jusqu'à 4 projecteurs", "Sortie réseau NDI", "Mire de calage, retour Master dans la fenêtre principale"],
        appshot("pv-sorties.jpg", "Paramètres de diffusion de Point Vidéo"), "Paramètres › Diffusion : miroir, éclaté ou mapping.", rev=True)}
</div></section>

<section><div class="wrap">
  <div class="sec-head rv"><div class="caption">Et aussi</div><h2>Tout ce qu'il faut en régie</h2></div>
  <div class="grid">
    {feat("audio", "Son", "Choix de la carte son et des canaux, volume et fondus par cue, égaliseur 4 bandes, compresseur, vumètres.")}
    {feat("remote", "Pilotage", "Clavier, Stream Deck (icônes fournies), HTTP pour Bitfocus Companion, OSC, MIDI avec apprentissage.")}
    {feat("screen", "Mélangeurs ATEM et GoStream", "ATEM ou OSEE GoStream (Duet, Deck) : choix de l'entrée, coupe ou transition auto, audio, au lancement et à la fin de chaque cue.")}
    {feat("shield", "PC de secours", "Il joue la même chose que le principal, se recale tout seul, et « Prendre la main » en un clic.")}
    {feat("list", "Vérification du show", "Fichiers introuvables, formats lourds, ATEM, image de fond, durée totale : tout est contrôlé avant de commencer.")}
    {feat("clock", "Sauvegarde automatique", "Après chaque modification, récupération après plantage, sortie relancée seule là où elle en était.")}
  </div>
</div></section>

<section class="alt" id="telecharger"><div class="wrap">
  <div class="dl rv">
    <div class="top"><img class="appicon m" src="assets/brand/pv-icon-128.png" alt="Point Vidéo"><h2>Télécharger Point Vidéo</h2><span class="ver" data-ver="pv"></span></div>
    <div class="btns" data-downloads="pv"></div>
    {mlinks("manuel-point-video.html", "Manuel-Point-Video-3.1.0.pdf", "Point Vidéo")}
    <p class="note">Gratuit et open source (licence GPLv3). Installation sans droits administrateur. Le zip Windows contient aussi le mode d'emploi (FR/EN) et les icônes Stream Deck. La sortie NDI utilise NDI Tools, à installer séparément.</p>
    {FIRST_RUN_PV}
  </div>
</div></section>
""" + remarks("Point Vidéo") + FOOT

# ---------------------------------------------------------------- BAL
bal = head("BAL · La Boîte A Live · hôte de plugins pour le live · French AV",
           "BAL : racks de plugins VST3/AU en sandbox, snapshots, MIDI/OSC/timecode, lecteur audio avec cue list et 16 pads, multi-cartes son. Gratuit et open source.", "bal") + nav("bal") + f"""
<header class="hero"><div class="wrap prod-hero">
  <div>
    <div class="title rv"><img class="appicon l" src="assets/brand/bal-icon-256.png" alt="BAL"><div><div class="caption">Hôte de plugins pour le spectacle vivant</div><h1>La Boîte A Live</h1></div></div>
    <p class="lead rv">Vos plugins audio sur scène, sans stress : racks d'effets protégés contre les plantages, snapshots, pilotage MIDI, OSC et timecode, et un lecteur de sons avec cue list et pads.</p>
    <div class="chips rv"><span class="chip" data-ver="bal">Version</span><span class="chip">Windows &amp; Mac</span><span class="chip">Français · English</span><span class="chip">VST3 &amp; AU</span><span class="chip">Open source</span></div>
    <div class="btns rv" style="margin-top:28px"><a class="btn" href="#telecharger">Télécharger BAL</a><a class="btn ghost" href="#telecharger">Code source</a></div>
  </div>
  <figure class="shot rv">{VID_BAL}<figcaption>La vraie interface de BAL : racks, automations, snapshots et lecteur.</figcaption></figure>
</div></header>

<section class="alt"><div class="wrap">
  {show("Racks d'effets", "Des chaînes de plugins qui tiennent la route.", "Chaque rack prend ses entrées, enchaîne ses plugins et part vers ses sorties. Pour un plugin tiers capricieux, activez la sandbox : s'il plante, le son continue.",
        ["VST3 (et AU sur Mac), glisser pour réordonner", "Bypass, mute, solo, gains in / out, dry/wet, traitement parallèle", "Snapshots rappelables en direct, MIDI learn, OSC", "Mode LIVE verrouillé et presets de racks", "Timecode et automations enregistrées en direct"],
        '<div class="grid" style="margin-top:0;grid-template-columns:1fr 1fr">'
        + feat("sliders", "EQ8 · DynEQ4", "Égaliseurs paramétrique et dynamique.")
        + feat("audio", "Comp · MultiComp · BusComp", "Compresseurs, multibande et de bus.")
        + feat("shield", "AntiLarsen · DeFeed", "Anti-larsen, environ 5 ms de latence.")
        + feat("plug", "DeEsser · Gate · Exciter", "Les outils du quotidien, vérifiés par la mesure.")
        + "</div>", "La banque BAL : 10 plugins inclus.")}
  {show("Lecteur audio", "Une cue list et 16 pads, comme en régie son.", "Lancez musiques, ambiances et effets sur les sorties de votre choix. Chaque son a son volume, ses fondus, sa boucle et son enchaînement.",
        ["GO à la barre d'espace", "Forme d'onde avec points d'entrée et de sortie", "Pads en bascule, one-shot ou relance", "Fenêtre séparée pour un second écran"],
        appshot("bal-player.jpg", "Lecteur audio de BAL"), "La cue list, l'inspecteur et les pads.", rev=True)}
  {show("Sous contrôle", "La latence et le processeur, à l'œil.", "Latence de chaque chaîne et du trajet entrée → sortie, charge du processeur par plugin, par chaîne et au total : vous savez toujours où vous en êtes.",
        ["Onglet Performances dédié", "Indicateurs permanents en bas de la fenêtre", "Compensation de latence au choix"],
        appshot("bal-perf.jpg", "Onglet Performances de BAL"), "L'onglet Performances, carte son à 64 échantillons.")}
  {show("Multipiste", "La balance virtuelle, sans les musiciens.", "Enregistrez jusqu'à 64 pistes pendant la balance ou le concert, puis renvoyez-les vers la console comme si le groupe jouait : la balance se fait au calme, sans les musiciens.",
        ["1 à 64 pistes en WAV 24 ou 32 bits", "Nom de chaque piste inscrit dans le fichier", "Relecture vers la console, boucle et marqueurs"],
        appshot("bal-multi.jpg", "Onglet Multipiste de BAL"), "L'onglet Multipiste.", rev=True)}
  {show("Multi-cartes son", "Deux cartes son, zéro clic.", "Utilisez plusieurs cartes son en même temps. Leurs horloges ne sont jamais parfaitement identiques : BAL corrige la dérive en continu, sans clic ni décrochage, même entre 44,1 et 48 kHz.",
        ["ASIO, WASAPI, CoreAudio", "Un moteur par carte son", "Corrections de quelques ppm, inaudibles"],
        BAL_BRIDGE, "Un pont d'horloge entre deux cartes son.")}
</div></section>

<section class="alt" id="telecharger" style="background:var(--bg)"><div class="wrap">
  <div class="dl rv">
    <div class="top"><img class="appicon m" src="assets/brand/bal-icon-128.png" alt="BAL"><h2>Télécharger BAL</h2><span class="ver" data-ver="bal"></span></div>
    <div class="btns" data-downloads="bal"></div>
    {mlinks("manuel-bal.html", "Manuel-BAL-1.7.0.pdf", "BAL")}
    <p class="note">Gratuit et open source (licence AGPLv3). Installation sans droits administrateur. Une session de démo est fournie. Pas de VST2. Interface en français ou en anglais.</p>
    {FIRST_RUN_BAL}
  </div>
</div></section>
""" + remarks("BAL") + FOOT

FAVICON_UNUSED = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect x="2" y="2" width="60" height="60" rx="14" fill="#1b2030" stroke="#3d465d" stroke-width="2"/><text x="32" y="43" text-anchor="middle" font-family="Arial Narrow,Arial,sans-serif" font-weight="700" font-size="28" fill="#f5a623">FAV</text></svg>"""

# ---------------------------------------------------------------- À propos
about = head("À propos · FAV · French AV",
             "FAV · French AV : des techniciens de l'audiovisuel qui créent des logiciels de régie gratuits et open source, et les partagent avec tout le monde.", "home about") + nav("about") + f"""
<header class="hero"><div class="wrap">
  <img class="hero-logo rv" src="assets/brand/fav-logo-640.png" alt="FAV · French AV" width="320" height="184">
  <div class="caption rv">À propos</div>
  <h1 class="rv">Des techniciens,<br><span class="accent">pour les techniciens.</span></h1>
  <p class="lead rv">Issus du monde de l'audiovisuel et de tous horizons, nous sommes des techniciens qui voulons nous faciliter la vie en régie, et partager nos outils avec tout le monde, le plus simplement du monde.</p>
</div></header>

<section class="alt"><div class="wrap">
  <div class="story rv">
    <div class="caption accent">Le projet</div>
    <h2>Un outil nous manque ? On le construit.</h2>
    <p>Son, vidéo, lumière, plateau, événementiel : sur le terrain, on passe notre temps à jongler avec des logiciels trop chers, trop compliqués ou pas pensés pour le direct. Alors nous avons commencé à créer les nôtres, ceux dont nous avions besoin le jour J.</p>
    <p>Puisqu'ils nous rendent service, autant qu'ils servent à tout le monde. Nos logiciels sont <b>gratuits</b>, sans compte ni abonnement, et leur code est <b>ouvert</b> : chacun peut les utiliser, les vérifier et les améliorer.</p>
  </div>
  <div class="grid">
    {feat("globe", "Gratuit pour tous", "Pas de licence, pas d'abonnement, pas de compte à créer. On télécharge, on installe, on travaille.")}
    {feat("plug", "Open source", "Le code de chaque logiciel est public sur GitHub. Il reste libre, et chacun peut proposer des améliorations.")}
    {feat("shield", "Pensé pour le direct", "Des interfaces lisibles dans le noir d'une régie, et la sécurité avant tout : rien ne doit lâcher pendant le show.")}
  </div>
</div></section>

<section><div class="wrap">
  <div class="sec-head rv"><div class="caption">La communauté</div><h2>Plus vous serez nombreux, plus nos logiciels seront forts</h2>
    <p>Chaque utilisateur, chaque bug signalé et chaque idée rendent les outils plus solides pour tout le monde. Voici comment nous aider :</p></div>
  <div class="helps">
    <a class="help rv" href="index.html#telecharger"><b>Utilisez-les</b><span>Téléchargez Point Vidéo et BAL, et emmenez-les sur vos prestations.</span></a>
    <a class="help rv" data-issue="bug"><b>Signalez un bug</b><span>Quelque chose ne marche pas comme prévu ? Dites-le-nous.</span></a>
    <a class="help rv" data-issue="suggestion"><b>Proposez une idée</b><span>Une fonction qui vous manque en régie ? On l'écoute.</span></a>
    <a class="help rv" href="https://www.instagram.com/fav_french.av/" target="_blank" rel="noopener"><b>Partagez</b><span>Suivez @fav_french.av et parlez-en autour de vous.</span></a>
    <a class="help rv" data-gh href="#"><b>Contribuez au code</b><span>Développeur ? Les dépôts GitHub sont ouverts aux contributions.</span></a>
  </div>
</div></section>

<section class="alt"><div class="wrap">
  <div class="made-with rv">
    <div>
      <div class="caption accent">Fabriqué avec</div>
      <h2>French AV <span class="x">x</span> <span class="claude">Claude</span></h2>
      <p>Nos logiciels sont imaginés et testés par French AV, et développés avec Claude, l'intelligence artificielle d'Anthropic. Nous apportons le terrain, les besoins et les retours ; Claude écrit le code avec nous.</p>
    </div>
  </div>
</div></section>

<section class="baguette-sec"><div class="wrap">
  <div class="baguette rv">
    <div class="flag" aria-hidden="true"><i></i><i></i><i></i></div>
    <div>
      <h2>Bien sûr, c'est français.</h2>
      <p class="oui">Oui oui, baguette ! 🥖</p>
      <p>Conçus en France, en français d'abord, et traduits en anglais pour partager au-delà des frontières.</p>
    </div>
  </div>
</div></section>
""" + remarks() + FOOT
(OUT / "a-propos.html").write_text(about, encoding="utf-8")
(OUT / "index.html").write_text(index, encoding="utf-8")
(OUT / "point-video.html").write_text(pv, encoding="utf-8")
(OUT / "bal.html").write_text(bal, encoding="utf-8")
print("ok")
