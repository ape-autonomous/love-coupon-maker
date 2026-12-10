"""Free Love Coupon Maker (EN + ES) for GitHub Pages. Lead magnet for the OrdenEnCasa Valentine packs on Etsy.
Run: python build_site.py  -> docs/index.html, docs/es/index.html, sitemap.xml, robots.txt"""
import json
import os

D = os.path.dirname(os.path.abspath(__file__))
BASE = "https://ape-autonomous.github.io/love-coupon-maker/"
SHOP = "https://www.etsy.com/listing/4636173839"
ES_PACK = "https://www.etsy.com/listing/4633595944"

L = {
    "en": dict(
        lang="en", path="", title="Free Love Coupon Maker: printable love coupons with your names",
        desc="Make printable love coupons for Valentine's Day, anniversaries or just because. Type your names, edit the coupons, pick a color and print. Free, no sign-up.",
        h1="Free Love Coupon Maker", sub="Type your names, edit the coupons, pick a color and print. Free, no sign-up, nothing is uploaded.",
        to="To", fr="From", color="Color", good="GOOD FOR", expires="Expires: never (or whenever you say)",
        print="Print my coupons", add="+ Add a blank coupon", reset="Reset", tip="Tip: print at 100% on cardstock and cut along the dotted lines. Click any coupon text to edit it.",
        coupons=["Breakfast in bed", "Movie night, you pick", "A 20-minute massage", "Dinner cooked by me", "I do the dishes tonight",
                 "A phone-free walk together", "You plan our Saturday", "One long hug, anytime", "A slow dance in the living room",
                 "Your favorite dessert, made by me", "A handwritten love letter", "A “yes” to anything (within reason)"],
        upsell_h="Want the full Valentine's pack?",
        upsell_p="24 designed love coupons + 8 blank, a “52 Reasons I Love You” card deck with 52 prompts, a couples quiz, 12 date ideas for 2027 and a guided love letter. Editable PDF, US Letter and A4, instant download.",
        upsell_btn="See it on Etsy", upsell_url=SHOP + "?utm_source=love_coupon_maker&utm_medium=web&utm_campaign=valentines_en",
        other="Versión en español", other_url=BASE + "es/",
        foot="Made by OrdenEnCasa with the help of AI tools. Everything runs in your browser; nothing you type is sent anywhere.",
        sample_to="Emma", sample_from="Jake"),
    "es": dict(
        lang="es", path="es/", title="Cupones de amor gratis para imprimir con vuestros nombres",
        desc="Crea cupones de amor para San Valentín, un aniversario o porque sí. Escribe los nombres, edita los vales, elige color e imprime. Gratis y sin registro.",
        h1="Cupones de amor gratis", sub="Escribe los nombres, edita los vales, elige el color e imprime. Gratis, sin registro y sin subir nada.",
        to="Para", fr="De", color="Color", good="VALE POR", expires="Caduca: nunca (o cuando tú digas)",
        print="Imprimir mis cupones", add="+ Añadir un cupón en blanco", reset="Empezar de nuevo", tip="Consejo: imprime al 100 % en cartulina y recorta por la línea de puntos. Pulsa el texto de un cupón para cambiarlo.",
        coupons=["Desayuno en la cama", "Noche de peli (eliges tú)", "Un masaje de 20 minutos", "Una cena que cocino yo", "Hoy friego yo",
                 "Un paseo sin móviles", "Tú eliges el plan del sábado", "Un abrazo de los largos", "Baile en el salón",
                 "Tu postre favorito, hecho por mí", "Una carta escrita a mano", "Un «sí» a lo que pidas (con cabeza)"],
        upsell_h="¿Quieres el pack completo de San Valentín?",
        upsell_p="24 cupones diseñados + 8 en blanco, la baraja «52 razones por las que te quiero» con 52 ideas, un test de pareja, 12 citas para 2027 y una carta de amor guiada. PDF editable A4, descarga al momento.",
        upsell_btn="Verlo en Etsy", upsell_url=ES_PACK + "?utm_source=love_coupon_maker&utm_medium=web&utm_campaign=sanvalentin_es",
        other="English version", other_url=BASE,
        foot="Hecho por OrdenEnCasa con ayuda de herramientas de IA. Todo funciona en tu navegador: no se envía nada de lo que escribes.",
        sample_to="Laura", sample_from="Dani"),
}

