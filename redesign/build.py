#!/usr/bin/env python3
"""Builds the two preview pages (studio home + Whole in One) from one shared style and one shared
language switch, so both pages stay in step. Output: index.html and wholeinone/index.html."""
import json, pathlib

ROOT = pathlib.Path(__file__).parent

CSS = r"""
/* VOICE  a one-person studio, calm and sure of its craft; the statue speaks before the words do
   IDEA   chiselled out of stone: the brand's sculptor carving himself is the home page; the app shown whole and clean
   PICTURE the low-poly gold statue on bare white; real app screens in thin, true-to-life phones on one flat yellow field
   COLOUR white ground, near-black ink, the app's yellow as one flat field, a faint lavender only in the top bar
   TYPE   Sora throughout (the brand font): 700 for titles, 600 spaced capitals for the wordmark, 400 for text
   LAYOUT studio home: statue hero, the name, apps, in the works, the studio, contact. App page: its own story */
:root{color-scheme:light dark;
  --bg:light-dark(#ffffff,#0f1013);--ink:light-dark(#111216,#f2f1ec);--soft:light-dark(#585b66,#a8aab3);
  --line:light-dark(#e8e7e2,#25272d);--card:light-dark(#f7f6f2,#16181c);
  --bar:light-dark(#f6f4fb,#16141d);--bar-line:light-dark(#e7e2f4,#2a2537);--bar-ink:light-dark(#4b4560,#bdb6d3);
  --yel:#ffd43b;--yel-ink:#1b1a12;--btn:light-dark(#111216,#f2f1ec);--btn-ink:light-dark(#ffffff,#111216)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:84px;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 Sora,system-ui,sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}
a{color:inherit}
.wrap{max-width:1200px;margin:0 auto}
.band{padding:clamp(56px,8vw,120px) max(5vw,18px)}
h1,h2,h3{font-family:Sora,sans-serif;letter-spacing:-.03em;line-height:1.06;margin:0;text-wrap:balance;font-weight:700}
h1{font-size:clamp(44px,7vw,96px)}
h2{font-size:clamp(30px,4vw,50px);max-width:20ch}
h3{font-size:19px;letter-spacing:-.01em;line-height:1.25;font-weight:600}
p{margin:0}
.lede{font-size:clamp(16px,1.45vw,19px);color:var(--soft);max-width:48ch;margin-top:20px;text-wrap:pretty}
.kicker{font-size:13px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--soft);margin-bottom:18px}
.muted{color:var(--soft)}
/* top bar: a faint lavender */
.nav{position:sticky;top:0;z-index:10;background:color-mix(in srgb,var(--bar) 92%,transparent);backdrop-filter:blur(14px);border-bottom:1px solid var(--bar-line)}
.nav .wrap{display:flex;align-items:center;gap:24px;padding:12px max(5vw,18px);flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;font:600 16px Sora,sans-serif;letter-spacing:.24em}
.brand img{height:34px;width:auto}
.mark-w{display:none}
@media (prefers-color-scheme:dark){.mark-b{display:none}.mark-w{display:block}}
:root[data-theme=light] .mark-b{display:block}:root[data-theme=light] .mark-w{display:none}
:root[data-theme=dark] .mark-b{display:none}:root[data-theme=dark] .mark-w{display:block}
.links{display:flex;gap:22px;align-items:center;margin-left:auto;flex-wrap:wrap}
.links a{text-decoration:none;font-size:14.5px;font-weight:500;color:var(--bar-ink);padding:6px 0;border-bottom:2px solid transparent}
.links a:hover{color:var(--ink)}
.links a[aria-current=page]{color:var(--ink);border-bottom-color:var(--yel)}
.lang{display:flex;gap:2px;padding:3px;border-radius:999px;border:1px solid var(--bar-line);background:var(--bg)}
.lang button{font:600 12.5px Sora,sans-serif;letter-spacing:.06em;border:0;background:transparent;color:var(--bar-ink);padding:6px 10px;border-radius:999px;cursor:pointer;min-height:32px}
.lang button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 24px;border-radius:999px;font:600 15px Sora,sans-serif;text-decoration:none;border:1.5px solid var(--btn);background:var(--btn);color:var(--btn-ink);transition:transform .15s}
.btn:hover{transform:translateY(-1px)}
.btn.ghost{background:transparent;color:var(--ink)}
.btn.sm{min-height:40px;padding:0 18px;font-size:14px}
:focus-visible{outline:3px solid var(--yel);outline-offset:3px}
.row{display:flex;gap:12px;flex-wrap:wrap;margin-top:32px}
.pill{display:inline-flex;align-items:center;gap:8px;font-size:13.5px;font-weight:500;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:var(--bg)}
.pill i{width:8px;height:8px;border-radius:50%;background:#2fb36b}
/* a phone: thin true-to-life bezel, the screenshot whole */
.phone{width:var(--w,250px);flex:none;padding:calc(var(--w,250px)*.028);border-radius:calc(var(--w,250px)*.165);background:#0b0b0d;
  box-shadow:0 0 0 1px #9a9ca3,0 0 0 2px #2a2b30,0 28px 56px -18px rgba(30,26,0,.38),0 8px 18px -8px rgba(30,26,0,.25)}
.phone img{width:100%;height:auto;aspect-ratio:640/1387;object-fit:contain;border-radius:calc(var(--w,250px)*.138);background:#f2f3f7}
/* footer */
footer .wrap{display:grid;grid-template-columns:minmax(0,1.4fr) repeat(3,minmax(0,1fr));gap:32px}
footer h4{font:600 13px Sora,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--soft);margin:0 0 14px}
footer ul{list-style:none;padding:0;margin:0;display:grid;gap:8px;font-size:15px}
footer a{text-decoration:none}footer a:hover{text-decoration:underline}
.legal{border-top:1px solid var(--line);margin-top:48px;padding-top:20px;color:var(--soft);font-size:13.5px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
@media(max-width:900px){footer .wrap{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.links a:not(.keep){display:none}.links{gap:12px}.brand{letter-spacing:.16em}}
"""

