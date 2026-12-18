"""72 Feliz Navidad la escribió un guitarrista — Navidad, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=72, nombre="Feliz Navidad la escribió un guitarrista", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Feliz Navidad, el tema que suena en todas las fiestas, lo escribió un guitarrista. José Feliciano, puertorriqueño y ciego de nacimiento, la grabó en mil novecientos setenta tocando la guitarra él mismo. ¿La sabés tocar?",
           sub=SUB_N)

def acustica(tp, w, h, t, ki):
    guitar(tp, w / 2, h / 2 + 30, 0.62, -90 + 4 * math.sin(t * 3), "acustica")
    cols = (ROJO_N, VERDE_N, DORADO, (80, 140, 220))
    for j in range(9):
        x = 40 + j * (w - 80) / 8
        y = 40 + 14 * math.sin(j * 1.3)
        on = (int(t * 4) + j) % 2
        tp.circle(x, y, 12, fill=cols[j % 4] if on else (90, 80, 70))
    tp.text(w / 2, h - 34, "1970", "arialblack", 42, ROJO_N)


SPEC = dict(
    num=72, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("FELIZ NAVIDAD", WHITE), ("LA ESCRIBIÓ", ROJO_N), ("UN GUITARRISTA", WHITE)],
    gancho_hasta="Jose",
    error="guitarrista",
    sello=("¡UN CRACK!", VERDE_N),
    sello_sfx="chime",
    fondos=[(None, 24), ("Jose", 31), ("grabo", 17)],
    poses=[(None, "festeja"), ("Jose", "explica"), ("sabes", "señala")],
    toca=[("grabo", "sabes", "acustica")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(acustica, "Jose", x=705, w=480, h=400, y=1040),
        tarjeta("Jose", "grabo", "JOSÉ FELICIANO", "PUERTO RICO", ROJO_N, s1=46, s2=40, w=600, h=180),
        tarjeta("grabo", "sabes", "GRABADA EN 1970", "VOZ Y GUITARRA", VERDE_N, s1=44, s2=40, w=600, h=180),
        pregunta_card("sabes", "¿La sabés", "tocar?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