TPL = r"""<!DOCTYPE html>
<html lang="__LANG__">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<link rel="canonical" href="__CANON__">
<link rel="alternate" hreflang="en" href="__BASE__"><link rel="alternate" hreflang="es" href="__BASE__es/">
<meta property="og:title" content="__TITLE__"><meta property="og:description" content="__DESC__"><meta property="og:type" content="website">
<style>
:root{--c:#be123c;--d:#881337;--p:#ffe4e6}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,Segoe UI,Arial,sans-serif;background:#fff8f6;color:#292524}
header,main,footer{max-width:1000px;margin:auto;padding:16px}
h1{font-family:Georgia,serif;color:var(--d);font-size:2.3rem;margin:.4em 0 .1em}.sub{margin:0 0 1em;color:#57534e}
.lang{float:right;font-size:.9rem;color:var(--d)}
.panel{display:flex;flex-wrap:wrap;gap:12px;align-items:end;background:#fff;border:2px solid var(--p);border-radius:14px;padding:14px}
label{font-size:.85rem;color:#57534e;display:flex;flex-direction:column;gap:4px}
input[type=text]{font-size:1.05rem;padding:8px 10px;border:1px solid #d6d3d1;border-radius:8px;min-width:180px}
.sw{display:flex;gap:6px}.sw button{width:30px;height:30px;border-radius:50%;border:2px solid #fff;outline:1px solid #d6d3d1;cursor:pointer}
.btn{background:var(--c);color:#fff;border:0;border-radius:10px;padding:11px 18px;font-size:1rem;cursor:pointer;font-weight:600}
.btn.alt{background:#fff;color:var(--c);border:2px solid var(--c)}
.tip{font-size:.9rem;color:#57534e}
#grid{display:grid;grid-template-columns:repeat(2,1fr);gap:0;margin-top:16px}
.cp{border:1px dashed #a8a29e;padding:8px;break-inside:avoid;page-break-inside:avoid}
.in{background:var(--p);border:2px solid var(--c);border-radius:12px;padding:6px}
.wh{background:#fff;border-radius:9px;padding:12px 14px;text-align:center;min-height:150px;display:flex;flex-direction:column;justify-content:space-between}
.no{font-size:.7rem;color:#b45309;font-weight:700;letter-spacing:.06em}.gf{font-family:Georgia,serif;color:var(--d);font-weight:700;font-size:1.25rem}
.tx{font-family:Georgia,serif;font-style:italic;font-size:1.1rem;outline:none;min-height:1.4em;border-bottom:1px dashed transparent}
.tx:focus{border-bottom-color:var(--c)}.ft{display:flex;justify-content:space-between;font-size:.78rem;color:#57534e;text-align:left}
.del{float:right;border:0;background:none;color:#a8a29e;cursor:pointer;font-size:1rem}
.up{margin:28px 0;background:#fff;border:2px solid var(--c);border-radius:16px;padding:18px 20px}
.up h2{font-family:Georgia,serif;color:var(--d);margin:.2em 0}
footer{font-size:.8rem;color:#78716c}
@media (max-width:640px){#grid{grid-template-columns:1fr}}
@media print{
 @page{margin:10mm}header,.panel,.tip,.up,footer,.del,.noprint{display:none!important}
 body{background:#fff}main{padding:0;max-width:none}#grid{margin:0;grid-template-columns:repeat(2,1fr)}
 .cp{height:62mm}.wh{min-height:0;height:100%}
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
</style>
</head>
<body>
<header><a class="lang" href="__OTHERURL__">__OTHER__</a><h1>__H1__</h1><p class="sub">__SUB__</p></header>
<main>
<div class="panel">
 <label>__TO__<input type="text" id="to" value="__STO__" maxlength="30"></label>
 <label>__FR__<input type="text" id="fr" value="__SFR__" maxlength="30"></label>
 <label>__COLOR__<span class="sw" id="sw"></span></label>
 <button class="btn" onclick="window.print()">__PRINT__</button>
 <button class="btn alt" onclick="addBlank()">__ADD__</button>
 <button class="btn alt" onclick="reset()">__RESET__</button>
</div>
<p class="tip">__TIP__</p>
<div id="grid"></div>
<section class="up"><h2>__UPH__</h2><p>__UPP__</p><a class="btn" href="__UPURL__" rel="noopener">__UPBTN__ &rarr;</a></section>
</main>
<footer>__FOOT__</footer>
<script>
const DEF=__COUPONS__, KEY='lcm___LANG__', GOOD="__GOOD__", EXP="__EXP__", TO="__TO__", FR="__FR__";
const COLORS=[['#be123c','#881337','#ffe4e6'],['#7c3aed','#4c1d95','#ede9fe'],['#0f766e','#134e4a','#ccfbf1'],['#b45309','#78350f','#fef3c7'],['#1d4ed8','#1e3a8a','#dbeafe']];
let st=JSON.parse(localStorage.getItem(KEY)||'null')||{c:DEF.slice(),k:0};
function save(){localStorage.setItem(KEY,JSON.stringify(st))}
function esc(s){return s.replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]))}
function color(k){const c=COLORS[k];const r=document.documentElement.style;r.setProperty('--c',c[0]);r.setProperty('--d',c[1]);r.setProperty('--p',c[2]);st.k=k;save()}
function render(){
 const to=esc(document.getElementById('to').value),fr=esc(document.getElementById('fr').value);
 document.getElementById('grid').innerHTML=st.c.map((t,i)=>`<div class="cp"><div class="in"><div class="wh"><div><button class="del" title="x" onclick="del(${i})">&times;</button><div class="no">No. ${String(i+1).padStart(2,'0')}</div><div class="gf">${GOOD}</div></div><div class="tx" contenteditable="true" oninput="edit(${i},this)">${esc(t)}</div><div><div class="ft"><span>${TO}: <b>${to}</b></span><span>${FR}: <b>${fr}</b></span></div><div class="ft"><span>${EXP}</span></div></div></div></div></div>`).join('');
}
function edit(i,el){st.c[i]=el.innerText;save()}
function del(i){st.c.splice(i,1);save();render()}
function addBlank(){st.c.push('');save();render()}
function reset(){st={c:DEF.slice(),k:0};save();color(0);render()}
document.getElementById('sw').innerHTML=COLORS.map((c,k)=>`<button style="background:${c[0]}" aria-label="color ${k+1}" onclick="color(${k})"></button>`).join('');
['to','fr'].forEach(id=>document.getElementById(id).addEventListener('input',render));
color(st.k||0);render();
</script>
</body>
</html>
"""

