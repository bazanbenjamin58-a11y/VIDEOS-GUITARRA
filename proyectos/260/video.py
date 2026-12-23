"""260 El agujero negro que toca un Si bemol."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=260, nombre='El agujero negro que toca un Si bemol', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 60),
           texto='¡Un agujero negro está tocando un Si bemol! Está en el cúmulo de Perseo, y la NASA descubrió sus ondas en el gas que lo rodea. Pero es tan grave, que suena cincuenta y siete octavas por debajo del Do central. Ningún oído lo podría escuchar. ¿Cuál es la nota más grave que tocás vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SI BEMOL", COLOR)
    rnd = random.Random(7)
    for i in range(46):
        a, b = rnd.uniform(26, 454), rnd.uniform(84, 358)
        s = 1.6 + 1.4 * abs(math.sin(t * 2 + i))
        tp.circle(a, b, s, fill=(230, 220, 255))
    x, y = 214, 220
    for j in range(5):
        u = (t * 0.32 + j / 5) % 1
        r = 60 + 122 * u
        tp.ellipse(x - r, y - r * 0.68, x + r, y + r * 0.68, outline=P.lerp3((190, 120, 255), (34, 22, 54), u), w=5)
    for j in range(22):
        a = j * 0.2856 + t * 1.5
        c = P.lerp3((255, 120, 60), (255, 230, 150), 0.5 + 0.5 * math.sin(a * 2))
        px, py = x + 104 * math.cos(a), y + 30 * math.sin(a)
        if math.sin(a) < 0:
            tp.line([(px, py), (x + 104 * math.cos(a + 0.3), y + 30 * math.sin(a + 0.3))], 15, c)
    tp.circle(x, y, 62, fill=(255, 170, 90))
    tp.circle(x, y, 55, fill=(6, 4, 12))
    for j in range(22):
        a = j * 0.2856 + t * 1.5
        c = P.lerp3((255, 120, 60), (255, 230, 150), 0.5 + 0.5 * math.sin(a * 2))
        if math.sin(a) >= 0:
            tp.line([(x + 104 * math.cos(a), y + 30 * math.sin(a)), (x + 104 * math.cos(a + 0.3), y + 30 * math.sin(a + 0.3))], 15, c)
    z = 1 + 0.06 * math.sin(t * 6)
    tp.circle(404, 146, 39 * z, fill=(60, 34, 96), outline=COLOR, w=5)
    tp.text(396, 146, "SI", "arialblack", 31 * z, WHITE)
    tp.line([(422, 128), (422, 158)], 4, COLOR)
    tp.arc(427, 151, 6, -90, 120, 4, COLOR)
    tp.rect(64, 320, 416, 358, fill=(34, 22, 54), r=8)
    tp.text(240, 339, "57 OCTAVAS ABAJO", "arialblack", 29, (255, 225, 120))


SPEC = P.spec(
    260, "violeta", "epica", ['UN AGUJERO', 'NEGRO TOCA UN', 'SI BEMOL'], 'Perseo', 'bemol', '¡SI BEMOL!',
    fondos=[(None, 113), ('NASA', 78), ('oido', 125)],
    poses=[(None, 'señala'), ('bemol', 'susto'), ('Perseo', 'explica'), ('NASA', 'explica'), ('octavas', 'festeja'), ('Cual es', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Perseo', 'grave', 'CÚMULO DE PERSEO:', 'ONDAS EN EL GAS'), ('grave', 'Ningun', '57 OCTAVAS', 'MÁS GRAVE'), ('Ningun', 'Cual es', 'NADIE LO PUEDE', 'ESCUCHAR')],
    preg=('Cual es', '¿Cuál es tu nota', 'más grave?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
