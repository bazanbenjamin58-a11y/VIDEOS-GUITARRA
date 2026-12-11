"""13 Fender bautizó al revés el trémolo y el vibrato — idea nueva, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=13, nombre="Trémolo y vibrato al revés", voz="Charon", rate="+8%", max_voz=24.5, max_dur=26.5, tail=1.2,
           texto="¿La palanca de la Strato es un trémolo? ¡Error! La palanca cambia la altura de la nota: eso es "
                 "vibrato. Y el efecto de los amplificadores Fender que decía vibrato cambia el volumen: eso es "
                 "trémolo. Fender los bautizó al revés, y el nombre quedó para siempre. Mandáselo a ese amigo que le "
                 "dice trémolo a la palanca.",
           sub=comun.SUB)


def ondas(tp, w, h, t, ki):
    for i, (tit, sub, col, k) in enumerate((("VIBRATO", "cambia la altura", BLUE, "altura"),
                                            ("TRÉMOLO", "cambia el volumen", PINK, "volumen"))):
        kk = pop(t, TT[k] - 0.1, 0.35)
        if kk <= 0:
            continue
        y0 = 60 + i * 160
        tp.text(40, y0, tit, "arialblack", 40 * kk, col, anchor="lm")
        tp.text(w - 40, y0 + 4, sub, "arialblack", 26 * kk, NAVY, anchor="rm")
        pts = []
        for j in range(160):
            x = 40 + j * (w - 80) / 159
            u = j / 159 * 14 * math.pi + t * 6
            if i == 0:
                fase = 14 * math.pi * j / 159 + 2.2 * math.sin(j / 159 * 3 * math.pi + t * 2)
                y = 32 * math.sin(fase + t * 6)
            else:
                y = 32 * (0.55 + 0.45 * math.sin(j / 159 * 3 * math.pi + t * 2)) * math.sin(u)
            pts.append((x, y0 + 75 + y))
        tp.line(pts, 5, col)


SPEC = dict(
    num=13,
    gancho=[("¿PALANCA =", YEL), ("TRÉMOLO?", WHITE)],
    gancho_hasta="altura",
    error=("Error", 0),
    fondos=[(None, 7), ("amplificadores", 9), ("bautizo", 41)],
    poses=[("Error", "susto"), ("altura", "explica"), ("amplificadores", "señala"), ("volumen", "explica"),
           ("bautizo", "encoge")],
    toca=[("altura", "amplificadores", "electrica")],
    caras=[("Error", "altura", "preocupa"), ("bautizo", None, "feliz")],
    cards=[
        dict(a="altura", b="bautizo", x=570, y=580, w=620, h=340, ang=-1.5, shadow=NAVY, draw=ondas),
        tarjeta("bautizo", "Mandaselo", "Fender los nombró", "AL REVÉS", RED, s1=40, s2=56, w=560),
        cta_card("Mandaselo", "a ese amigo que le dice", "trémolo a la palanca"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(altura="altura", volumen="volumen"))
