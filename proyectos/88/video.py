"""88 120 trompetas como una sola — Historias de la Biblia, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=88, nombre="120 trompetas como una sola", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Ciento veinte trompetas sonaron… ¡como si fueran una sola! Fue en la inauguración del templo de Salomón: los cantores y los músicos tocaron todos a una, y una nube llenó el templo. Está en Segunda de Crónicas cinco. ¿Te imaginás ese sonido?",
           sub=SUB)

def trompetas(tp, w, h, t, ki):
    tp.text(w / 2, 52, "120", "arialblack", 66, TERRA)
    k = smooth(ramp(t, 0.0, 1.6))
    for f in range(4):
        for c in range(6):
            if f * 6 + c >= 24 * k + 1:
                continue
            x = 62 + c * 72
            y = 120 + f * 56 + 3 * math.sin(t * 9 + c + f)
            tp.line([(x - 30, y), (x + 12, y)], 6, DORADO)
            tp.poly([(x + 10, y - 4), (x + 32, y - 16), (x + 32, y + 16), (x + 10, y + 4)], fill=DORADO,
                    outline=TINTA, w=2)
            tp.circle(x - 30, y, 4, fill=TINTA)
    for j in range(3):
        r = 30 + ((t * 110 + j * 40) % 120)
        tp.arc(w / 2, h - 30, r, 205, 335, 4, TERRA)
    tp.text(w / 2, h - 30, "COMO UNA SOLA", "arialblack", 32, TINTA)


SPEC = dict(
    num=88, acabado=True, musica="rock", tema=TEMA,
    gancho=[("120 TROMPETAS", WHITE), ("SONANDO", DORADO), ("COMO UNA SOLA", WHITE)],
    gancho_hasta="inauguracion",
    error="nube",
    sello=("¡UNA NUBE!", TERRA),
    sello_sfx="boom",
    fondos=[(None, 164), ("inauguracion", 153), ("Esta", 95)],
    vivo=True, transicion="circulo", ambiente="luces",
    poses=[(None, "brazos_arriba"), ("inauguracion", "explica"), ("tocaron", "festeja"), ("nube", "susto"),
           ("Esta", "explica"), ("imaginas", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(trompetas, "inauguracion", x=705, w=480, h=400, y=1050),
        tarjeta("inauguracion", "Esta", "TEMPLO DE SALOMÓN", "LA INAUGURACIÓN", TERRA, s1=42, s2=38, w=600, h=180),
        tarjeta("Esta", "imaginas", "2 CRÓNICAS 5", "120 TROMPETAS", TERRA, s1=50, s2=42, w=560, h=180),
        pregunta_card("imaginas", "¿Te imaginás", "ese sonido?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