HOME_CSS = r"""
.hero{padding-top:clamp(32px,5vw,72px);padding-bottom:clamp(32px,5vw,64px)}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,64px);align-items:center}
.statue{position:relative;justify-self:center;width:min(100%,520px)}
.statue::after{content:"";position:absolute;left:8%;right:8%;bottom:-2%;height:9%;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.18),transparent);z-index:-1}
.statue img{width:100%;height:auto}
@media (prefers-reduced-motion:no-preference){.statue img{animation:carve 1.1s cubic-bezier(.2,.8,.2,1) both}@keyframes carve{from{opacity:0;translate:0 24px;filter:blur(6px)}to{opacity:1;translate:0 0;filter:none}}}
.name{border-block:1px solid var(--line);padding:clamp(40px,6vw,80px) max(5vw,18px)}
.name .wrap{display:grid;gap:clamp(24px,3vw,40px)}
.name .txt{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:start}
.name .txt .lede{margin-top:0}
.word{font:700 clamp(40px,11vw,150px)/1 Sora,sans-serif;letter-spacing:.05em;white-space:nowrap;margin:0}
.word span{color:light-dark(#d2d0c8,#3a3c43);font-weight:300}
.word b{font-weight:700}
.apps{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:0;border:1px solid var(--line);border-radius:28px;overflow:hidden;margin-top:44px}
.apps .txt{padding:clamp(28px,4vw,56px)}
.appname{display:flex;align-items:center;gap:16px;margin-bottom:24px}
.appname img{width:64px;height:64px;border-radius:15px}
.appname b{display:block;font-size:22px;font-weight:700;letter-spacing:-.02em}
.apps .pic{background:var(--yel);display:flex;justify-content:center;align-items:center;padding:clamp(28px,4vw,48px)}
.works{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:18px;margin-top:44px}
.work{border:1px solid var(--line);border-radius:22px;padding:26px;display:flex;flex-direction:column;gap:10px;min-height:210px}
.when{font-size:13px;font-weight:600;color:var(--soft);letter-spacing:.04em}
.work p{color:var(--soft);font-size:15px}
.work .btn{margin-top:auto;align-self:flex-start}
.studio{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(32px,5vw,80px);align-items:start}
.facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:22px;overflow:hidden}
.facts div{background:var(--bg);padding:24px}
.facts b{display:block;font:700 clamp(34px,4vw,48px)/1 Sora,sans-serif;letter-spacing:-.03em;margin-bottom:6px}
.facts span{color:var(--soft);font-size:14.5px}
.close{background:#0f1013;color:#f2f1ec}
.close .wrap{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:clamp(24px,4vw,56px);align-items:center}
.close img{height:clamp(110px,12vw,160px);width:auto}
.close p{color:#b9bac2;margin-top:14px;max-width:46ch}
.close .btn{background:#f2f1ec;border-color:#f2f1ec;color:#111216}
.close .btn.ghost{background:transparent;color:#f2f1ec}
@media(max-width:900px){.hero .wrap,.name .txt,.apps,.studio{grid-template-columns:minmax(0,1fr)}.statue{width:min(78%,420px);order:-1}.close .wrap{grid-template-columns:minmax(0,1fr)}.close img{height:110px}}
@media(max-width:600px){.word{letter-spacing:.02em}.facts b{font-size:32px}}
"""

APP_CSS = r"""
.hero{padding-bottom:0}
.hero .top{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:40px;align-items:end}
.appname{display:flex;align-items:center;gap:16px;margin-bottom:28px}
.appname img{width:72px;height:72px;border-radius:17px}
.appname b{display:block;font-size:20px;font-weight:700}
.status{display:flex;gap:10px;flex-wrap:wrap;margin-top:24px}
.stage{margin-top:clamp(40px,5vw,72px);background:var(--yel);border-radius:32px;padding:clamp(28px,5vw,64px) 16px;display:flex;justify-content:center;align-items:flex-end;gap:clamp(14px,3vw,44px)}
.stage .phone{--w:clamp(150px,20vw,260px)}
.stage .mid{--w:clamp(170px,23vw,300px)}
@media (prefers-reduced-motion:no-preference){.stage .phone{animation:rise .8s cubic-bezier(.2,.8,.2,1) both}.stage .phone:nth-child(1){animation-delay:.08s}.stage .phone:nth-child(3){animation-delay:.16s}@keyframes rise{from{translate:0 40px;opacity:0}to{translate:0 0;opacity:1}}}
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,5vw,80px);align-items:center}
.ticks{list-style:none;padding:0;margin:28px 0 0;display:grid;gap:16px}
.ticks li{display:grid;grid-template-columns:28px minmax(0,1fr);gap:14px;align-items:start}
.ticks li::before{content:"";width:24px;height:24px;border-radius:7px;background:var(--yel) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12.5l4 4 8-9' fill='none' stroke='%231b1a12' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/18px no-repeat;margin-top:2px}
.ticks b{font-weight:600}
.pair{display:flex;justify-content:center;gap:clamp(14px,2.5vw,32px);align-items:flex-start}
.pair .phone{--w:clamp(150px,19vw,250px)}
.pair .phone:last-child{margin-top:48px}
/* twelve lists, 4 x 3, each with its colour from the app */
.lists{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:24px;overflow:hidden;margin-top:44px}
.lists div{background:var(--bg);padding:24px 24px 26px}
.lists h3{display:flex;align-items:center;gap:10px;margin-bottom:8px}
.lists h3::before{content:"";width:5px;height:22px;border-radius:3px;background:var(--c);flex:none}
.lists p{color:var(--soft);font-size:14.5px;line-height:1.55}
.lists div{--c:var(--cl)}
@media (prefers-color-scheme:dark){.lists div{--c:var(--cd)}}
:root[data-theme=light] .lists div{--c:var(--cl)}:root[data-theme=dark] .lists div{--c:var(--cd)}
/* inner circle: ripples out of the app's own circle */
.circle{background:var(--card)}
.ripples{position:relative;width:min(100%,520px);aspect-ratio:1;margin-inline:auto}
.ripples .r{position:absolute;inset:var(--i);border-radius:50%;border:1.5px solid color-mix(in srgb,var(--yel) 70%,var(--ink) 8%);background:color-mix(in srgb,var(--yel) var(--f),transparent)}
.ripples .core{position:absolute;inset:39%;border-radius:24%;overflow:hidden;box-shadow:0 18px 40px -14px rgba(40,30,0,.4)}
.ripples .core img{width:100%;height:100%}
.ripples .tag{position:absolute;transform:translate(-50%,-50%);font-size:13.5px;font-weight:600;padding:7px 14px;border-radius:999px;background:var(--bg);border:1px solid var(--line);white-space:nowrap;box-shadow:0 6px 16px -8px rgba(0,0,0,.2)}
@media (prefers-reduced-motion:no-preference){.ripples .wave{position:absolute;inset:36%;border-radius:50%;border:2px solid var(--yel);animation:wave 4.5s cubic-bezier(.2,.6,.3,1) infinite}.ripples .wave.b{animation-delay:1.5s}.ripples .wave.c{animation-delay:3s}@keyframes wave{from{inset:36%;opacity:.9}to{inset:0%;opacity:0}}}
.flow{display:grid;gap:12px;margin-top:32px}
.step{display:grid;grid-template-columns:40px minmax(0,1fr);gap:16px;align-items:start;background:var(--bg);border:1px solid var(--line);border-radius:18px;padding:16px 18px}
.step span{width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--yel);color:var(--yel-ink);font-weight:700}
.step p{color:var(--soft);font-size:14.5px;margin-top:2px}
.note{font-size:13.5px;color:var(--soft);margin-top:16px}
.help{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:40px}
.help a{display:block;text-decoration:none;border:1px solid var(--line);border-radius:22px;padding:24px}
.help a:hover{border-color:var(--ink)}
.help p{color:var(--soft);font-size:15px;margin-top:6px}
@media(max-width:1000px){.lists{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:900px){.hero .top,.split{grid-template-columns:minmax(0,1fr)}.help{grid-template-columns:minmax(0,1fr)}}
@media(max-width:700px){.lists{grid-template-columns:repeat(2,minmax(0,1fr))}.stage .side{display:none}.stage .mid{--w:min(64vw,280px)}}
@media(max-width:420px){.lists{grid-template-columns:minmax(0,1fr)}.ripples .tag{font-size:12px;padding:5px 10px}}
"""

