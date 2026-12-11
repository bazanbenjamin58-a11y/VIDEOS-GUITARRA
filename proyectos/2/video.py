"""2 La primera cuerda es la más finita — idea nueva, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=2, nombre="La primera cuerda es la más finita", voz="Charon", rate="+8%", max_voz=24.5, max_dur=26.5, tail=1.2,
           texto="¿La primera cuerda es la de arriba? ¡Error! La primera es la más finita, la que queda abajo cuando "
                 "agarrás la guitarra. Y la sexta es la más gruesa, la de arriba. Se cuentan de la más aguda a la más "
                 "grave: Mi, Si, Sol, Re, La, Mi. Mandáselo a ese amigo que dice que la primera es la de arriba.",
           sub=comun.SUB)
NOTAS = ["Mi", "La", "Re", "Sol", "Si", "Mi"]  # de arriba (6ª) a abajo (1ª)


def cuerdas(tp, w, h, t, ki):
    tp.text(w / 2, 40, "Así la ves al tocar", "arialblack", 34, NAVY)
    hi1 = pop(t, TT["finita"], 0.3)
    hi6 = pop(t, TT["sexta"], 0.3)
    notas = t > TT["cuentan"]
    for i in range(6):
        num = 6 - i
        y = 90 + i * 38
        grosor = 2 + (5 - (num - 1)) * 1.4 if False else 2 + (num - 1) * 1.3
        col = (200, 200, 210)
        if num == 1 and hi1 > 0:
            col = PINK
        if num == 6 and hi6 > 0:
            col = BLUE
        tp.line([(130, y), (w - 40, y)], grosor + (3 if col != (200, 200, 210) else 0), col, cap=False)
        tp.circle(80, y, 17, fill=col if col != (200, 200, 210) else NAVY)
        tp.text(80, y + 1, str(num), "arialblack", 22, WHITE)
        if notas:
            kk = pop(t, TT["cuentan"] + 0.25 * (5 - i), 0.25)
            if kk > 0:
                tp.rect(w - 120, y - 16, w - 50, y + 16, fill=YEL, r=12)
                tp.text(w - 85, y + 1, NOTAS[i], "arialblack", 22 * kk, NAVY)
    if hi1 > 0 and not notas:
        tp.text(w / 2 + 40, 312, "1ª = la más finita", "arialblack", 30, PINK)


SPEC = dict(
    num=2,
    gancho=[("¿LA 1ª ES LA", YEL), ("DE ARRIBA?", WHITE)],
    gancho_hasta="finita",
    error=("Error", 0),
    fondos=[(None, 16), ("sexta", 14)],
    poses=[("Error", "susto"), ("finita", "explica"), ("abajo", "señala"), ("sexta", "señala_arriba"),
           ("cuentan", "explica")],
    toca=[("finita", "cuentan", "acustica")],
    caras=[("Error", "finita", "preocupa")],
    cards=[
        dict(a="finita", b="Mandaselo", x=570, y=580, w=620, h=340, ang=-1.5, shadow=PINK, draw=cuerdas),
        cta_card("Mandaselo", "a ese amigo que dice que", "la primera es la de arriba"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(finita="finita", sexta="sexta", cuentan="cuentan"))
