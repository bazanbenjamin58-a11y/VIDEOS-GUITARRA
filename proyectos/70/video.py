"""70 Jingle Bells en el espacio — Navidad, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=70, nombre="Jingle Bells en el espacio", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="La primera canción que sonó en el espacio fue… ¡navideña! En diciembre de mil novecientos sesenta y cinco, los astronautas de la Gemini seis tocaron Jingle Bells con una armónica y cascabeles. ¿Qué canción llevarías vos al espacio?",
           sub=SUB_N)

def capsula(tp, w, h, t, ki):
    tp.rect(0, 0, w, h, fill=CIELO, r=18)
    for j, (x, y) in enumerate(((60, 60), (w - 60, 90), (110, h - 70), (w - 90, h - 60), (w / 2 + 120, 50))):
        estrella(tp, x, y, 14 + 4 * math.sin(t * 5 + j), (255, 235, 160))
    cx, cy = w / 2, h / 2 + 10 + 8 * math.sin(t * 2)
    tp.poly([(cx - 70, cy + 70), (cx - 35, cy - 80), (cx + 35, cy - 80), (cx + 70, cy + 70)], fill=(225, 225, 230), outline=TINTA, w=6)
    tp.circle(cx, cy - 20, 22, fill=(120, 180, 230), outline=TINTA, w=5)
    tp.text(cx, cy + 40, "GEMINI 6", "arialblack", 22, ROJO_N)
    notas(tp, cx + 70, cy - 40, t, DORADO)
    tp.text(w / 2, h - 30, "1965", "arialblack", 40, DORADO)


def armonica(tp, w, h, t, ki):
    tp.text(w / 2, 44, "ARMÓNICA + CASCABELES", "arialblack", 32, ROJO_N)
    x0, y0 = w / 2 - 170, h / 2 - 20
    tp.rect(x0, y0, x0 + 340, y0 + 80, fill=(200, 200, 210), outline=TINTA, w=6, r=10)
    for j in range(10):
        tp.rect(x0 + 18 + j * 31, y0 + 28, x0 + 40 + j * 31, y0 + 52, fill=TINTA, r=3)
    for j in range(3):
        x = w / 2 - 90 + j * 90
        y = h - 70 + 8 * math.sin(t * 12 + j)
        tp.circle(x, y, 26, fill=DORADO, outline=TINTA, w=5)
        tp.line([(x - 14, y + 6), (x + 14, y + 6)], 4, TINTA)


SPEC = dict(
    num=70, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("LA PRIMERA CANCIÓN", WHITE), ("EN EL ESPACIO", DORADO), ("¡FUE NAVIDEÑA!", WHITE)],
    gancho_hasta="diciembre",
    error="navidena",
    sello=("¡NAVIDEÑA!", VERDE_N),
    sello_sfx="chime",
    fondos=[(None, 20), ("diciembre", 24), ("Jingle", 29)],
    poses=[(None, "señala_arriba"), ("navidena", "festeja"), ("diciembre", "explica"), ("Jingle", "brazos_arriba"),
           (("Que", 1), "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(capsula, "diciembre", x=705, w=480, h=400, y=1040),
        tarjeta("diciembre", "Jingle", "DICIEMBRE DE 1965", "MISIÓN GEMINI 6", ROJO_N, s1=40, s2=38, w=620, h=180),
        dict(a="Jingle", b=("Que", 1), x=570, y=600, w=620, h=340, ang=-1.5, shadow=ROJO_N, draw=armonica),
        pregunta_card(("Que", 1), "¿Qué canción llevarías", "vos al espacio?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
