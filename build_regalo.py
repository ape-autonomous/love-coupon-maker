"""Página 'Vales regalo de última hora' (ES), derivada de docs/es/index.html."""
import os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = "https://ape-autonomous.github.io/love-coupon-maker/"
URL = BASE + "regalo-ultima-hora/"
h = open(os.path.join(AQUI, "docs", "es", "index.html"), encoding="utf-8").read()

T = "Vales regalo para imprimir: tu regalo de última hora en 2 minutos"
D = "¿Te falta un regalo de Navidad o Reyes? Crea vales regalo con su nombre, elige para quién es, imprime y recorta. Gratis y sin registro."


def cambia(viejo, nuevo, n=1):
    global h
    assert h.count(viejo) >= 1, viejo[:50]
    h = h.replace(viejo, nuevo, n)


h = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", h)
h = re.sub(r'(<meta (?:name|property)="(?:description|og:description)" content=")[^"]*', lambda m: m[1] + D, h)
h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1] + T, h)
h = re.sub(r'<link rel="alternate"[^>]*>', "", h)
cambia(f'<link rel="canonical" href="{BASE}es/">', f'<link rel="canonical" href="{URL}">')
h = re.sub(r"<header>.*?</header>",
           "<header><h1>¿Te falta un regalo?</h1><p class=\"sub\">Vales regalo de Navidad y Reyes, con su nombre, listos en dos minutos. "
           "Elige para quién es, cambia lo que quieras e imprime. Gratis y sin registro.</p></header>", h, flags=re.S)
cambia('<div class="panel">', '<div class="panel">\n <label>¿Para quién es?<span class="sw" style="flex-wrap:wrap">'
       + "".join(f'<button type="button" class="btn alt" style="width:auto;height:auto;border-radius:10px" onclick="pack(\'{k}\')">{v}</button>'
                 for k, v in [("pareja", "Pareja"), ("padres", "Mamá o papá"), ("peques", "Niños"), ("amigos", "Amistades")])
       + "</span></label>")
cambia('value="Laura"', 'value="" placeholder="Su nombre"')
cambia('value="Dani"', 'value="" placeholder="Tu nombre"')
h = re.sub(r'<section class="up">.*?</section>',
           '<section class="up"><h2>¿Hay niños en casa estas fiestas?</h2><p>Fichas de Reyes para imprimir: laberintos, sudokus, colorear y cuenta atrás. '
           'Hay 5 gratis y un cuaderno completo.</p><a class="btn" href="https://ape-autonomous.github.io/fichas-reyes-magos/">Ver las fichas &rarr;</a></section>'
           '<section class="up"><h2>¿Es para tu pareja?</h2><p>24 cupones diseñados, 52 razones por las que te quiero, test de pareja y carta guiada. PDF al momento.</p>'
           '<a class="btn alt" href="https://www.etsy.com/listing/4633595944?utm_source=vales_ultima_hora&utm_medium=web&utm_campaign=navidad" rel="noopener">Ver el pack en Etsy &rarr;</a></section>',
           h, flags=re.S)
packs = {
    "pareja": ["Desayuno en la cama", "Noche de peli (eliges tú)", "Un masaje de 20 minutos", "Una cena que cocino yo", "Un paseo sin móviles", "Tú eliges el plan del sábado", "Hoy friego yo", "Tu postre favorito, hecho por mí"],
    "padres": ["Una comida en familia que preparo yo", "Una tarde entera contigo", "Te ayudo con el móvil sin resoplar", "Hago yo la compra", "Un paseo y un café, invito yo", "Ordenamos juntos las fotos antiguas", "Una llamada larga cada domingo del mes", "Hoy recojo yo la cocina"],
    "peques": ["Un cuento extra antes de dormir", "Elegir la cena de una noche", "Tarde de juegos de mesa", "Quedarte 30 minutos más despierto", "Hacer galletas juntos", "Una excursión al parque que elijas", "Cine en casa con palomitas", "Un día sin recoger los juguetes hasta la noche"],
    "amigos": ["Un café y las horas que hagan falta", "Cena en mi casa", "Te ayudo con una mudanza o un arreglo", "Un plan sorpresa", "Una tarde de paseo", "Invito yo a las cañas", "Te cuido el gato o las plantas", "Noche de juegos"],
}
h = re.sub(r"const DEF=\[.*?\], KEY='lcm_es'", "const DEF=" + repr(packs["padres"]) + ", KEY='regalo_es'", h, flags=re.S)
cambia("function save(){", "const PACKS=" + repr(packs) + ";\nfunction pack(k){st.c=PACKS[k].slice();save();render()}\nfunction save(){")
cambia('EXP="Caduca: nunca (o cuando tú digas)"', 'EXP="Canjeable cuando quieras"')
os.makedirs(os.path.join(AQUI, "docs", "regalo-ultima-hora"), exist_ok=True)
open(os.path.join(AQUI, "docs", "regalo-ultima-hora", "index.html"), "w", encoding="utf-8").write(h)

s = os.path.join(AQUI, "docs", "sitemap.xml")
x = open(s, encoding="utf-8").read()
if URL not in x:
    open(s, "w", encoding="utf-8").write(x.replace("</urlset>", f"<url><loc>{URL}</loc></url></urlset>"))
print("ok")
