"""99 Colgaron las arpas en los árboles (Salmo 137) — Biblia, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=99, nombre="Colgaron las arpas en los árboles", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="En Babilonia, los músicos de Israel colgaron sus arpas… ¡en los árboles! Estaban lejos de casa y no "
                 "querían cantar. Lo cuenta el Salmo ciento treinta y siete. Siglos después, ese salmo se volvió la "
                 "canción Rivers of Babylon. ¿La conocías?",
           sub=SUB)


def arpas(tp, w, h, t, ki):
    tp.line([(w / 2, h - 20), (w / 2, 90)], 18, MADERA)
    tp.line([(w / 2, 150), (90, 70)], 10, MADERA)
    tp.line([(w / 2, 150), (w - 90, 70)], 10, MADERA)
    for j, x in enumerate((140, w - 140)):
        a = 6 * math.sin(t * 2 + j)
        y = 110
        tp.line([(x, 78), (x, y)], 3, TINTA)
        tp.poly([(x - 40, y), (x + 40, y), (x + 20 + a, y + 140), (x - 30 + a, y + 140)], outline=DORADO, w=6)
        for s in range(4):
            xs = x - 25 + s * 15 + a * 0.5
            tp.line([(xs, y + 8), (xs + a * 0.3, y + 132)], 2, TINTA)
    tp.text(w / 2, h - 40, "SALMO 137", "arialblack", 40, TERRA, stroke=3, stroke_fill=WHITE)


SPEC = dict(
    num=99, acabado=True, musica="blues", tema=TEMA,
    gancho=[("COLGARON", WHITE), ("SUS ARPAS EN", DORADO), ("¡LOS ÁRBOLES!", WHITE)],
    gancho_hasta="Estaban",
    error="arboles",
    sello=("¡COLGADAS!", TERRA),
    sello_sfx="boom",
    fondos=[(None, 150), ("Estaban", 154), ("Siglos", 92)],
    vivo=True, transicion="fundido", ambiente="hojas",
    poses=[(None, "señala"), ("arboles", "susto"), ("Estaban", "encoge"), ("Siglos", "explica"), ("conocias", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(arpas, "Siglos", x=705, w=480, h=420, y=1040),
        tarjeta("Estaban", "Siglos", "SALMO 137", "JUNTO A LOS RÍOS", TERRA, s1=50, s2=40, w=560, h=180),
        tarjeta("Siglos", "conocias", "RIVERS OF BABYLON", "1970", TERRA, s1=44, s2=46, w=600, h=180),
        pregunta_card("conocias", "¿La", "conocías?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
