"""16 El La 440 — idea nueva, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=16, nombre="La nota con la que afina el mundo", voz="Charon", rate="+8%", max_voz=24.5, max_dur=26.5, tail=1.2,
           texto="¿Cada uno afina como quiere? ¡Error! Casi todo el mundo usa la misma nota de referencia: el La a "
                 "cuatrocientos cuarenta hercios. Es un estándar internacional. Por eso tu guitarra, un piano y una "
                 "orquesta pueden sonar juntos. Tu afinador usa esa nota. Mandáselo a ese amigo que cree que cada uno "
                 "afina como quiere.",
           sub=comun.SUB)


def la440(tp, w, h, t, ki):
    tp.text(w / 2, 70, "LA = 440 Hz", "arialblack", 70, NAVY)
    pts = []
    for j in range(200):
        x = 40 + j * (w - 80) / 199
        pts.append((x, 200 + 45 * math.sin(j / 199 * 22 * math.pi - t * 10)))
    tp.line(pts, 6, PINK)
    tp.text(w / 2, 300, "estándar internacional", "arialblack", 32, GREEN)


SPEC = dict(
    num=16,
    gancho=[("¿CADA UNO", YEL), ("AFINA COMO", WHITE), ("QUIERE?", YEL)],
    gancho_hasta="referencia",
    error=("Error", 0),
    fondos=[(None, 29), ("referencia", 17), ("orquesta", 27)],
    poses=[("Error", "susto"), ("referencia", "explica"), ("estandar", "señala_arriba"), ("guitarra", "festeja"),
           ("afinador", "explica")],
    toca=[("afinador", "Mandaselo", "crema")],
    caras=[("Error", "referencia", "preocupa"), ("guitarra", None, "feliz")],
    cards=[
        dict(a="referencia", b="afinador", x=570, y=560, w=620, h=340, ang=-2, shadow=PINK, draw=la440),
        tarjeta("guitarra", "afinador", "Guitarra + piano", "+ orquesta: juntos", GREEN, ("check", True), y=860, w=540, s1=36, s2=32),
        tarjeta("afinador", "Mandaselo", "Tu afinador", "usa esa nota", BLUE, ("tuner", 0), s1=40, s2=36),
        cta_card("Mandaselo", "a ese amigo que cree que", "cada uno afina como quiere"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
