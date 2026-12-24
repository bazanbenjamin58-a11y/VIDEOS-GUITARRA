"""78 Miriam y los panderos — Historias de la Biblia, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=78, nombre="Miriam y los panderos", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Después de cruzar el mar, la primera fiesta fue con… ¡percusión! Miriam, hermana de Moisés, agarró un pandero y todas las mujeres la siguieron con panderos y danzas. Está en Éxodo quince, veinte. ¿Vos sos más de cuerdas o de percusión?",
           sub=SUB)

def pandero(tp, w, h, t, ki):
    for j in range(3):
        y = h - 60 - j * 26
        pts = [(x, y + 10 * math.sin(x / 40 + t * 3 + j)) for x in range(26, int(w) - 24, 14)]
        tp.line(pts, 8, (70, 120, 190))
    cx, cy = w / 2 + 12 * math.sin(t * 14), h / 2 - 30
    tp.circle(cx, cy, 120, fill=(235, 215, 170), outline=MADERA, w=16)
    for j in range(8):
        a = j * math.pi / 4
        tp.ellipse(cx + 120 * math.cos(a) - 14, cy + 120 * math.sin(a) - 8, cx + 120 * math.cos(a) + 14,
                   cy + 120 * math.sin(a) + 8, fill=DORADO, outline=TINTA, w=3)
    notas(tp, cx + 120, cy - 100, t, TERRA)


SPEC = dict(
    num=78, acabado=True, musica="pop", tema=TEMA,
    gancho=[("CRUZARON EL MAR", WHITE), ("Y FESTEJARON", DORADO), ("CON PANDEROS", WHITE)],
    gancho_hasta="Miriam",
    error="percusion",
    sello=("¡PERCUSIÓN!", TERRA),
    sello_sfx="boom",
    fondos=[(None, 163), ("Miriam", 94), ("Esta", 123)],
    vivo=True, transicion="fundido", ambiente="notas",
    poses=[(None, "festeja"), ("Miriam", "explica"), ("pandero", "brazos_arriba"), ("Esta", "explica"),
           ("Vos", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(pandero, "Miriam", x=705, w=480, h=400, y=1050),
        tarjeta("Miriam", "Esta", "MIRIAM", "HERMANA DE MOISÉS", TERRA, s1=52, s2=36, w=580, h=180),
        tarjeta("Esta", "Vos", "ÉXODO 15:20", "PANDEROS Y DANZAS", TERRA, s1=50, s2=36, w=580, h=180),
        pregunta_card("Vos", "¿Sos más de cuerdas", "o de percusión?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
