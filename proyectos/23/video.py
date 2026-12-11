"""23 ¿Las guitarras viejas suenan mejor? — guion de Drive, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=23, nombre="Las guitarras viejas suenan mejor", voz="Charon", rate="+8%", max_voz=25.0, max_dur=27.0, tail=1.2,
           texto="¿Las guitarras viejas suenan mejor? Algo de eso hay: la madera se seca con los años, y en las "
                 "acústicas puede vibrar más. Pero pasa otra cosa: las viejas que llegaron hasta hoy son las buenas. "
                 "Las malas se rompieron o se tiraron hace rato. ¿Entonces todas las viejas suenan mejor? ¡Error! "
                 "Sobrevivieron las mejores. Mandáselo a ese amigo que dice que las viejas suenan mejor.",
           sub=comun.SUB)
KINDS = ["acustica", "criolla", "electrica", "acustica", "criolla", "electrica"]
MALAS = {1, 3, 4}


def sobreviven(tp, w, h, t, ki):
    tp.text(w / 2, 44, "Las que llegaron hasta hoy", "arialblack", 34, NAVY)
    u = smooth(ramp(t, TT["malas"], 0.9))
    for i, kd in enumerate(KINDS):
        x = 80 + i * (w - 160) / 5
        y = 235
        ang = 0
        if i in MALAS:
            y += 260 * u * u
            ang = 70 * u
        comun.guitar(tp, x, y + 40, 0.34, ang, kd)
    if u > 0.9:
        kk = pop(t, TT["Sobrevivieron"], 0.3)
        if kk > 0:
            tp.text(w / 2, 318, "SOBREVIVIERON LAS MEJORES", "arialblack", 30 * kk, GREEN)


SPEC = dict(
    num=23,
    gancho=[("¿LAS VIEJAS", YEL), ("SUENAN MEJOR?", WHITE)],
    gancho_hasta="madera",
    error=("Error", 0),
    fondos=[(None, 40), ("madera", 45), ("malas", 22), ("Sobrevivieron", 18)],
    poses=[("madera", "explica"), ("Pero", "señala_arriba"), ("malas", "encoge"), ("Entonces", "piensa"),
           ("Error", "susto"), ("Sobrevivieron", "festeja")],
    caras=[("malas", "Entonces", "preocupa"), ("Sobrevivieron", None, "feliz")],
    cards=[
        tarjeta("madera", "Pero", "La madera se seca", "algo de verdad hay", BLUE, ("check", True), s1=34, s2=32),
        dict(a="Pero", b="Mandaselo", x=575, y=620, w=630, h=360, ang=1.5, shadow=GREEN, draw=sobreviven),
        cta_card("Mandaselo", "a ese amigo que dice que", "las viejas suenan mejor"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(
    SPEC, TT, tt=dict(malas="malas", Sobrevivieron="Sobrevivieron"),
    extra=lambda ctx: [(TT["malas"] + 0.5, sfx("boom", 0.5), 0.3)])
