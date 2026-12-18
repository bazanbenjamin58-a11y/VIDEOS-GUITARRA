"""81 Mariah tardó 25 años — Navidad, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=81, nombre="Mariah tardó 25 años", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="All I Want for Christmas Is You salió en mil novecientos noventa y cuatro… ¡y tardó veinticinco años en ser número uno en Estados Unidos! No podía entrar al ranking: no salió como single. Recién en dos mil diecinueve llegó a la cima. ¿La cantás en las fiestas?",
           sub=SUB_N)

def anios(tp, w, h, t, ki):
    k = smooth(ramp(t, 0.3, 2.8))
    year = 1994 + int(round(25 * k))
    tp.text(w / 2, 56, "AÑOS ESPERANDO…", "arialblack", 34, ROJO_N)
    tp.text(w / 2, h / 2 - 10, str(year), "arialblack", 118, TINTA)
    tp.rect(50, h / 2 + 68, w - 50, h / 2 + 100, fill=(225, 212, 190), r=15)
    tp.rect(50, h / 2 + 68, 50 + max(32, (w - 100) * k), h / 2 + 100, fill=ROJO_N, r=15)
    if k > 0.98:
        estrella(tp, w - 46, h / 2 - 40, 30 + 6 * math.sin(t * 6), DORADO)
        estrella(tp, 46, h / 2 - 40, 30 + 6 * math.sin(t * 6 + 1), DORADO)
        tp.text(w / 2, h - 40, "¡Nº 1 EN 2019!", "arialblack", 40, VERDE_N)
    else:
        tp.text(w / 2, h - 40, "1994 → 2019", "arialblack", 36, TINTA)


SPEC = dict(
    num=81, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("MARIAH CAREY", WHITE), ("TARDÓ 25 AÑOS", ROJO_N), ("EN SER Nº 1", WHITE)],
    gancho_hasta="podia",
    error="veinticinco",
    sello=("¡25 AÑOS!", VERDE_N),
    sello_sfx="chime",
    fondos=[(None, 41), ("podia", 33), ("Recien", 24)],
    poses=[(None, "señala_arriba"), ("veinticinco", "susto"), ("podia", "encoge"), ("Recien", "festeja"),
           ("cantas", "señala")],
    caras=[(None, None, "feliz"), ("podia", "Recien", "preocupa")],
    cards=[
        heroe(anios, "podia", x=705, w=480, h=400, y=1040),
        tarjeta("podia", "Recien", "1994: NO SALIÓ", "COMO SINGLE", ROJO_N, s1=48, s2=42, w=580, h=180),
        tarjeta("Recien", "cantas", "2019", "¡Nº 1 EN BILLBOARD!", VERDE_N, s1=56, s2=38, w=580, h=180),
        pregunta_card("cantas", "¿La cantás", "en las fiestas?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
