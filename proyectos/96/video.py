"""96 Rudolph nació en un folleto — Navidad, fórmula soniko."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=96, nombre="Rudolph nació en un folleto", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Rudolph, el reno de la nariz roja, nació… ¡en un folleto de regalo de una tienda! Lo escribió Robert "
                 "May en mil novecientos treinta y nueve. Diez años después, su cuñado Johnny Marks le hizo la canción, "
                 "y Gene Autry la convirtió en un éxito. ¿La cantabas de chico?",
           sub=SUB_N)


def reno(tp, w, h, t, ki):
    cx, cy = w / 2, h / 2 + 30
    tp.circle(cx, cy, 95, fill=MADERA, outline=TINTA, w=3)
    for s in (-1, 1):
        tp.line([(cx + s * 50, cy - 80), (cx + s * 90, cy - 160), (cx + s * 130, cy - 170)], 9, TINTA)
        tp.line([(cx + s * 75, cy - 130), (cx + s * 120, cy - 120)], 8, TINTA)
        tp.circle(cx + s * 38, cy - 20, 12, fill=TINTA)
    p = 1 + 0.18 * math.sin(t * 9)
    tp.circle(cx, cy + 40, 30 * p + 12, fill=(255, 120, 120))
    tp.circle(cx, cy + 40, 30 * p, fill=ROJO_N)
    tp.text(w / 2, h - 30, "1939", "arialblack", 44, ROJO_N)


SPEC = dict(
    num=96, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("RUDOLPH NACIÓ", WHITE), ("EN UN FOLLETO", ROJO_N), ("DE UNA TIENDA", WHITE)],
    gancho_hasta="escribio",
    error="folleto",
    sello=("¡UN FOLLETO!", ROJO_N),
    sello_sfx="chime",
    fondos=[(None, 54), ("escribio", 55), ("Diez", 24)],
    poses=[(None, "señala"), ("folleto", "susto"), ("escribio", "explica"), ("Diez", "explica"), ("cantabas", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(reno, "Diez", x=705, w=480, h=420, y=1040),
        tarjeta("escribio", "Diez", "ROBERT MAY", "1939", ROJO_N, s1=50, s2=46, w=540, h=180),
        tarjeta("Diez", "cantabas", "JOHNNY MARKS", "Y GENE AUTRY, 1949", VERDE_N, s1=48, s2=38, w=600, h=180),
        pregunta_card("cantabas", "¿La cantabas", "de chico?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
