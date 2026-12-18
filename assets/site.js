/* ================== À RÉGLER ==================
   Les installeurs sont hébergés dans les « Releases » du dépôt GitHub.
   Point Vidéo : release du dépôt point-video (tag de la version, ex. v2.9.2).
   BAL : release « bal » du dépôt BAL.
   Pour publier une nouvelle version : changer "version", "tag" et les noms de fichiers ci-dessous.
   "soon: true" grise un bouton tant que le fichier n'est pas en ligne. */
/* Vérification des mises à jour dans les logiciels : changer aussi updates/bal.json et updates/point-video.json (version + liens). */
const SITE = {
  owner: "Martelwav",
  repo:  "french-av",
  products: {
    pv: {
      version: "3.2.0",
      tag: "v3.2.0",
      repo: "point-video",   // les installeurs sont publiés automatiquement dans la release du dépôt point-video
      files: [
        { os: "win", label: "Windows",           sub: "10 et 11 · 64 bits", file: "Point-Video-3.2.0-Windows.zip" },
        { os: "mac", label: "Mac Apple Silicon", sub: "M1 à M5",            file: "Point-Video-3.2.0-Mac-Apple-Silicon.zip" },
        { os: "mac", label: "Mac Intel",         sub: "Processeur Intel",   file: "Point-Video-3.2.0-Mac-Intel.zip" }
      ],
      source: "https://github.com/Martelwav/point-video", license: "GPLv3"
    },
    bal: {
      version: "1.10.0",
      tag: "bal",
      repo: "BAL",   // les installeurs sont publiés automatiquement par le dépôt BAL (release « bal »)
      files: [
        { os: "win", label: "Windows", sub: "10 et 11 · 64 bits",       file: "BAL-Windows-Setup.exe" },
        { os: "mac", label: "Mac",     sub: "Apple Silicon et Intel",   file: "BAL-Mac.dmg" }
      ],
      source: "https://github.com/Martelwav/BAL", license: "AGPLv3"
    }
  }
};
/* ============================================== */

const ICONS = {
  win: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 5.2 10.2 4v7.3H3zm8.2-1.4L21 2.4v8.9h-9.8zM3 12.7h7.2V20L3 18.8zm8.2 0H21v8.9l-9.8-1.4z"/></svg>',
  mac: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.4 12.6c0-2.4 2-3.5 2.1-3.6-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.9-3.2-.8-1.6 0-3.1 1-4 2.4-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8 1.5 0 1.9.8 3.2.8 1.3 0 2.2-1.2 3-2.4.9-1.4 1.3-2.7 1.3-2.8-.1 0-2.5-1-2.5-4zM14 5.5c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1 .1 2.1-.6 2.8-1.4z"/></svg>',
  code: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m8 6-6 6 6 6M16 6l6 6-6 6"/></svg>',
  list: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/></svg>'
};

const BASE = `https://github.com/${SITE.owner}/${SITE.repo}`;
/* --- langue de la page (fr par défaut, en pour /en/) --- */
const EN = document.documentElement.lang === "en";
const tr = (fr, en) => EN ? en : fr;
const SUB_EN = { "10 et 11 · 64 bits": "10 & 11 · 64-bit", "M1 à M4": "M1 to M4", "Processeur Intel": "Intel processor", "Bientôt disponible": "Coming soon", "Apple Silicon et Intel": "Apple Silicon & Intel" };
const $  = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const rnd = (a, b) => a + Math.random() * (b - a);
const fmt = s => { s = Math.max(0, Math.ceil(s)); return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); };

