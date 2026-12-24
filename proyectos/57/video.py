"""57 Blackie: armada con tres guitarras viejas — fórmula nueva, pop, tarjetas blancas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE, NAVY, PINK
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
TT = {}
NEGRO = (25, 25, 30)
VERDE = (30, 160, 90)

CFG = dict(num=57, nombre="Blackie, armada con tres guitarras", voz="Charon", rate="+6%", max_voz=17.0,
           max_dur=19.0, tail=1.2,
           texto="Una guitarra armada con partes de otras tres… se vendió por casi un millón de dólares. Eric Clapton "
                 "compró Stratocaster viejas y, con lo mejor de tres, armó una sola: Blackie. Después la subastó a "
                 "beneficio. ¿Te animarías a armar la tuya?",
           sub=dict(comun.SUB, hi=(255, 80, 150), stroke_col=NAVY, shadow=NAVY))


def tres(tp, w, h, t, ki):
    k = smooth(ramp(t, 0.5, 1.0))
    cols = ("crema", "electrica", "crema")
    tp.text(w / 2, 50, "3 VIEJAS = 1", "arialblack", 48, NAVY)
    for j, c in enumerate(cols):
        # tres guitarras acostadas, una sobre otra, que se juntan en una sola
        guitar(tp, w / 2 + 75, h / 2 + 22 + (j - 1) * 92 * (1 - k), 0.42 + 0.08 * k, -90 + (j - 1) * 5 * (1 - k), c)
    if k > 0.95:
        tp.text(w / 2, h - 40, "CASI US$ 1 MILLÓN", "arialblack", 38, VERDE)


SPEC = dict(
    num=57,
    acabado=True,
    musica="pop",
    gancho=[("ARMADA CON 3", WHITE), ("GUITARRAS VIEJAS", PINK)],
    gancho_hasta="Clapton",
    error="Blackie",
    sello=("¡BLACKIE!", NEGRO),
    sello_sfx="chime",
    fondos=[(None, 147), ("mejor", 80), ("subasto", 91)],
    vivo=True, transicion="barrido", ambiente="luces",
    poses=[(None, "señala_arriba"), ("millon", "susto"), ("Clapton", "explica"), ("tres", "señala_arriba"),
           ("Blackie", "festeja"), ("subasto", "explica"), ("animarias", "señala")],
    toca=[("Blackie", "subasto", "electrica")],
    caras=[("Blackie", None, "feliz")],
    cards=[
        heroe(tres, "Clapton", x=705, w=480, h=440),
        tarjeta("Clapton", "subasto", "ERIC CLAPTON", "STRATOCASTER VIEJAS", PINK, s1=44, s2=36, w=620, h=180),
        tarjeta("subasto", "animarias", "SUBASTA 2004", "US$ 959.500", VERDE, s1=42, s2=48, w=560, h=190),
        pregunta_card("animarias", "¿Te animarías a", "armar la tuya?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
