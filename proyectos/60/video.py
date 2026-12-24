"""60 La canción prohibida en las tiendas de guitarras — fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, YEL, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
ROJO = (230, 40, 50)
TINTA = (40, 25, 15)

CFG = dict(num=60, nombre="La canción prohibida", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Hay una canción prohibida en las tiendas de guitarras. ¡Stairway to Heaven! El chiste se hizo famoso "
                 "con la película El mundo según Wayne: un cartel decía No Stairway. ¿La razón? Todo el mundo la "
                 "tocaba al probar una guitarra. ¿Cuál es el primer riff que tocás vos?",
           sub=dict(comun.SUB, hi=(255, 90, 90), stroke_col=NAVY, shadow=NAVY))


def cartel(tp, w, h, t, ki):
    cx, cy, r = w / 2, h / 2, 170
    k = pop(t, 0.4, 0.4)
    tp.text(cx, cy - 34, "STAIRWAY", "arialblack", 40, TINTA)
    tp.text(cx, cy + 30, "TO HEAVEN", "arialblack", 32, TINTA)
    if k > 0:
        rr = r * k
        tp.ellipse(cx - rr, cy - rr, cx + rr, cy + rr, outline=ROJO, w=26)
        d = rr * 0.7
        tp.line([(cx - d, cy - d), (cx + d, cy + d)], 26, ROJO)


SPEC = dict(
    num=60, acabado=True, musica="rock",
    tema=dict(estilo="cuaderno", acento=ROJO),
    gancho=[("LA CANCIÓN", WHITE), ("PROHIBIDA", ROJO)],
    gancho_hasta="chiste",
    error="Stairway",
    sello=("¡PROHIBIDA!", ROJO),
    fondos=[(None, 88), ("chiste", 104), ("razon", 83)],
    vivo=True, transicion="persiana", ambiente="notas",
    poses=[(None, "señala_arriba"), ("Stairway", "susto"), ("chiste", "explica"), ("cartel", "señala_arriba"),
           ("razon", "encoge"), ("Todo", "explica"), ("primer", "señala")],
    toca=[("Todo", "primer", "crema")],
    caras=[("razon", None, "feliz")],
    cards=[
        heroe(cartel, "chiste", x=705, w=480, h=420),
        tarjeta("chiste", "razon", "EL MUNDO SEGÚN WAYNE", "\"NO STAIRWAY\"", ROJO, s1=36, s2=48, w=620, h=180),
        tarjeta("razon", "primer", "TODOS LA TOCABAN", "AL PROBAR UNA GUITARRA", ROJO, s1=40, s2=32, w=620, h=180),
        pregunta_card("primer", "¿Cuál es el primer", "riff que tocás vos?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