LANG_JS = r"""
(() => {
  const DICT = __DICT__;
  const LANGS = ['en', 'fr', 'es'];
  const html = document.documentElement;
  const pick = () => {
    try { const s = localStorage.getItem('slfmd-lang'); if (LANGS.includes(s)) return s; } catch (e) {}
    const n = (navigator.language || 'en').slice(0, 2);
    return LANGS.includes(n) ? n : 'en';
  };
  const apply = (l) => {
    html.lang = l;
    document.querySelectorAll('[data-i]').forEach((el) => {
      const e = DICT[el.dataset.i];
      if (!e) return;
      const v = e[l] ?? e.en;
      if (el.dataset.attr) el.setAttribute(el.dataset.attr, v); else el.innerHTML = v;
    });
    document.querySelectorAll('.lang button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.l === l)));
    if (DICT._title) document.title = DICT._title[l] ?? DICT._title.en;
  };
  document.querySelectorAll('.lang button').forEach((b) => b.addEventListener('click', () => {
    try { localStorage.setItem('slfmd-lang', b.dataset.l); } catch (e) {}
    apply(b.dataset.l);
  }));
  apply(pick());
})();
"""

def page(title, css, body, dic, prefix=''):
    fonts = ''.join(f"@font-face{{font-family:Sora;font-style:normal;font-weight:{w};font-display:swap;src:url({prefix}fonts/sora-{w}.woff2) format('woff2')}}" for w in (300, 400, 500, 600, 700))
    js = LANG_JS.replace('__DICT__', json.dumps(dic, ensure_ascii=False))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>{fonts}{CSS}{css}</style>
</head>
<body>
{body}
<script>{js}</script>
</body>
</html>
"""

def nav(prefix, here):
    cur = lambda k: ' aria-current="page"' if k == here else ''
    return f"""<header class="nav"><div class="wrap">
  <a class="brand" href="{prefix}index.html" aria-label="SLFMD.AI"><img class="mark-b" src="{prefix}img/mark-black.webp" alt=""><img class="mark-w" src="{prefix}img/mark-white.webp" alt="">SLFMD.AI</a>
  <nav class="links" aria-label="Main">
    <a href="{prefix}index.html"{cur('studio')} data-i="nav.studio">Studio</a>
    <a class="keep" href="{prefix}wholeinone/index.html"{cur('app')}>Whole in One</a>
    <a href="{prefix}index.html#works" data-i="nav.works">In the works</a>
    <a href="{prefix}index.html#contact" data-i="nav.contact">Contact</a>
    <div class="lang" role="group" aria-label="Language"><button data-l="en" aria-pressed="true">EN</button><button data-l="fr" aria-pressed="false">FR</button><button data-l="es" aria-pressed="false">ES</button></div>
  </nav>
</div></header>"""

def footer(prefix):
    return f"""<footer class="band"><div class="wrap">
  <div><a class="brand" href="{prefix}index.html"><img class="mark-b" src="{prefix}img/mark-black.webp" alt=""><img class="mark-w" src="{prefix}img/mark-white.webp" alt="">SLFMD.AI</a><p class="muted" style="margin-top:16px;max-width:30ch;font-size:15px" data-i="f.tag">Self-made software from Barcelona.</p></div>
  <div><h4 data-i="f.apps">Apps</h4><ul><li><a href="{prefix}wholeinone/index.html">Whole in One</a></li><li><a href="{prefix}wholeinone/support/" data-i="f.help">Help</a></li><li><a href="{prefix}wholeinone/privacy/" data-i="f.privacy">Privacy</a></li></ul></div>
  <div><h4 data-i="f.studio">Studio</h4><ul><li><a href="{prefix}index.html#story" data-i="f.about">About</a></li><li><a href="{prefix}index.html#works" data-i="nav.works">In the works</a></li><li><a href="{prefix}terms/" data-i="f.terms">Terms of use</a></li></ul></div>
  <div><h4 data-i="f.connect">Connect</h4><ul><li><a href="{prefix}contact/" data-i="nav.contact">Contact</a></li><li><a href="https://www.instagram.com/slfmd.app/">Instagram</a></li><li><a href="https://ko-fi.com/slfmdai" data-i="f.coffee">Buy me a coffee</a></li></ul></div>