/* --- versions et boutons de téléchargement --- */
for (const [key, p] of Object.entries(SITE.products)) {
  $$(`[data-ver="${key}"]`).forEach(el => el.textContent = "Version " + p.version);
  const base = p.repo ? `https://github.com/${SITE.owner}/${p.repo}` : BASE;
  $$(`[data-downloads="${key}"]`).forEach(box => {
    let html = p.files.map(f => {
      const href = `${base}/releases/download/${p.tag}/${encodeURIComponent(f.file)}`;
      return `<a class="btn${f.soon ? " off" : ""}" href="${f.soon ? "#" : href}">${ICONS[f.os]}<span>${f.label}<small>${EN ? (SUB_EN[f.sub] || f.sub) : f.sub}</small></span></a>`;
    }).join("");
    if (p.source) html += `<a class="btn ghost" href="${p.source}">${ICONS.code}<span>${tr("Code source", "Source code")}<small>Open source · ${p.license}</small></span></a>`;
    html += `<a class="btn ghost" href="${base}/releases/tag/${p.tag}">${ICONS.list}<span>${tr("Toutes les versions", "All versions")}<small>${tr("Notes et fichiers", "Notes and files")}</small></span></a>`;
    box.innerHTML = html;
  });
}
$$("[data-gh]").forEach(a => a.href = BASE);
$$("[data-issue]").forEach(a => a.href = `${BASE}/issues/new?template=${a.dataset.issue}.yml` + (a.dataset.prod ? `&produit=${encodeURIComponent(a.dataset.prod)}` : ""));
$$("[data-issues]").forEach(a => a.href = `${BASE}/issues`);

/* --- apparition au défilement --- */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: .12 });
$$(".rv").forEach(el => io.observe(el));

/* --- vumètres --- */
function meters() {
  $$(".vu .bar").forEach(b => {
    const cur = parseFloat(b.dataset.v || 40);
    const target = Math.random() < .08 ? rnd(80, 96) : rnd(35, 78);
    const v = cur + (target - cur) * .45;
    b.dataset.v = v;
    b.style.setProperty("--l", v.toFixed(1) + "%");
  });
  $$(".bal-rack .m div").forEach(d => d.style.setProperty("--l", rnd(30, 85).toFixed(0) + "%"));
}
setInterval(meters, 110);

/* =========================================================
   Point Vidéo : fenêtre principale (cue list, GO, fondu)
   ========================================================= */
function pvMain(root) {
  const CUES = EN ? [
    { t: "Opening – jingle", s: "ProRes 4444 · loop ×1", d: 14, c: "#f5a623", sc: 0 },
    { t: "Holding logo", s: "Image · 1 s fade", d: 10, c: "#9b7bff", sc: 3 },
    { t: "Speaker 1 – lower third", s: "H.264 · 0.5 s fade", d: 12, c: "#4c8dff", sc: 1 },
    { t: "Presentation clip", s: "HEVC · follow on", d: 16, c: "#3ecf8e", sc: 2 },
    { t: "Break – countdown", s: "Countdown 15:00", d: 11, c: "#e5484d", sc: 4 },
    { t: "Back to stage", s: "MXF · fade to black", d: 13, c: "#f5a623", sc: 0 }
  ] : [
    { t: "Ouverture – jingle", s: "ProRes 4444 · boucle ×1", d: 14, c: "#f5a623", sc: 0 },
    { t: "Logo d'attente", s: "Image · fondu 1 s", d: 10, c: "#9b7bff", sc: 3 },
    { t: "Intervenant 1 – titrage", s: "H.264 · fondu 0,5 s", d: 12, c: "#4c8dff", sc: 1 },
    { t: "Clip de présentation", s: "HEVC · enchaîner", d: 16, c: "#3ecf8e", sc: 2 },
    { t: "Pause – compte à rebours", s: "Compte à rebours 15:00", d: 11, c: "#e5484d", sc: 4 },
    { t: "Retour plateau", s: "MXF · fondu au noir", d: 13, c: "#f5a623", sc: 0 }
  ];
  const NOTES = EN ? ["Wait for the stage manager's cue", "Go at the end of the applause", "Go on “thank you”", "Kill the music first", "Check wireless mic 2", "Last cue of this part"]
    : ["Attendre le signal du régisseur", "Lancer à la fin des applaudissements", "Top départ sur « merci »", "Couper la musique avant", "Vérifier le micro HF 2", "Dernier cue de la partie"];
  const list = $(".pv-list", root), pgm = $(".pv-mon.pgm .scr", root), pvw = $(".pv-mon.pvw .scr", root);
  const tc = $(".pv-remain .tc", root), prog = $(".pv-prog div", root), go = $(".pv-go", root), note = $(".pv-note span", root);
  list.innerHTML = `<div class="pv-row sep">${tr("Partie 1 · Accueil", "Part 1 · Welcome")}</div>` + CUES.map((c, i) =>
    `<div class="pv-row" data-i="${i}"><span class="tag" style="background:${c.c}"></span><span class="n">${i + 1}</span><span class="t">${c.t}<small>${c.s}</small></span><span class="d">${fmt(c.d)}</span></div>`).join("");
  const rows = $$(".pv-row[data-i]", list);
  let cur = -1, t0 = 0;
  const scene = (box, i) => { const el = document.createElement("div"); el.className = "scene s" + CUES[i].sc; el.innerHTML = '<div class="drift"></div>'; el.style.opacity = 0; box.appendChild(el); requestAnimationFrame(() => requestAnimationFrame(() => el.style.opacity = 1)); setTimeout(() => { while (box.children.length > 1) box.firstChild.remove(); }, 1000); };
  function fire() {
    cur = (cur + 1) % CUES.length;
    go.classList.add("hit"); setTimeout(() => go.classList.remove("hit"), 160);
    rows.forEach((r, i) => { r.classList.toggle("play", i === cur); r.classList.toggle("next", i === (cur + 1) % CUES.length); r.classList.toggle("done", i < cur); });
    scene(pgm, cur); scene(pvw, (cur + 1) % CUES.length);
    note.textContent = NOTES[(cur + 1) % NOTES.length];
    t0 = performance.now();
  }
  function tick(now) {
    if (cur >= 0) {
      const c = CUES[cur], el = (now - t0) / 1000, rem = c.d - el;
      const shownLen = c.d * 15; // on affiche une durée « réaliste »
      const shownRem = rem / c.d * shownLen;
      tc.textContent = fmt(shownRem);
      tc.classList.toggle("warn", rem < c.d * .35 && rem >= c.d * .15);
      tc.classList.toggle("crit", rem < c.d * .15);
      prog.style.width = Math.min(100, el / c.d * 100) + "%";
      $(".pv-row.play .d", list) && ($(".pv-row.play .d", list).textContent = fmt(shownRem));
      if (rem <= 0) { rows[cur].querySelector(".d").textContent = fmt(shownLen); fire(); }
    }
    requestAnimationFrame(tick);
  }
  rows.forEach(r => r.querySelector(".d").textContent = fmt(CUES[r.dataset.i].d * 15));
  setTimeout(fire, 600); requestAnimationFrame(tick);
  // GO « appuyé » plus tôt de temps en temps : enchaînement manuel
  setInterval(() => { if (cur >= 0 && (performance.now() - t0) / 1000 > CUES[cur].d * .55 && Math.random() < .35) { rows[cur].querySelector(".d").textContent = fmt(CUES[cur].d * 15); fire(); } }, 2500);
}

