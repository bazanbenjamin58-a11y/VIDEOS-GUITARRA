"""89 La orquesta de Babilonia — Historias de la Biblia, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=89, nombre="La orquesta de Babilonia", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="En Babilonia, una orquesta era la señal… ¡para arrodillarse! El rey ordenó que, al sonar la música, todos adoraran una estatua de oro. Tres jóvenes se negaron, los tiraron a un horno de fuego… ¡y salieron sin quemarse! Daniel tres. ¿La conocías?",
           sub=SUB)

def estatua(tp, w, h, t, ki):
    cx = w / 2
    tp.rect(cx - 74, h - 124, cx + 74, h - 74, fill=(200, 170, 90), outline=TINTA, w=5)
    tp.rect(cx - 40, 112, cx + 40, h - 124, fill=DORADO, outline=TINTA, w=5, r=10)
    tp.circle(cx, 84, 30, fill=DORADO, outline=TINTA, w=5)
    tp.line([(cx - 20, 132), (cx - 20, h - 146)], 6, (255, 232, 160))
    hx, hy = 70, 150
    tp.poly([(hx - 30, hy + 10), (hx + 30, hy - 30), (hx + 40, hy - 14), (hx - 22, hy + 24)], fill=(225, 200, 150),
            outline=TINTA, w=3)
    tp.line([(44, 270), (150, 238)], 9, MADERA)
    for j in range(4):
        tp.circle(64 + j * 22, 264 - j * 6.6, 3, fill=TINTA)
    ax, ay = w - 92, 196
    tp.line([(ax - 46, ay + 70), (ax - 40, ay - 70), (ax + 46, ay - 40)], 9, MADERA)
    for j in range(5):
        tp.line([(ax - 32 + j * 15, ay - 60 + j * 5), (ax - 32 + j * 15, ay + 66)], 2, TINTA, cap=False)
    notas(tp, 60, 112, t, TERRA)
    notas(tp, w - 130, 112, t + 0.4, TERRA)
    tp.text(w / 2, h - 34, "DANIEL 3", "arialblack", 38, TERRA)


SPEC = dict(
    num=89, acabado=True, musica="rock", tema=TEMA,
    gancho=[("UNA ORQUESTA", WHITE), ("ERA LA SEÑAL", DORADO), ("PARA ARRODILLARSE", WHITE)],
    gancho_hasta="rey",
    error="negaron",
    sello=("¡SE NEGARON!", TERRA),
    sello_sfx="boom",
    fondos=[(None, 154), ("rey", 95), ("Tres", 155)],
    vivo=True, transicion="circulo", ambiente="luces",
    poses=[(None, "susto"), ("rey", "explica"), ("Tres", "encoge"), ("horno", "susto"), ("salieron", "festeja"),
           ("conocias", "señala")],
    caras=[(None, None, "preocupa"), ("salieron", None, "feliz")],
    cards=[
        heroe(estatua, "rey", x=705, w=480, h=400, y=1050),
        tarjeta("rey", "Tres", "DANIEL 3:5", "CUERNO, FLAUTA, ARPA…", TERRA, s1=50, s2=36, w=600, h=180),
        tarjeta("Tres", "conocias", "SADRAC, MESAC", "Y ABED-NEGO", TERRA, s1=46, s2=42, w=580, h=180),
        pregunta_card("conocias", "¿Conocías esta", "historia?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