</div>
<div class="wrap legal"><span data-i="f.legal">© 2026 SLFMD.AI · Made in Barcelona by Ariel</span></div>
</footer>"""

COMMON = {
  "nav.studio": {"en": "Studio", "fr": "Studio", "es": "Estudio"},
  "nav.works": {"en": "In the works", "fr": "En chantier", "es": "En el taller"},
  "nav.contact": {"en": "Contact", "fr": "Contact", "es": "Contacto"},
  "f.tag": {"en": "Self-made software from Barcelona.", "fr": "Des logiciels faits main, depuis Barcelone.", "es": "Software hecho a mano, desde Barcelona."},
  "f.apps": {"en": "Apps", "fr": "Apps", "es": "Apps"},
  "f.help": {"en": "Help", "fr": "Aide", "es": "Ayuda"},
  "f.privacy": {"en": "Privacy", "fr": "Confidentialité", "es": "Privacidad"},
  "f.studio": {"en": "Studio", "fr": "Studio", "es": "Estudio"},
  "f.about": {"en": "About", "fr": "À propos", "es": "Sobre el estudio"},
  "f.terms": {"en": "Terms of use", "fr": "Conditions d'utilisation", "es": "Condiciones de uso"},
  "f.connect": {"en": "Connect", "fr": "Suivre", "es": "Seguir"},
  "f.coffee": {"en": "Buy me a coffee", "fr": "M'offrir un café", "es": "Invítame a un café"},
  "f.legal": {"en": "© 2026 SLFMD.AI · Made in Barcelona by Ariel", "fr": "© 2026 SLFMD.AI · Fait à Barcelone par Ariel", "es": "© 2026 SLFMD.AI · Hecho en Barcelona por Ariel"},
}

# ---------------------------------------------------------------- studio home
HOME_DICT = {**COMMON,
  "_title": {"en": "SLFMD.AI · Self-made software", "fr": "SLFMD.AI · Des logiciels faits main", "es": "SLFMD.AI · Software hecho a mano"},
  "h.kicker": {"en": "A one-person studio · Barcelona", "fr": "Un studio d'une personne · Barcelone", "es": "Un estudio de una persona · Barcelona"},
  "h.lede": {"en": "A sculptor carving himself out of the stone. That is the studio: one person shaping his own tools, by hand, with AI as the chisel.",
             "fr": "Un sculpteur qui se taille lui-même dans la pierre. C'est le studio : une seule personne qui façonne ses propres outils, à la main, avec l'IA pour burin.",
             "es": "Un escultor que se talla a sí mismo en la piedra. Eso es el estudio: una sola persona que da forma a sus propias herramientas, a mano, con la IA como cincel."},
  "h.apps": {"en": "See the apps", "fr": "Voir les apps", "es": "Ver las apps"},
  "h.story": {"en": "The story", "fr": "L'histoire", "es": "La historia"},
  "n.title": {"en": "The name, carved down.", "fr": "Le nom, taillé à l'os.", "es": "El nombre, tallado hasta el hueso."},
  "n.lede": {"en": "SLFMD is self-made with the vowels chiselled away. What is left is the shape: small tools, made by one person, polished until they are worth sharing.",
             "fr": "SLFMD, c'est self-made sans ses voyelles, parties sous le burin. Il reste la forme : de petits outils, faits par une seule personne, polis jusqu'à valoir la peine d'être partagés.",
             "es": "SLFMD es self-made sin sus vocales, que cayeron bajo el cincel. Queda la forma: pequeñas herramientas, hechas por una sola persona, pulidas hasta que merecen compartirse."},
  "a.title": {"en": "Apps.", "fr": "Les apps.", "es": "Las apps."},
  "a.lede": {"en": "Each one starts as a tool I needed myself.", "fr": "Chacune commence par un outil dont j'avais besoin.", "es": "Cada una empieza como una herramienta que yo necesitaba."},
  "a.sub": {"en": "All your lists. One app.", "fr": "Toutes vos listes. Une seule app.", "es": "Todas tus listas. Una sola app."},
  "a.body": {"en": "Groceries, shows, restaurants, gifts, trips and more: type it once, it lands in the right list, fills in the details and tells you what is running low.",
             "fr": "Courses, séries, restaurants, cadeaux, voyages et plus : tapez-le une fois, il atterrit dans la bonne liste, se complète tout seul et vous dit ce qui manque.",
             "es": "Compra, series, restaurantes, regalos, viajes y más: escríbelo una vez, cae en la lista correcta, se completa solo y te avisa de lo que se acaba."},
  "a.android": {"en": "Android, in testing", "fr": "Android, en test", "es": "Android, en pruebas"},
  "a.cta": {"en": "Discover Whole in One", "fr": "Découvrir Whole in One", "es": "Descubrir Whole in One"},
  "w.title": {"en": "In the works.", "fr": "En chantier.", "es": "En el taller."},
  "w.lede": {"en": "What is on the bench, roughly in order.", "fr": "Ce qui est sur l'établi, à peu près dans l'ordre.", "es": "Lo que hay en el banco de trabajo, más o menos en orden."},
  "w1.when": {"en": "This winter", "fr": "Cet hiver", "es": "Este invierno"},
  "w1.t": {"en": "Whole in One for Android", "fr": "Whole in One sur Android", "es": "Whole in One para Android"},
  "w1.p": {"en": "The same lists on Android phones. The test is open: write to be one of the testers.", "fr": "Les mêmes listes sur Android. Le test est ouvert : écrivez pour en faire partie.", "es": "Las mismas listas en móviles Android. La prueba está abierta: escribe para ser uno de los testers."},
  "w1.b": {"en": "Become a tester", "fr": "Devenir testeur", "es": "Ser tester"},
  "w2.when": {"en": "Next", "fr": "Ensuite", "es": "Después"},
  "w2.t": {"en": "A taste match between friends", "fr": "Vos goûts, comparés entre amis", "es": "Gustos compartidos entre amigos"},
  "w2.p": {"en": "See how close your films, shows and restaurants are to a friend's, and what each of you should try next.", "fr": "Voyez à quel point vos films, séries et restaurants ressemblent à ceux d'un ami, et ce que chacun devrait essayer ensuite.", "es": "Mira cuánto se parecen tus pelis, series y restaurantes a los de un amigo, y qué debería probar cada uno."},
  "w3.when": {"en": "On the bench", "fr": "Sur l'établi", "es": "En el banco"},
  "w3.t": {"en": "A second app", "fr": "Une deuxième app", "es": "Una segunda app"},
  "w3.p": {"en": "Another tool made for one person first, then polished until it is worth sharing.", "fr": "Un autre outil fait d'abord pour une personne, puis poli jusqu'à valoir la peine d'être partagé.", "es": "Otra herramienta hecha primero para una persona y pulida hasta que merezca compartirse."},
  "w4.when": {"en": "In the forge", "fr": "À la forge", "es": "En la forja"},
  "w4.t": {"en": "Games", "fr": "Des jeux", "es": "Juegos"},
  "w4.p": {"en": "Fifteen years of making games for others. A few small ones of our own are taking shape.", "fr": "Quinze ans à créer des jeux pour d'autres. Quelques petits jeux bien à nous prennent forme.", "es": "Quince años creando juegos para otros. Algunos pequeños, propios, van tomando forma."},
  "s.title": {"en": "One person, start to finish.", "fr": "Une seule personne, du début à la fin.", "es": "Una sola persona, de principio a fin."},
  "s.p1": {"en": "SLFMD.AI is run by Ariel, a game designer with fifteen years across AAA, free-to-play and iGaming. Everything here is designed, built and supported by hand, with AI as the chisel.",
           "fr": "SLFMD.AI, c'est Ariel, game designer depuis quinze ans entre AAA, free-to-play et iGaming. Tout ici est conçu, construit et suivi à la main, avec l'IA pour burin.",
           "es": "Detrás de SLFMD.AI está Ariel, diseñador de juegos con quince años entre AAA, free-to-play e iGaming. Todo aquí se diseña, se construye y se cuida a mano, con la IA como cincel."},
  "s.p2": {"en": "Every message is read by a person, and ideas from people who use the apps go straight into the next update.",
           "fr": "Chaque message est lu par une personne, et les idées de ceux qui utilisent les apps arrivent directement dans la mise à jour suivante.",
           "es": "Cada mensaje lo lee una persona, y las ideas de quienes usan las apps van directas a la siguiente actualización."},
  "s.touch": {"en": "Get in touch", "fr": "Écrire", "es": "Escribir"},
  "s.f1": {"en": "years making games", "fr": "ans à créer des jeux", "es": "años creando juegos"},
  "s.f2": {"en": "person, start to finish", "fr": "personne, du début à la fin", "es": "persona, de principio a fin"},
  "s.f3": {"en": "languages in every app", "fr": "langues dans chaque app", "es": "idiomas en cada app"},
  "s.f4": {"en": "app out, more on the bench", "fr": "app sortie, d'autres sur l'établi", "es": "app publicada, más en el banco"},
  "c.title": {"en": "Questions, ideas, a tool you wish existed?", "fr": "Une question, une idée, un outil qui vous manque ?", "es": "¿Preguntas, ideas, una herramienta que echas de menos?"},
  "c.p": {"en": "Write to contact@slfmd.ai or say hello on Instagram. Replies come from Ariel.", "fr": "Écrivez à contact@slfmd.ai ou passez dire bonjour sur Instagram. C'est Ariel qui répond.", "es": "Escribe a contact@slfmd.ai o saluda en Instagram. Responde Ariel."},
}

HOME_BODY = nav('', 'studio') + """
<main>
<section class="band hero" id="top"><div class="wrap">
  <div>
    <p class="kicker" data-i="h.kicker">A one-person studio · Barcelona</p>
    <h1>Self-made.</h1>
    <p class="lede" data-i="h.lede">A sculptor carving himself out of the stone. That is the studio: one person shaping his own tools, by hand, with AI as the chisel.</p>
    <div class="row"><a class="btn" href="#apps" data-i="h.apps">See the apps</a><a class="btn ghost" href="#story" data-i="h.story">The story</a></div>
  </div>
  <div class="statue"><img src="img/statue.webp" width="900" height="1039" alt="The SLFMD.AI statue: a low-poly figure carving himself out of the rock with a hammer and chisel"></div>
