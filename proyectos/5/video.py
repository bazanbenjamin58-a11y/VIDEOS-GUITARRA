"""5 Cuerdas de acero en la criolla — idea nueva, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=5, nombre="Cuerdas de acero en la criolla", voz="Charon", rate="+8%", max_voz=24.5, max_dur=26.5, tail=1.2,
           texto="¿Le ponés cuerdas de acero a la criolla? ¡Error! La criolla está hecha para nylon, que tira mucho "
                 "menos. El acero tira casi el doble: puede levantar el puente o torcer el mástil, porque muchas "
                 "criollas no tienen alma de metal. Si querés sonido de acero, buscá una acústica. Mandáselo a ese "
                 "amigo que le quiere poner acero a la criolla.",
           sub=comun.SUB)


def tension(tp, w, h, t, ki):
    tp.text(w / 2, 44, "Cuánto tiran las cuerdas", "arialblack", 36, NAVY)
    for i, (lab, val, col, k) in enumerate((("Nylon", 0.5, GREEN, "nylon"), ("Acero", 1.0, RED, "doble"))):
        y = 120 + i * 100
        kk = smooth(ramp(t, TT[k], 0.9))
        tp.text(40, y, lab, "arialblack", 34, NAVY, anchor="lm")
        tp.rect(190, y - 24, w - 50, y + 24, fill=(232, 232, 240), r=24)
        if kk > 0:
            tp.rect(190, y - 24, 190 + max(48, (w - 240) * val * kk), y + 24, fill=col, r=24)
    if t > TT["doble"] + 0.6:
        tp.text(w / 2, 320, "¡casi el doble!", "arialblack", 34, RED)


SPEC = dict(
    num=5,
    gancho=[("¿ACERO EN LA", YEL), ("CRIOLLA?", WHITE)],
    gancho_hasta="nylon",
    error=("Error", 0),
    fondos=[(None, 11), ("puente", 44), ("acustica", 38)],
    poses=[("Error", "susto"), ("nylon", "explica"), ("doble", "señala_arriba"), ("puente", "encoge"),
           ("alma", "explica"), ("acustica", "festeja")],
    toca=[("acustica", "Mandaselo", "acustica")],
    caras=[("Error", "nylon", "preocupa"), ("puente", "acustica", "preocupa"), ("acustica", None, "feliz")],
    cards=[
        dict(a="nylon", b="puente", x=570, y=560, w=620, h=350, ang=-2, shadow=RED, draw=tension),
        tarjeta("puente", "acustica", "Levanta el puente", "o tuerce el mástil", RED, ("check", False), s1=36, s2=34),
        tarjeta("alma", "acustica", "Muchas criollas", "no tienen alma", BLUE, ("guitar", "criolla"), y=840, w=540, s1=36, s2=34),
        tarjeta("acustica", "Mandaselo", "¿Sonido de acero?", "buscá una acústica", GREEN, ("guitar", "acustica"), s1=36, s2=34),
        cta_card("Mandaselo", "a ese amigo que le quiere", "poner acero a la criolla"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(nylon="nylon", doble="doble"))
