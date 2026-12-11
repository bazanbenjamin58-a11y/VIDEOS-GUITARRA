"""18 Las 5 cosas que nadie revisa — guion de Drive, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=18, nombre="Las 5 cosas que nadie revisa", voz="Charon", rate="+8%", max_voz=25.0, max_dur=27.0, tail=1.2,
           texto="¿Revisás una usada solo mirándola? ¡Error! Hay cinco cosas que casi nadie revisa. Uno: los trastes; "
                 "si tienen pocitos, están gastados. Dos: perillas y ficha; si hacen ruido, hay que limpiar o cambiar. "
                 "Tres: la altura de las cuerdas. Cuatro: la unión del mástil con el cuerpo, sin grietas. Y cinco: "
                 "probala enchufada, siempre. Mandáselo a ese amigo que va a revisar una usada.",
           sub=comun.SUB)
ITEMS = [("Uno", "Trastes sin pocitos"), ("Dos", "Perillas y ficha sin ruido"), ("Tres", "Cuerdas no muy altas"),
         ("Cuatro", "Unión mástil-cuerpo sana"), ("cinco", "Probala enchufada")]


def lista(tp, w, h, t, ki):
    tp.text(w / 2, 44, "5 COSAS A REVISAR", "arialblack", 40, NAVY)
    for i, (k, txt) in enumerate(ITEMS):
        kk = pop(t, TT[k] - 0.05, 0.3)
        y = 110 + i * 64
        if kk <= 0:
            tp.circle(50, y, 22, outline=(200, 200, 210), w=3)
            continue
        tp.circle(50, y, 24 * kk, fill=PINK)
        tp.text(50, y + 1, str(i + 1), "arialblack", 28 * kk, WHITE)
        tp.text(92, y, txt, "arialblack", 30, NAVY, anchor="lm")
        if t > TT[k] + 0.6:
            comun.check(tp, w - 44, y, 20, True)


SPEC = dict(
    num=18,
    gancho=[("5 COSAS QUE", YEL), ("NADIE REVISA", WHITE)],
    gancho_hasta="Uno",
    error=("Error", 0),
    fondos=[(None, 14), ("Uno", 46), (("cinco", 1), 7)],
    poses=[("Error", "susto"), ("Hay", "explica"), ("Uno", "señala"), ("Dos", "explica"), ("Tres", "señala"),
           ("Cuatro", "explica"), (("cinco", 1), "festeja")],
    toca=[("probala", "Mandaselo", "crema")],
    caras=[("Error", "Hay", "preocupa"), ("probala", None, "feliz")],
    cards=[
        dict(a="Uno", b="Mandaselo", x=575, y=600, w=630, h=420, ang=-1.5, shadow=GREEN, draw=lista),
        cta_card("Mandaselo", "a ese amigo que va a", "revisar una usada"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(
    SPEC, TT, tt={"Uno": "Uno", "Dos": "Dos", "Tres": "Tres", "Cuatro": "Cuatro", "cinco": ("cinco", 1)},
    extra=lambda ctx: [(TT[k] + 0.6, sfx("ding", 0.5), 0.2) for k, _ in ITEMS])