</div></section>

<section class="name"><div class="wrap">
  <p class="word" aria-label="SLFMD: self-made"><b>S</b><span>e</span><b>LF</b><span>-</span><b>M</b><span>a</span><b>D</b><span>e</span></p>
  <div class="txt"><h2 data-i="n.title">The name, carved down.</h2><p class="lede" data-i="n.lede">SLFMD is self-made with the vowels chiselled away. What is left is the shape: small tools, made by one person, polished until they are worth sharing.</p></div>
</div></section>

<section class="band" id="apps"><div class="wrap">
  <h2 data-i="a.title">Apps.</h2>
  <p class="lede" data-i="a.lede">Each one starts as a tool I needed myself.</p>
  <div class="apps">
    <div class="txt">
      <div class="appname"><img src="img/icon.webp" alt=""><div><b>Whole in One</b><span class="muted" data-i="a.sub">All your lists. One app.</span></div></div>
      <p class="lede" style="margin-top:0" data-i="a.body">Groceries, shows, restaurants, gifts, trips and more: type it once, it lands in the right list, fills in the details and tells you what is running low.</p>
      <div class="row" style="margin-top:22px"><span class="pill"><i></i>iPhone</span><span class="pill"><i style="background:#f0a500"></i><span data-i="a.android">Android, in testing</span></span><span class="pill">EN · FR · ES</span></div>
      <div class="row"><a class="btn" href="wholeinone/index.html" data-i="a.cta">Discover Whole in One</a></div>
    </div>
    <div class="pic"><div class="phone" style="--w:clamp(180px,20vw,250px)"><img src="img/today.webp" width="640" height="1387" alt="Whole in One: the Today screen"></div></div>
  </div>
</div></section>

<section class="band" id="works" style="padding-top:0"><div class="wrap">
  <h2 data-i="w.title">In the works.</h2>
  <p class="lede" data-i="w.lede">What is on the bench, roughly in order.</p>
  <div class="works">
    <div class="work"><span class="when" data-i="w1.when">This winter</span><h3 data-i="w1.t">Whole in One for Android</h3><p data-i="w1.p">The same lists on Android phones. The test is open: write to be one of the testers.</p><a class="btn sm ghost" href="mailto:support@slfmd.ai?subject=Android%20tester" data-i="w1.b">Become a tester</a></div>
    <div class="work"><span class="when" data-i="w2.when">Next</span><h3 data-i="w2.t">A taste match between friends</h3><p data-i="w2.p">See how close your films, shows and restaurants are to a friend's, and what each of you should try next.</p></div>
    <div class="work"><span class="when" data-i="w3.when">On the bench</span><h3 data-i="w3.t">A second app</h3><p data-i="w3.p">Another tool made for one person first, then polished until it is worth sharing.</p></div>
    <div class="work"><span class="when" data-i="w4.when">In the forge</span><h3 data-i="w4.t">Games</h3><p data-i="w4.p">Fifteen years of making games for others. A few small ones of our own are taking shape.</p></div>
  </div>
</div></section>

<section class="band" id="story" style="border-top:1px solid var(--line)"><div class="wrap studio">
  <div>
    <h2 data-i="s.title">One person, start to finish.</h2>
    <p class="lede" data-i="s.p1">SLFMD.AI is run by Ariel, a game designer with fifteen years across AAA, free-to-play and iGaming. Everything here is designed, built and supported by hand, with AI as the chisel.</p>
    <p class="lede" data-i="s.p2">Every message is read by a person, and ideas from people who use the apps go straight into the next update.</p>
    <div class="row"><a class="btn" href="contact/" data-i="s.touch">Get in touch</a><a class="btn ghost" href="https://ko-fi.com/slfmdai" data-i="f.coffee">Buy me a coffee</a></div>
  </div>
  <div class="facts">
    <div><b>15</b><span data-i="s.f1">years making games</span></div>
    <div><b>1</b><span data-i="s.f2">person, start to finish</span></div>
    <div><b>3</b><span data-i="s.f3">languages in every app</span></div>
    <div><b>1</b><span data-i="s.f4">app out, more on the bench</span></div>
  </div>
