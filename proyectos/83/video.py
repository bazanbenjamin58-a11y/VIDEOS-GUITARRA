"""83 El tamborilero no está en la Biblia — Navidad, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=83, nombre="El tamborilero no está en la Biblia", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="El tamborilero no aparece en la Biblia. En el pesebre de Belén no hay ningún nene con tambor: la canción la escribió Katherine Davis en Estados Unidos, en mil novecientos cuarenta y uno. Y en español la hizo famosa Raphael. ¿La cantabas de chico?",
           sub=SUB_N)

def tambor(tp, w, h, t, ki):
    estrella(tp, w / 2, 58, 34 + 5 * math.sin(t * 4), DORADO)
    cx, cy = w / 2, h / 2 + 50
    tp.ellipse(cx - 112, cy + 40, cx + 112, cy + 100, fill=(160, 30, 40), outline=TINTA, w=6)
    tp.rect(cx - 112, cy - 50, cx + 112, cy + 70, fill=ROJO_N)
    for j in range(5):
        x0 = cx - 112 + j * 56
        tp.line([(x0, cy - 48), (x0 + 28, cy + 68), (x0 + 56, cy - 48)], 5, DORADO, cap=False)
    tp.line([(cx - 112, cy - 50), (cx - 112, cy + 70)], 6, TINTA)
    tp.line([(cx + 112, cy - 50), (cx + 112, cy + 70)], 6, TINTA)
    tp.ellipse(cx - 112, cy - 80, cx + 112, cy - 20, fill=(240, 228, 200), outline=TINTA, w=6)
    h1, h2 = abs(math.sin(t * 7)), abs(math.sin(t * 7 + 1.57))
    tp.line([(cx - 160, cy - 150), (cx - 40, cy - 52 - 46 * h1)], 10, MADERA)
    tp.circle(cx - 40, cy - 52 - 46 * h1, 9, fill=(240, 228, 200))
    tp.line([(cx + 160, cy - 150), (cx + 40, cy - 52 - 46 * h2)], 10, MADERA)
    tp.circle(cx + 40, cy - 52 - 46 * h2, 9, fill=(240, 228, 200))
    notas(tp, cx + 120, cy - 110, t, ROJO_N)
    tp.text(w / 2, h - 28, "1941", "arialblack", 40, ROJO_N)


SPEC = dict(
    num=83, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("EL TAMBORILERO", WHITE), ("NO ESTÁ", ROJO_N), ("EN LA BIBLIA", WHITE)],
    gancho_hasta="pesebre",
    error="cuarenta",
    sello=("¡DE 1941!", VERDE_N),
    sello_sfx="chime",
    fondos=[(None, 26), ("pesebre", 20), ("espanol", 27)],
    poses=[(None, "encoge"), ("pesebre", "explica"), ("escribio", "señala_arriba"), ("espanol", "festeja"),
           ("cantabas", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(tambor, "pesebre", x=705, w=480, h=400, y=1040),
        tarjeta("pesebre", "escribio", "MATEO 2 Y LUCAS 2", "NINGÚN TAMBOR", ROJO_N, s1=44, s2=40, w=600, h=180),
        tarjeta("escribio", "espanol", "KATHERINE K. DAVIS", "EE. UU., 1941", ROJO_N, s1=40, s2=40, w=600, h=180),
        tarjeta("espanol", "cantabas", "EN ESPAÑOL", "RAPHAEL, 1965", VERDE_N, s1=48, s2=42, w=560, h=180),
        pregunta_card("cantabas", "¿La cantabas", "de chico?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
