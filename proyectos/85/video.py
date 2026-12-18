"""85 La voz de Mi burrito sabanero — Navidad, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=85, nombre="La voz de Mi burrito sabanero", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="La voz de Mi burrito sabanero era la de un nene de ocho años. Se llamaba Ricardo Cuenci y cantaba en un coro infantil. La canción la compuso el venezolano Hugo Blanco, y hoy suena en toda Latinoamérica. ¿Cuántas veces la escuchaste este año?",
           sub=SUB_N)

def burrito(tp, w, h, t, ki):
    tp.rect(0, h - 92, w, h, fill=(120, 150, 80))
    estrella(tp, w - 70, 62, 28 + 4 * math.sin(t * 5), DORADO)
    x = w / 2 + 40 + 16 * math.sin(t * 1.5)
    y = h / 2 + 10 + 4 * abs(math.sin(t * 6))
    pel, pel2 = (150, 140, 135), (120, 110, 105)
    for lx, ph in ((-55, 0), (-28, 1.6), (38, 3.1), (62, 4.7)):
        sw = 10 * math.sin(t * 6 + ph)
        tp.line([(x + lx, y + 28), (x + lx + sw, y + 98)], 13, pel2)
    tp.line([(x + 76, y - 6), (x + 98, y + 34 + 8 * math.sin(t * 5))], 6, TINTA)
    tp.ellipse(x - 82, y - 36, x + 82, y + 44, fill=pel, outline=TINTA, w=5)
    tp.poly([(x - 62, y - 18), (x - 100, y - 82), (x - 74, y - 98), (x - 40, y - 30)], fill=pel, outline=TINTA, w=5)
    tp.poly([(x - 98, y - 100), (x - 110, y - 152), (x - 86, y - 104)], fill=pel, outline=TINTA, w=4)
    tp.poly([(x - 80, y - 102), (x - 84, y - 154), (x - 66, y - 104)], fill=pel, outline=TINTA, w=4)
    tp.ellipse(x - 140, y - 108, x - 68, y - 62, fill=pel, outline=TINTA, w=5)
    tp.ellipse(x - 146, y - 92, x - 114, y - 62, fill=(215, 205, 195), outline=TINTA, w=3)
    tp.circle(x - 98, y - 90, 6, fill=TINTA)
    tp.rect(x - 36, y - 40, x + 30, y - 20, fill=ROJO_N, r=6)
    notas(tp, x - 50, y - 140, t, ROJO_N)
    tp.text(w / 2, h - 40, "VENEZUELA", "arialblack", 36, WHITE)


SPEC = dict(
    num=85, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("LA VOZ DE", WHITE), ("MI BURRITO SABANERO", ROJO_N), ("¡ERA UN NENE!", WHITE)],
    gancho_hasta="Ricardo",
    error="ocho",
    sello=("¡8 AÑOS!", VERDE_N),
    sello_sfx="chime",
    fondos=[(None, 47), ("Ricardo", 24), ("cancion", 14)],
    poses=[(None, "festeja"), ("ocho", "susto"), ("Ricardo", "explica"), ("cancion", "explica"),
           ("Latinoamerica", "brazos_arriba"), ("Cuantas", "señala")],
    toca=[("cancion", "Latinoamerica", "criolla")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(burrito, "Ricardo", x=705, w=480, h=400, y=1040),
        tarjeta("Ricardo", "cancion", "RICARDO CUENCI", "LA VOZ, CON 8 AÑOS", ROJO_N, s1=46, s2=38, w=600, h=180),
        tarjeta("cancion", "Cuantas", "HUGO BLANCO", "COMPOSITOR VENEZOLANO", VERDE_N, s1=50, s2=34, w=620, h=180),
        pregunta_card("Cuantas", "¿Cuántas veces la", "escuchaste este año?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