</div></section>

<section class="band close" id="contact"><div class="wrap">
  <img src="img/mark-white.webp" alt="">
  <div><h2 data-i="c.title">Questions, ideas, a tool you wish existed?</h2><p data-i="c.p">Write to contact@slfmd.ai or say hello on Instagram. Replies come from Ariel.</p></div>
  <div class="row" style="margin-top:0"><a class="btn" href="mailto:contact@slfmd.ai">contact@slfmd.ai</a><a class="btn ghost" href="https://www.instagram.com/slfmd.app/">@slfmd.app</a></div>
</div></section>
</main>
""" + footer('')

# ---------------------------------------------------------------- Whole in One
LISTS = [  # 4 x 3, ordered so no two close colours touch; light / dark colours from src/theme/themes.ts
  ("groceries", "#3F8F5F", "#6CC48E", {"en": "Groceries", "fr": "Courses", "es": "Compra"},
   {"en": "By aisle and in season, with recipes. Learns what you buy and what is running low.", "fr": "Par rayon et de saison, avec des recettes. Apprend ce que vous achetez et ce qui manque.", "es": "Por pasillo y de temporada, con recetas. Aprende lo que compras y lo que se acaba."}),
  ("watch", "#4F5BD5", "#8D96F2", {"en": "Watch", "fr": "À voir", "es": "Ver"},
   {"en": "Films and shows with posters, episodes left, hours watched and where to watch.", "fr": "Films et séries avec affiches, épisodes restants, heures vues et où regarder.", "es": "Pelis y series con pósteres, episodios que quedan, horas vistas y dónde verlas."}),
  ("restaurants", "#B4323A", "#F07A7F", {"en": "Restaurants", "fr": "Restaurants", "es": "Restaurantes"},
   {"en": "Found by name on the map, sorted by city. Every visit, your stars and who came.", "fr": "Retrouvés par leur nom sur la carte, classés par ville. Chaque visite, vos étoiles et qui était là.", "es": "Encontrados por su nombre en el mapa, por ciudad. Cada visita, tus estrellas y quién vino."}),
  ("games", "#B8740C", "#E9AA45", {"en": "Games", "fr": "Jeux", "es": "Juegos"},
   {"en": "Backlog, what you are playing, hours and platform.", "fr": "À jouer, en cours, heures et plateforme.", "es": "Pendientes, lo que juegas, horas y plataforma."}),
  ("todo", "#C2410C", "#FB923C", {"en": "To do", "fr": "À faire", "es": "Tareas"},
   {"en": "Quick tasks with a date, on the home screen.", "fr": "Des tâches rapides avec une date, sur l'accueil.", "es": "Tareas rápidas con fecha, en la pantalla de inicio."}),
  ("trips", "#1E82AD", "#5BBDE3", {"en": "Trips", "fr": "Voyages", "es": "Viajes"},
   {"en": "Dates, budget, checklist and a countdown. Spin the globe for where next.", "fr": "Dates, budget, check-list et compte à rebours. Faites tourner le globe pour la suite.", "es": "Fechas, presupuesto, checklist y cuenta atrás. Gira el globo para el siguiente."}),
  ("gifts", "#A8418F", "#E07DC8", {"en": "Gifts", "fr": "Cadeaux", "es": "Regalos"},
   {"en": "Ideas per person and occasion, never the same gift twice.", "fr": "Des idées par personne et par occasion, jamais deux fois le même cadeau.", "es": "Ideas por persona y ocasión, nunca el mismo regalo dos veces."}),
  ("purchases", "#0E8C82", "#4FC9BE", {"en": "Planned purchases", "fr": "Achats prévus", "es": "Compras previstas"},
   {"en": "A target price and a daily watch: an alert when it drops.", "fr": "Un prix cible et une veille quotidienne : une alerte quand il baisse.", "es": "Un precio objetivo y un seguimiento diario: aviso cuando baja."}),
  ("people", "#7449C9", "#AE8CF2", {"en": "People to see", "fr": "Gens à voir", "es": "Gente a ver"},
   {"en": "Who you have not seen in a while, and how often you want to.", "fr": "Ceux que vous n'avez pas vus depuis un moment, et à quel rythme vous voulez les voir.", "es": "A quién no ves desde hace tiempo, y cada cuánto quieres verle."}),
  ("books", "#B0532A", "#EE9068", {"en": "Books", "fr": "Livres", "es": "Libros"},
   {"en": "To read, reading, read: pages, covers and authors.", "fr": "À lire, en cours, lus : pages, couvertures et auteurs.", "es": "Por leer, leyendo, leídos: páginas, portadas y autores."}),
  ("looseEnds", "#5F6E80", "#9FAEBF", {"en": "Loose ends", "fr": "Choses à régler", "es": "Cabos sueltos"},
   {"en": "Renewals, check-ups and the things you lent, with a reminder before the date.", "fr": "Renouvellements, révisions et objets prêtés, avec un rappel avant la date.", "es": "Renovaciones, revisiones y lo que prestaste, con aviso antes de la fecha."}),
  ("recos", "#D2466E", "#F2789A", {"en": "Recos", "fr": "Recos", "es": "Recos"},
   {"en": "Who told you about what, and how in step your tastes are.", "fr": "Qui vous a conseillé quoi, et à quel point vos goûts se rejoignent.", "es": "Quién te recomendó qué, y cuánto coinciden vuestros gustos."}),
]

APP_DICT = {**COMMON,
  "_title": {"en": "Whole in One · All your lists. One app.", "fr": "Whole in One · Toutes vos listes. Une seule app.", "es": "Whole in One · Todas tus listas. Una sola app."},
  "x.by": {"en": "An app by SLFMD.AI", "fr": "Une app SLFMD.AI", "es": "Una app de SLFMD.AI"},
  "x.h1": {"en": "All your lists. One app.", "fr": "Toutes vos listes. Une seule app.", "es": "Todas tus listas. Una sola app."},
  "x.lede": {"en": "Type anything. It finds its list, fills in the details and notices what is running low.", "fr": "Tapez n'importe quoi. Il trouve sa liste, se complète tout seul et remarque ce qui va manquer.", "es": "Escribe lo que sea. Encuentra su lista, se completa solo y nota lo que se va a acabar."},
  "x.store": {"en": "Get it on iPhone", "fr": "Sur iPhone", "es": "En iPhone"},
  "x.tester": {"en": "Android tester", "fr": "Testeur Android", "es": "Tester Android"},
  "x.android": {"en": "Android, in testing", "fr": "Android, en test", "es": "Android, en pruebas"},
  "x.stage": {"en": "Whole in One on three phones: Groceries, Today and Restaurants", "fr": "Whole in One sur trois téléphones : Courses, Aujourd'hui et Restaurants", "es": "Whole in One en tres móviles: Compra, Hoy y Restaurantes"},
  "t.title": {"en": "Type it once. It lands in the right list.", "fr": "Tapez-le une fois. Il atterrit dans la bonne liste.", "es": "Escríbelo una vez. Cae en la lista correcta."},
  "t.lede": {"en": "“Milk and eggs”, “The Simpsons”, “Bodega Paloma in Barcelona, tapas”, “Lent Mario Galaxy to Thierry”. One bar at the top, and each line finds its place.",
             "fr": "« Lait et œufs », « Les Simpson », « Bodega Paloma à Barcelone, tapas », « Prêté Mario Galaxy à Thierry ». Une seule barre en haut, et chaque ligne trouve sa place.",
             "es": "«Leche y huevos», «Los Simpson», «Bodega Paloma en Barcelona, tapas», «Presté Mario Galaxy a Thierry». Una sola barra arriba, y cada línea encuentra su sitio."},
  "t.1": {"en": "<b>It notices.</b> Yogurt past its usual gap, a birthday in three weeks, a show you stopped watching.", "fr": "<b>Il remarque.</b> Le yaourt qui dépasse son rythme habituel, un anniversaire dans trois semaines, une série laissée en plan.", "es": "<b>Se da cuenta.</b> El yogur que pasa de su ritmo habitual, un cumpleaños dentro de tres semanas, una serie que dejaste."},
  "t.2": {"en": "<b>It fills in.</b> Posters, episodes left and time watched for films and shows; address, cuisine and map for restaurants.", "fr": "<b>Il complète.</b> Affiches, épisodes restants et temps passé pour les films et séries ; adresse, cuisine et carte pour les restaurants.", "es": "<b>Lo completa.</b> Pósteres, episodios que quedan y tiempo visto en pelis y series; dirección, cocina y mapa en restaurantes."},
  "t.3": {"en": "<b>It keeps score.</b> Stats for each list: hours watched, meals out by city, what you buy most.", "fr": "<b>Il tient les comptes.</b> Des stats par liste : heures regardées, repas par ville, ce que vous achetez le plus.", "es": "<b>Lleva la cuenta.</b> Estadísticas por lista: horas vistas, comidas fuera por ciudad, lo que más compras."},
  "t.pair": {"en": "Trips with a countdown, and Planned purchases with target prices", "fr": "Voyages avec compte à rebours, et Achats prévus avec prix cibles", "es": "Viajes con cuenta atrás, y Compras previstas con precio objetivo"},
  "l.title": {"en": "Twelve lists, one habit.", "fr": "Douze listes, une seule habitude.", "es": "Doce listas, un solo hábito."},
  "l.lede": {"en": "Start with the two you use most. The others wait in Lists until you need them.", "fr": "Commencez par les deux qui vous servent le plus. Les autres attendent dans Listes.", "es": "Empieza con las dos que más usas. Las demás esperan en Listas hasta que las necesites."},
  "i.title": {"en": "Your inner circle.", "fr": "Votre premier cercle.", "es": "Tu círculo cercano."},
  "i.lede": {"en": "Invite the ones closest to you: your partner, your family, your crew. Share only the lists you pick, everything else stays yours. iPhone and Android, the same list, live.",
             "fr": "Invitez vos proches : votre moitié, votre famille, votre bande. Ne partagez que les listes choisies, le reste reste à vous. iPhone et Android, la même liste, en direct.",
             "es": "Invita a los tuyos: tu pareja, tu familia, tu gente. Comparte solo las listas que elijas, el resto sigue siendo tuyo. iPhone y Android, la misma lista, en directo."},
  "i.s1": {"en": "Draw your circle", "fr": "Tracez votre cercle", "es": "Dibuja tu círculo"},
  "i.s1p": {"en": "Couple, household, family, friends: one circle each.", "fr": "Couple, foyer, famille, amis : un cercle pour chacun.", "es": "Pareja, hogar, familia, amigos: un círculo para cada uno."},
  "i.s2": {"en": "Pick what it shares", "fr": "Choisissez ce qu'il partage", "es": "Elige lo que comparte"},
  "i.s2p": {"en": "Only the lists you tick: groceries, the watchlist, restaurants, gifts.", "fr": "Seulement les listes cochées : courses, à voir, restaurants, cadeaux.", "es": "Solo las listas que marques: compra, por ver, restaurantes, regalos."},
  "i.s3": {"en": "Send one link", "fr": "Envoyez un lien", "es": "Envía un enlace"},
  "i.s3p": {"en": "They join in one tap. A tick on one phone shows on every phone.", "fr": "Ils rejoignent en un geste. Une case cochée sur un téléphone l'est sur tous.", "es": "Se unen con un toque. Lo que marcas en un móvil aparece en todos."},
  "i.note": {"en": "Gift ideas stay hidden from the person they are for.", "fr": "Les idées cadeaux restent cachées à la personne concernée.", "es": "Las ideas de regalo quedan ocultas para quien las va a recibir."},
  "i.r1": {"en": "Partner", "fr": "Moitié", "es": "Pareja"},
  "i.r2": {"en": "Household", "fr": "Foyer", "es": "Hogar"},
  "i.r3": {"en": "Family", "fr": "Famille", "es": "Familia"},
  "i.r4": {"en": "Your crew", "fr": "La bande", "es": "Tu gente"},
  "i.r5": {"en": "Friends", "fr": "Amis", "es": "Amigos"},
  "h.title": {"en": "Help and questions.", "fr": "Aide et questions.", "es": "Ayuda y preguntas."},
  "h1.t": {"en": "Help", "fr": "Aide", "es": "Ayuda"},
  "h1.p": {"en": "How capture, sync and sharing work, step by step.", "fr": "Comment marchent la saisie, la synchro et le partage, pas à pas.", "es": "Cómo funcionan la captura, la sincronización y el compartir, paso a paso."},
  "h2.t": {"en": "Privacy", "fr": "Confidentialité", "es": "Privacidad"},
  "h2.p": {"en": "What is stored, where, and how to delete it.", "fr": "Ce qui est stocké, où, et comment le supprimer.", "es": "Qué se guarda, dónde y cómo borrarlo."},
  "h3.t": {"en": "Write to Ariel", "fr": "Écrire à Ariel", "es": "Escribir a Ariel"},
  "h3.p": {"en": "support@slfmd.ai: a bug, an idea, a list you wish existed.", "fr": "support@slfmd.ai : un bug, une idée, une liste qui vous manque.", "es": "support@slfmd.ai: un fallo, una idea, una lista que echas de menos."},
}
for sid, cl, cd, name, blurb in LISTS:
    APP_DICT[f"ls.{sid}"] = name
    APP_DICT[f"lp.{sid}"] = blurb

lists_html = "\n".join(
    f'    <div style="--cl:{cl};--cd:{cd}"><h3 data-i="ls.{sid}">{name["en"]}</h3><p data-i="lp.{sid}">{blurb["en"]}</p></div>'
    for sid, cl, cd, name, blurb in LISTS)

# ripple rings and the tags placed on them (angle in degrees, ring radius as % of the box)
import math
rings = [(6, 4), (17, 9), (28, 16)]  # inset %, fill %
ring_html = "".join(f'<span class="r" style="--i:{i}%;--f:{f}%"></span>' for i, f in rings)
tags = [("i.r1", "Partner", -60, 33), ("i.r2", "Household", 25, 33), ("i.r3", "Family", 150, 44), ("i.r4", "Your crew", 210, 44), ("i.r5", "Friends", 330, 44)]
tag_html = "".join(
    f'<span class="tag" style="left:{50 + r * math.cos(math.radians(a)):.1f}%;top:{50 + r * math.sin(math.radians(a)):.1f}%" data-i="{k}">{t}</span>'
    for k, t, a, r in tags)

APP_BODY = nav('../', 'app') + f"""
<main>
<section class="band hero"><div class="wrap">
  <div class="top">
    <div>
      <div class="appname"><img src="../img/icon.webp" alt=""><div><b>Whole in One</b><span class="muted" data-i="x.by">An app by SLFMD.AI</span></div></div>
      <h1 data-i="x.h1">All your lists. One app.</h1>
      <p class="lede" data-i="x.lede">Type anything. It finds its list, fills in the details and notices what is running low.</p>
    </div>
    <div>
      <div class="row" style="margin-top:0"><a class="btn" href="#get" data-i="x.store">Get it on iPhone</a><a class="btn ghost" href="mailto:support@slfmd.ai?subject=Android%20tester" data-i="x.tester">Android tester</a></div>
      <div class="status"><span class="pill"><i></i>iPhone</span><span class="pill"><i style="background:#f0a500"></i><span data-i="x.android">Android, in testing</span></span><span class="pill">EN · FR · ES</span></div>
    </div>
  </div>
  <div class="stage" role="img" data-i="x.stage" data-attr="aria-label" aria-label="Whole in One on three phones: Groceries, Today and Restaurants">
    <div class="phone side"><img src="../img/groceries.webp" width="640" height="1387" alt=""></div>
    <div class="phone mid"><img src="../img/today.webp" width="640" height="1387" alt=""></div>
    <div class="phone side"><img src="../img/restaurants.webp" width="640" height="1387" alt=""></div>
  </div>
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <h2 data-i="t.title">Type it once. It lands in the right list.</h2>
    <p class="lede" data-i="t.lede">“Milk and eggs”, “The Simpsons”, “Bodega Paloma in Barcelona, tapas”, “Lent Mario Galaxy to Thierry”. One bar at the top, and each line finds its place.</p>
    <ul class="ticks">
      <li><span data-i="t.1"><b>It notices.</b> Yogurt past its usual gap, a birthday in three weeks, a show you stopped watching.</span></li>
      <li><span data-i="t.2"><b>It fills in.</b> Posters, episodes left and time watched for films and shows; address, cuisine and map for restaurants.</span></li>
      <li><span data-i="t.3"><b>It keeps score.</b> Stats for each list: hours watched, meals out by city, what you buy most.</span></li>
    </ul>
  </div>
  <div class="pair" role="img" data-i="t.pair" data-attr="aria-label" aria-label="Trips with a countdown, and Planned purchases with target prices">
    <div class="phone"><img src="../img/trips.webp" width="640" height="1387" alt=""></div>
    <div class="phone"><img src="../img/purchases.webp" width="640" height="1387" alt=""></div>
  </div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
  <h2 data-i="l.title">Twelve lists, one habit.</h2>
  <p class="lede" data-i="l.lede">Start with the two you use most. The others wait in Lists until you need them.</p>
  <div class="lists">
{lists_html}
  </div>
