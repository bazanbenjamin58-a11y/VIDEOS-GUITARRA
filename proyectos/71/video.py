"""71 El villancico que frenó una guerra — Navidad, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=71, nombre="El villancico que frenó una guerra", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="En plena guerra, un villancico frenó los tiros. Navidad de mil novecientos catorce: desde las trincheras, soldados alemanes cantaron Noche de paz, los ingleses respondieron con sus villancicos y salieron a darse la mano. ¿Conocías esta historia?",
           sub=SUB_N)

def trinchera(tp, w, h, t, ki):
    tp.rect(0, 0, w, h, fill=(30, 40, 70), r=18)
    estrella(tp, w / 2, 70, 30 + 5 * math.sin(t * 4), DORADO)
    tp.poly([(0, h - 120), (w * 0.3, h - 150), (w * 0.7, h - 140), (w, h - 115), (w, h), (0, h)], fill=(110, 85, 60))
    for j in range(7):
        x = 30 + j * 70
        tp.line([(x, h - 130), (x + 35, h - 170), (x + 70, h - 130)], 4, (60, 50, 40))
    notas(tp, 60, h - 190, t, WHITE)
    notas(tp, w - 140, h - 190, t + 0.5, WHITE)
    tp.text(w / 2, h - 50, "1914", "arialblack", 44, DORADO)


def manos(tp, w, h, t, ki):
    k = smooth(ramp(t, 0.1, 0.7))
    tp.text(w / 2, 44, "TREGUA DE NAVIDAD", "arialblack", 38, ROJO_N)
    y = h / 2 + 20
    tp.rect(40 + 80 * k, y - 26, 220 + 80 * k, y + 26, fill=(120, 110, 80), outline=TINTA, w=5, r=12)
    tp.rect(w - 220 - 80 * k, y - 26, w - 40 - 80 * k, y + 26, fill=(140, 60, 50), outline=TINTA, w=5, r=12)
    tp.circle(w / 2 - 2, y, 34 * k + 1, fill=(235, 190, 150), outline=TINTA, w=5)
    tp.text(w / 2, h - 40, "ALEMANES  ·  INGLESES", "arialblack", 28, TINTA)


SPEC = dict(
    num=71, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("UN VILLANCICO", WHITE), ("FRENÓ", ROJO_N), ("UNA GUERRA", WHITE)],
    gancho_hasta="Navidad",
    error="Noche",
    sello=("¡TREGUA!", VERDE_N),
    sello_sfx="chime",
    fondos=[(None, 148), ("Navidad", 149), ("ingleses", 148)],
    vivo=True, transicion="fundido", ambiente="luces",
    poses=[(None, "susto"), ("Navidad", "explica"), ("cantaron", "señala_arriba"), ("mano", "festeja"),
           ("Conocias", "señala")],
    caras=[(None, None, "preocupa"), ("cantaron", None, "feliz")],
    cards=[
        heroe(trinchera, "Navidad", x=705, w=480, h=400, y=1040),
        tarjeta("Navidad", "ingleses", "NAVIDAD DE 1914", "NOCHE DE PAZ EN LAS TRINCHERAS", ROJO_N, s1=44, s2=28, w=640, h=180),
        dict(a="ingleses", b="Conocias", x=570, y=600, w=620, h=320, ang=-1.5, shadow=ROJO_N, draw=manos),
        pregunta_card("Conocias", "¿Conocías esta", "historia?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
