"""97 Grabó a los 13, número 1 a los 78 — Navidad, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=97, nombre="Número uno 65 años después", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Rockin' Around the Christmas Tree la grabó Brenda Lee con trece años… ¡y llegó al número uno a los "
                 "setenta y ocho! Fue en dos mil veintitrés, sesenta y cinco años después de grabarla. Nunca es tarde "
                 "para un hit. ¿Cuál es tu tema navideño favorito?",
           sub=SUB_N)


def disco(tp, w, h, t, ki):
    cx, cy = w / 2, h / 2 + 20
    a = t * 4
    tp.circle(cx, cy, 140, fill=(25, 25, 28))
    for r in (120, 100, 80):
        tp.arc(cx, cy, r, math.degrees(a), math.degrees(a) + 220, 2, (70, 70, 75))
    tp.circle(cx, cy, 45, fill=ROJO_N)
    tp.circle(cx, cy, 6, fill=WHITE)
    k = smooth(ramp(t, 0.3, 1.3))
    tp.text(70, 60, "13", "arialblack", 60, VERDE_N)
    tp.text(w - 70, 60, "78" if k > 0.5 else "?", "arialblack", 60, ROJO_N)
    tp.text(w / 2, h - 28, "N° 1 EN 2023", "arialblack", 40, ROJO_N)


SPEC = dict(
    num=97, acabado=True, musica="rock", tema=TEMA_N,
    gancho=[("LA GRABÓ CON 13", WHITE), ("¡Y FUE NÚMERO 1", ROJO_N), ("A LOS 78!", WHITE)],
    gancho_hasta="Fue",
    error="setenta",
    sello=("¡A LOS 78!", ROJO_N),
    sello_sfx="chime",
    fondos=[(None, 55), ("Fue", 31), ("Nunca", 24)],
    poses=[(None, "señala"), ("setenta", "festeja"), ("Fue", "explica"), ("Nunca", "brazos_arriba"),
           ("favorito", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(disco, "Nunca", x=705, w=480, h=420, y=1040),
        tarjeta("Fue", "Nunca", "2023: NÚMERO 1", "65 AÑOS DESPUÉS", ROJO_N, s1=48, s2=40, w=580, h=180),
        tarjeta("Nunca", "favorito", "BRENDA LEE", "ROCKIN' AROUND...", VERDE_N, s1=50, s2=38, w=580, h=180),
        pregunta_card("favorito", "¿Tu tema navideño", "favorito?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
