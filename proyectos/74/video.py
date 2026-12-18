"""74 Villancico viene de villano — Navidad, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=74, nombre="Villancico viene de villano", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="¿Sabías que villancico viene de villano? En la España medieval, los villanos eran los campesinos de las villas, y sus canciones hablaban de cualquier cosa. Con los siglos, los villancicos se quedaron con la Navidad. ¿Cuál es tu favorito?",
           sub=SUB_N)

def villa(tp, w, h, t, ki):
    tp.rect(0, h - 110, w, h, fill=(150, 170, 90), r=0)
    for j, x in enumerate((70, 200, 330)):
        y = h - 110
        tp.rect(x - 50, y - 90, x + 50, y, fill=(225, 200, 160), outline=TINTA, w=5)
        tp.poly([(x - 65, y - 90), (x, y - 150), (x + 65, y - 90)], fill=TERRA, outline=TINTA, w=5)
        tp.rect(x - 14, y - 45, x + 14, y, fill=MADERA)
    notas(tp, 380, h - 220, t, ROJO_N)
    tp.text(w / 2, 46, "LA VILLA", "arialblack", 42, TINTA)
    tp.text(w / 2, h - 50, "SIGLO XV", "arialblack", 36, WHITE)


SPEC = dict(
    num=74, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("VILLANCICO", WHITE), ("VIENE DE", ROJO_N), ("¡VILLANO!", WHITE)],
    gancho_hasta="Espana",
    error="villano",
    sello=("¡VILLANO!", VERDE_N),
    sello_sfx="chime",
    fondos=[(None, 24), ("Espana", 27), ("siglos", 15)],
    poses=[(None, "piensa"), ("villano", "susto"), ("Espana", "explica"), ("siglos", "festeja"), ("Cual", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(villa, "Espana", x=705, w=480, h=400, y=1040),
        tarjeta("Espana", "siglos", "VILLANO = CAMPESINO", "CANCIONES DEL PUEBLO", ROJO_N, s1=40, s2=36, w=620, h=180),
        tarjeta("siglos", "Cual", "SIGLOS DESPUÉS", "SE QUEDARON CON LA NAVIDAD", VERDE_N, s1=44, s2=30, w=640, h=180),
        pregunta_card("Cual", "¿Cuál es tu", "villancico favorito?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