/* --- pads (Point Vidéo et BAL) --- */
function padsAnim(root, names, colors, keys) {
  root.innerHTML = names.map((n, i) => `<div class="pad" style="--c:${colors[i % colors.length]}"><span class="k">${keys[i]}</span><span class="t">${n}</span><span class="p"></span></div>`).join("");
  const pads = $$(".pad", root);
  setInterval(() => {
    const p = pads[Math.floor(Math.random() * pads.length)];
    if (p.classList.contains("on")) return;
    p.classList.add("on");
    const bar = $(".p", p), dur = rnd(1800, 4200), t0 = performance.now();
    (function step(now) { const k = (now - t0) / dur; bar.style.width = Math.min(100, k * 100) + "%"; if (k < 1) requestAnimationFrame(step); else { p.classList.remove("on"); bar.style.width = 0; } })(t0);
  }, 900);
}

/* --- retour plateau --- */
function stageReturn(root) {
  const big = $(".big", root), clock = $(".clock", root), msg = $(".msg", root);
  const MSG = EN ? ["5 minutes left", "Audience questions", "Please wrap up"] : ["Il reste 5 minutes", "Questions du public", "Conclure, s'il vous plaît"];
  let rem = 7 * 60 + 12, m = 0;
  setInterval(() => {
    rem = rem <= 0 ? 7 * 60 + 12 : rem - 7;
    big.textContent = fmt(rem);
    big.classList.toggle("warn", rem < 180 && rem >= 60); big.classList.toggle("crit", rem < 60);
    const d = new Date(); clock.textContent = d.toLocaleTimeString(EN ? "en-GB" : "fr-FR", { hour: "2-digit", minute: "2-digit" });
  }, 400);
  setInterval(() => {
    msg.textContent = MSG[m++ % MSG.length];
    let n = 0; const b = setInterval(() => { msg.classList.toggle("on"); if (++n > 7) { clearInterval(b); msg.classList.add("on"); setTimeout(() => msg.classList.remove("on"), 2200); } }, 260);
  }, 6500);
}

