"""80 Last Christmas no fue número uno — Navidad, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=80, nombre="Last Christmas no fue número uno", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Last Christmas no fue número uno en Inglaterra en mil novecientos ochenta y cuatro… ¡la frenó otra canción navideña! Do They Know It's Christmas, de Band Aid… ¡y ahí cantaba George Michael! Recién llegó al número uno en dos mil veintiuno. ¿Cuál te gusta más?",
           sub=SUB_N)

def ranking(tp, w, h, t, ki):
    tp.rect(0, 0, w, h, fill=(28, 32, 60), r=18)
    for j in range(16):
        x = (j * 37 + 13) % w
        y = (j * 53 + t * 70) % h
        tp.circle(x, y, 3 + j % 3, fill=(235, 240, 255))
    tp.text(w / 2, 50, "RANKING UK · 1984", "arialblack", 34, DORADO)
    tp.rect(30, 100, w - 30, 190, fill=(245, 235, 210), outline=TINTA, w=5, r=12)
    tp.text(72, 145, "1", "arialblack", 58, ROJO_N)
    tp.text(112, 145, "BAND AID", "arialblack", 40, TINTA, anchor="lm")
    up = 34 * max(0.0, math.sin(t * 5))
    tp.rect(30, 215 - up, w - 30, 305 - up, fill=(255, 250, 240), outline=TINTA, w=5, r=12)
    tp.text(72, 260 - up, "2", "arialblack", 58, VERDE_N)
    tp.text(112, 260 - up, "LAST CHRISTMAS", "arialblack", 30, TINTA, anchor="lm")
    tp.text(w / 2, h - 40, "5 SEMANAS EN EL Nº 2", "arialblack", 28, WHITE)


SPEC = dict(
    num=80, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("LAST CHRISTMAS", WHITE), ("NO FUE Nº 1", ROJO_N), ("¿SABÉS POR QUÉ?", WHITE)],
    gancho_hasta="Do",
    error="Michael",
    sello=("¡ÉL MISMO!", VERDE_N),
    sello_sfx="chime",
    fondos=[(None, 24), ("Do", 32), ("Recien", 23)],
    poses=[(None, "piensa"), ("frenó", "susto"), ("Do", "explica"), ("Michael", "encoge"), ("Recien", "festeja"),
           ("Cual", "señala")],
    caras=[(None, None, "feliz"), ("frenó", "Do", "preocupa")],
    cards=[
        heroe(ranking, "Do", x=705, w=480, h=400, y=1040),
        tarjeta("Do", "Recien", "Nº 1: BAND AID", "LAST CHRISTMAS: Nº 2", ROJO_N, s1=46, s2=36, w=620, h=180),
        tarjeta("Recien", "Cual", "2021", "¡POR FIN Nº 1!", VERDE_N, s1=56, s2=44, w=520, h=180),
        pregunta_card("Cual", "¿Cuál de las dos", "te gusta más?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
