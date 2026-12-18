"""98 El último salmo es una lista de instrumentos — Biblia, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=98, nombre="El último salmo es una banda", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="El último salmo de la Biblia es… ¡una lista de instrumentos! Trompeta, arpa, pandero, cuerdas, "
                 "flauta y címbalos, todos alabando juntos. Y termina así: todo lo que respira, alabe al Señor. Es el "
                 "Salmo ciento cincuenta. ¿Vos con qué instrumento te sumarías?",
           sub=SUB)


def lista(tp, w, h, t, ki):
    items = ["TROMPETA", "ARPA", "PANDERO", "CUERDAS", "FLAUTA", "CÍMBALOS"]
    for i, s in enumerate(items):
        k = smooth(ramp(t, 0.15 * i, 0.15 * i + 0.4))
        if k <= 0:
            continue
        y = 60 + i * 52
        tp.text(60, y, "♪", "arialblack", 40, TERRA)
        tp.text(w / 2 + 20, y, s, "arialblack", 40, TINTA)
    tp.text(w / 2, h - 30, "SALMO 150", "arialblack", 42, TERRA)


SPEC = dict(
    num=98, acabado=True, musica="pop", tema=TEMA,
    gancho=[("EL ÚLTIMO SALMO", WHITE), ("ES UNA LISTA", DORADO), ("DE INSTRUMENTOS", WHITE)],
    gancho_hasta="Trompeta",
    error="lista",
    sello=("¡INSTRUMENTOS!", TERRA),
    sello_sfx="chime",
    fondos=[(None, 52), ("Trompeta", 26), ("termina", 51)],
    poses=[(None, "señala"), ("lista", "festeja"), ("Trompeta", "explica"), ("termina", "brazos_arriba"),
           ("sumarias", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(lista, "termina", x=705, w=480, h=420, y=1040),
        tarjeta("Trompeta", "termina", "ARPA, PANDERO", "CUERDAS, CÍMBALOS", TERRA, s1=46, s2=40, w=580, h=180),
        tarjeta("termina", "sumarias", "TODO LO QUE RESPIRA", "SALMO 150", TERRA, s1=40, s2=46, w=600, h=180),
        pregunta_card("sumarias", "¿Con qué instrumento", "te sumarías?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
