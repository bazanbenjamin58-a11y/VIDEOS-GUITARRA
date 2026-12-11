"""3 Con 4 acordes tocás cientos de canciones — idea nueva, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=3, nombre="4 acordes, cientos de canciones", voz="Charon", rate="+8%", max_voz=24.5, max_dur=26.5, tail=1.2,
           texto="¿Necesitás mil acordes para tocar canciones? ¡Error! Con cuatro acordes tocás cientos. Sol, Re, Mi "
                 "menor y Do, en ese orden. Ese mismo giro, cambiando el tono, aparece en temas como Let It Be o With "
                 "or Without You. Aprendé esos cuatro y ya podés tocar. Mandáselo a ese amigo que cree que necesita mil "
                 "acordes.",
           sub=comun.SUB)
CH = [("Sol", "SOL", "G", GREEN), ("Re", "RE", "D", BLUE), ("menor", "MIm", "Em", PINK), ("Do", "DO", "C", ORANGE)]


def chips(tp, w, h, t, ki):
    tp.text(w / 2, 44, "4 ACORDES", "arialblack", 46, NAVY)
    for i, (k, es, en, col) in enumerate(CH):
        kk = pop(t, TT[k] - 0.05, 0.3)
        x = 90 + i * (w - 180) / 3
        if kk <= 0:
            tp.circle(x, 170, 60, outline=(210, 210, 220), w=4)
            continue
        beat = 1 + 0.06 * max(0, math.sin((t - TT[k]) * 6.3)) if t > TT["giro"] else 1
        tp.circle(x, 170, 62 * kk * beat, fill=col)
        tp.text(x, 160, es, "arialblack", 34 * kk, WHITE)
        tp.text(x, 198, en, "arialblack", 22 * kk, WHITE)
        if i < 3 and t > TT[CH[i + 1][0]]:
            tp.poly([(x + 70, 160), (x + 70, 180), (x + 84, 170)], fill=NAVY)


SPEC = dict(
    num=3,
    gancho=[("¿MIL ACORDES", YEL), ("PARA TOCAR?", WHITE)],
    gancho_hasta="cuatro",
    error=("Error", 0),
    fondos=[(None, 24), ("giro", 32)],
    poses=[("Error", "susto"), ("cuatro", "explica"), ("giro", "señala_arriba"), ("Aprende", "festeja")],
    toca=[("Sol", "giro", "crema"), ("Aprende", "Mandaselo", "crema")],
    caras=[("Error", "cuatro", "preocupa"), ("Aprende", None, "feliz")],
    cards=[
        dict(a="cuatro", b="Mandaselo", x=570, y=540, w=620, h=290, ang=-2, shadow=NAVY, draw=chips),
        tarjeta("Let", "Mandaselo", "Let It Be", "With or Without You", PINK, ("guitar", "acustica"), y=840, w=560, s1=38, s2=30),
        cta_card("Mandaselo", "a ese amigo que cree que", "necesita mil acordes"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(
    SPEC, TT, tt={"Sol": ("Sol", 0, "exact"), "Re": ("Re", 0, "exact"), "menor": "menor", "Do": ("Do", 0, "exact"),
                  "giro": "giro"})
