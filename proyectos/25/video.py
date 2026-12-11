"""25 Las cuerdas viejas — guion de Drive, formato nuevo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import PINK, GREEN, RED, YEL, NAVY, WHITE
from formato36 import tarjeta, cta_card
TT = {}
BLUE = (70, 110, 230)
ORANGE = (240, 130, 30)

CFG = dict(num=25, nombre="Las cuerdas viejas", voz="Charon", rate="+8%", max_voz=25.0, max_dur=27.0, tail=1.2,
           texto="¿Tu guitarra suena apagada? Capaz no es la guitarra. El sudor y la mugre oxidan las cuerdas: "
                 "suenan apagadas, se desafinan y lastiman los dedos. Pasá el dedo por abajo de una cuerda: si está "
                 "áspera o negra, cambialas. ¿Una vez por año alcanza? ¡Error! Si tocás todos los días, más o menos "
                 "cada uno o dos meses. Mandáselo a ese amigo que hace un año que no cambia las cuerdas.",
           sub=comun.SUB)


def cuerdas(tp, w, h, t, ki):
    u = smooth(ramp(t, TT["sudor"], 2.0))
    tp.text(w / 2, 44, "Cuerdas oxidadas", "arialblack", 40, NAVY)
    for s in range(6):
        y = 100 + s * 30
        c0, c1 = (225, 225, 232), (70, 55, 40)
        col = tuple(int(lerp(a, b, u * (0.7 + 0.05 * s))) for a, b in zip(c0, c1))
        tp.line([(40, y), (w - 40, y)], 3 + s * 1.2, col, cap=False)
    if u > 0.3:
        for i in range(10):
            x = 60 + (i * 97) % (w - 120)
            y = 100 + (i * 53) % 150
            tp.circle(x, y, 5 * u, fill=(150, 90, 40, 200))
    tp.text(w / 2, 300, "apagadas · desafinan · lastiman", "arialblack", 26, RED)


SPEC = dict(
    num=25,
    gancho=[("¿SUENA", YEL), ("APAGADA?", WHITE)],
    gancho_hasta="sudor",
    error=("Error", 0),
    fondos=[(None, 16), ("Pasa", 10), ("Error", 29)],
    poses=[("Capaz", "encoge"), ("sudor", "explica"), ("Pasa", "señala"), ("año", "piensa"), ("Error", "susto"),
           ("todos", "explica")],
    caras=[("sudor", "Pasa", "preocupa"), ("año", "todos", "preocupa")],
    cards=[
        dict(a="sudor", b="Pasa", x=570, y=560, w=620, h=330, ang=-2, shadow=(150, 90, 40), draw=cuerdas),
        tarjeta("Pasa", "año", "PRUEBA DEL DEDO", "¿áspera o negra? Cambialas", PINK, s1=42, s2=28, w=620),
        tarjeta("todos", "Mandaselo", "Cada 1 o 2 meses", "si tocás todos los días", GREEN, ("cal",), s1=38, s2=28, w=600),
        cta_card("Mandaselo", "a ese amigo que no cambia", "las cuerdas hace un año"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt=dict(sudor="sudor"))