/* =========================================================
   BAL
   ========================================================= */
function eqCurve(svg, phase) {
  const w = 100, h = 40; let d = "M0 " + h / 2;
  for (let x = 0; x <= w; x += 2) {
    const y = h / 2 - 9 * Math.exp(-Math.pow((x - 22) / 9, 2)) * Math.cos(phase) + 7 * Math.exp(-Math.pow((x - 62) / 12, 2)) * Math.sin(phase * .7 + 1) - 5 * Math.exp(-Math.pow((x - 88) / 8, 2));
    d += ` L${x} ${y.toFixed(2)}`;
  }
  svg.innerHTML = `<path d="${d} L100 40 L0 40Z" fill="rgba(106,140,255,.18)"/><path d="${d}" fill="none" stroke="#8f86ff" stroke-width="1.4" vector-effect="non-scaling-stroke"/><line x1="0" y1="20" x2="100" y2="20" stroke="#2c3447" stroke-width=".5" vector-effect="non-scaling-stroke"/>`;
}
function grBars(svg) {
  let s = ""; for (let i = 0; i < 18; i++) { const v = rnd(4, 30); s += `<rect x="${i * 5.6 + .6}" y="0" width="4" height="${v.toFixed(1)}" fill="#f5a623" opacity=".85"/>`; }
  svg.innerHTML = s;
}
function spectrum(svg) {
  let d = "M0 40"; for (let x = 0; x <= 100; x += 3) d += ` L${x} ${(40 - (26 * Math.exp(-x / 55) + rnd(2, 10))).toFixed(1)}`;
  svg.innerHTML = `<path d="${d} L100 40Z" fill="rgba(76,141,255,.22)" stroke="#4c8dff" stroke-width="1" vector-effect="non-scaling-stroke"/>`
    + `<line x1="${rnd(40, 80).toFixed(0)}" y1="0" x2="${rnd(40, 80).toFixed(0)}" y2="40" stroke="#e5484d" stroke-width="1.5" vector-effect="non-scaling-stroke"/>`;
}
function balRack(root) {
  let ph = 0;
  const eq = $$(".gfx.eq svg", root), gr = $$(".gfx.gr svg", root), sp = $$(".gfx.sp svg", root);
  setInterval(() => { ph += .08; eq.forEach(s => eqCurve(s, ph)); }, 90);
  setInterval(() => { gr.forEach(grBars); sp.forEach(spectrum); }, 140);
  setInterval(() => $$(".slot .cpu", root).forEach(c => c.textContent = rnd(.4, 3.8).toFixed(1) + " %"), 900);
  // snapshots
  const snaps = $$(".snaps span", root); let k = 0;
  setInterval(() => { snaps.forEach((s, i) => s.classList.toggle("on", i === k)); k = (k + 1) % snaps.length; }, 2600);
  // sandbox : un plugin tiers plante, le son continue, il redémarre
  const crash = $(".slot.can-crash", root);
  if (crash) setInterval(() => { crash.classList.add("crash"); setTimeout(() => crash.classList.remove("crash"), 2600); }, 9000);
  // timecode
  const tc = $(".tcbox", root); let f = 0, base = 3600 * 1 + 60 * 12;
  setInterval(() => { f++; if (f >= 25) { f = 0; base++; } tc.textContent = [Math.floor(base / 3600), Math.floor(base / 60) % 60, base % 60, f].map(n => String(n).padStart(2, "0")).join(":"); }, 40);
}