</div></section>

<section class="band circle"><div class="wrap split">
  <div class="ripples" aria-hidden="true">{ring_html}<span class="wave"></span><span class="wave b"></span><span class="wave c"></span><span class="core"><img src="../img/icon.webp" alt=""></span>{tag_html}</div>
  <div>
    <h2 data-i="i.title">Your inner circle.</h2>
    <p class="lede" data-i="i.lede">Invite the ones closest to you: your partner, your family, your crew. Share only the lists you pick, everything else stays yours. iPhone and Android, the same list, live.</p>
    <div class="flow">
      <div class="step"><span>1</span><div><h3 data-i="i.s1">Draw your circle</h3><p data-i="i.s1p">Couple, household, family, friends: one circle each.</p></div></div>
      <div class="step"><span>2</span><div><h3 data-i="i.s2">Pick what it shares</h3><p data-i="i.s2p">Only the lists you tick: groceries, the watchlist, restaurants, gifts.</p></div></div>
      <div class="step"><span>3</span><div><h3 data-i="i.s3">Send one link</h3><p data-i="i.s3p">They join in one tap. A tick on one phone shows on every phone.</p></div></div>
    </div>
    <p class="note" data-i="i.note">Gift ideas stay hidden from the person they are for.</p>
  </div>
</div></section>

<section class="band" id="get"><div class="wrap">
  <h2 data-i="h.title">Help and questions.</h2>
  <div class="help">
    <a href="support/"><h3 data-i="h1.t">Help</h3><p data-i="h1.p">How capture, sync and sharing work, step by step.</p></a>
    <a href="privacy/"><h3 data-i="h2.t">Privacy</h3><p data-i="h2.p">What is stored, where, and how to delete it.</p></a>
    <a href="mailto:support@slfmd.ai"><h3 data-i="h3.t">Write to Ariel</h3><p data-i="h3.p">support@slfmd.ai: a bug, an idea, a list you wish existed.</p></a>
  </div>
</div></section>
</main>
""" + footer('../')

(ROOT / 'index.html').write_text(page('SLFMD.AI · Self-made software', HOME_CSS, HOME_BODY, HOME_DICT))
(ROOT / 'wholeinone').mkdir(exist_ok=True)
(ROOT / 'wholeinone' / 'index.html').write_text(page('Whole in One · All your lists. One app.', APP_CSS, APP_BODY, APP_DICT, '../'))
print('built')