for k, v in L.items():
    h = TPL
    rep = {"__LANG__": v["lang"], "__TITLE__": v["title"], "__DESC__": v["desc"], "__CANON__": BASE + v["path"], "__BASE__": BASE,
           "__OTHERURL__": v["other_url"], "__OTHER__": v["other"], "__H1__": v["h1"], "__SUB__": v["sub"], "__TO__": v["to"],
           "__FR__": v["fr"], "__COLOR__": v["color"], "__PRINT__": v["print"], "__ADD__": v["add"], "__RESET__": v["reset"],
           "__TIP__": v["tip"], "__UPH__": v["upsell_h"], "__UPP__": v["upsell_p"], "__UPURL__": v["upsell_url"],
           "__UPBTN__": v["upsell_btn"], "__FOOT__": v["foot"], "__COUPONS__": json.dumps(v["coupons"], ensure_ascii=False),
           "__GOOD__": v["good"], "__EXP__": v["expires"], "__STO__": v["sample_to"], "__SFR__": v["sample_from"]}
    for a, b in rep.items():
        h = h.replace(a, b)
    out = os.path.join(D, "docs", v["path"], "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(h)
open(os.path.join(D, "docs", "sitemap.xml"), "w", encoding="utf-8").write(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    f'<url><loc>{BASE}</loc></url><url><loc>{BASE}es/</loc></url></urlset>\n')
open(os.path.join(D, "docs", "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
print("ok")