function balPlayer(root) {
  // forme d'onde
  const cv = $(".wave canvas", root), ctx = cv.getContext("2d");
  const W = cv.width = 600, H = cv.height = 148;
  const pts = []; let seed = 7; const r = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
  for (let x = 0; x < W; x += 2) { const env = .35 + .65 * Math.abs(Math.sin(x / 60) * Math.sin(x / 23 + 1)); pts.push(env * (.4 + .6 * r())); }
  ctx.fillStyle = "#4c8dff";
  pts.forEach((v, i) => { const h = v * H * .44; ctx.fillRect(i * 2, H / 2 - h, 1.4, h * 2); });
  const inM = $(".mk.mi", root), outM = $(".mk.mo", root), ph = $(".wave .ph", root), shL = $(".shade.l", root), shR = $(".shade.r", root);
  let a = .12, b = .82, t = a;
  setInterval(() => {
    a = rnd(.06, .3); b = rnd(.62, .94);
    inM.style.left = a * 100 + "%"; outM.style.left = b * 100 + "%";
    shL.style.left = 0; shL.style.width = a * 100 + "%"; shR.style.left = b * 100 + "%"; shR.style.right = 0;
    t = a;
  }, 6000);
  inM.style.left = a * 100 + "%"; outM.style.left = b * 100 + "%"; shL.style.left = 0; shL.style.width = a * 100 + "%"; shR.style.left = b * 100 + "%"; shR.style.right = 0;
  setInterval(() => { t += .004; if (t > b) t = a; ph.style.left = t * 100 + "%"; }, 30);
  // cue list
  const cues = $$(".cue", root); let c = 0;
  setInterval(() => { cues.forEach((q, i) => { q.classList.toggle("play", i === c); q.classList.toggle("sb", i === (c + 1) % cues.length); }); c = (c + 1) % cues.length; }, 3200);
}

function perfAnim(root) {
  const rows = $$(".perf-row", root), tot = $(".perf-tot .v", root);
  function up() {
    let s = 0;
    rows.forEach(r => { const v = rnd(+r.dataset.min, +r.dataset.max); s += v; $(".bar div", r).style.setProperty("--w", Math.min(100, v * 4) + "%"); $("span", r).textContent = v.toFixed(1) + " %"; });
    tot.textContent = s.toFixed(1) + " %";
  }
  up(); setInterval(up, 1200);
}

function bridgeAnim(root) {
  const ppm = $(".ppm", root);
  setInterval(() => ppm.textContent = (rnd(-1, 1) > 0 ? "+" : "−") + rnd(8, 42).toFixed(1) + " ppm", 1000);
}

/* --- aperçus réduits à la largeur de leur cadre --- */
function fit() { $$(".fit").forEach(f => { const w = f.firstElementChild; const k = f.clientWidth / 760; w.style.transform = `scale(${k})`; }); }
addEventListener("resize", fit); fit();

/* --- démarrage --- */
$$("[data-anim]").forEach(el => {
  const a = el.dataset.anim;
  if (a === "pv-main") pvMain(el);
  if (a === "pv-pads") padsAnim(el, EN ? ["Jingle", "Applause", "Logo", "Countdown", "Title 1", "Title 2", "End video", "Black", "Holding", "Bonus"] : ["Jingle", "Applause", "Logo", "Countdown", "Titre 1", "Titre 2", "Vidéo fin", "Noir", "Attente", "Bonus"], ["#f5a623", "#4c8dff", "#3ecf8e", "#e5484d", "#9b7bff"], ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]);
  if (a === "bal-pads") padsAnim(el, EN ? ["Applause", "Intro", "Sting", "Laugh", "Door", "Rain", "Thunder", "Click", "Jingle", "Outro", "Wind", "Crowd", "Gong", "Beep", "Bell", "Fanfare"] : ["Applause", "Intro", "Sting", "Rire", "Porte", "Pluie", "Tonnerre", "Clic", "Jingle", "Outro", "Vent", "Foule", "Gong", "Bip", "Cloche", "Fanfare"], ["#e5484d", "#f5a623", "#4c8dff", "#3ecf8e"], [..."123456789"].concat(["10", "11", "12", "13", "14", "15", "16"]));
  if (a === "stage") stageReturn(el);
  if (a === "bal-rack") balRack(el);
  if (a === "bal-player") balPlayer(el);
  if (a === "perf") perfAnim(el);
  if (a === "bridge") bridgeAnim(el);
});

/* --- manuels : rubrique en cours dans le sommaire --- */
{
  const links = $$(".mtoc a");
  if (links.length) {
    const map = new Map(links.map(a => [a.getAttribute("href").slice(1), a]));
    const spy = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { links.forEach(a => a.classList.remove("on")); const a = map.get(e.target.id); a && a.classList.add("on"); }
    }), { rootMargin: "-20% 0px -70% 0px" });
    $$(".manual-text h2[id]").forEach(h => spy.observe(h));
  }
}
