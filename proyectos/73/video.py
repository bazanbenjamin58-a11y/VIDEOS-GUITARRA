"""73 El single más vendido es navideño — Navidad, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
from personajes import guitar
from tema_biblia import *
TT = {}

CFG = dict(num=73, nombre="El single más vendido es navideño", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="El single más vendido de la historia es… ¡un villancico! White Christmas, de Bing Crosby. Según Guinness, vendió más de cincuenta millones de copias. Ni los Beatles ni Elvis lo pudieron superar. ¿Lo escuchaste alguna vez?",
           sub=SUB_N)

def vinilo(tp, w, h, t, ki):
    cx, cy, r = w / 2, h / 2 - 5, 150
    tp.circle(cx, cy, r, fill=(25, 25, 30))
    for rr in (130, 110, 90):
        tp.circle(cx, cy, rr, outline=(60, 60, 70), w=3)
    tp.circle(cx, cy, 55, fill=ROJO_N)
    a = t * 4
    tp.line([(cx + 20 * math.cos(a), cy + 20 * math.sin(a)), (cx + 120 * math.cos(a), cy + 120 * math.sin(a))], 5, (90, 90, 100))
    tp.circle(cx, cy, 8, fill=WHITE)
    tp.text(cx, h - 26, "WHITE CHRISTMAS", "arialblack", 34, ROJO_N)
    for j in range(5):
        x = (40 + j * 100 + t * 40) % w
        y = (30 + j * 57 + t * 90) % (h - 60)
        tp.circle(x, y, 7, fill=WHITE)


SPEC = dict(
    num=73, acabado=True, musica="pop", tema=TEMA_N,
    gancho=[("EL SINGLE", WHITE), ("MÁS VENDIDO", DORADO), ("¡ES NAVIDEÑO!", WHITE)],
    gancho_hasta="White",
    error="millones",
    sello=("¡50 MILLONES!", VERDE_N),
    sello_sfx="chime",
    fondos=[(None, 17), ("White", 24), ("Ni", 29)],
    poses=[(None, "señala_arriba"), ("White", "explica"), ("millones", "festeja"), ("Ni", "encoge"),
           ("escuchaste", "señala")],
    caras=[(None, None, "feliz")],
    cards=[
        heroe(vinilo, "White", x=705, w=480, h=400, y=1040),
        tarjeta("White", "Ni", "BING CROSBY", "GRABADA EN 1942", ROJO_N, s1=48, s2=38, w=580, h=180),
        tarjeta("Ni", "escuchaste", "+50 MILLONES", "DE COPIAS (GUINNESS)", VERDE_N, s1=50, s2=34, w=600, h=180),
        pregunta_card("escuchaste", "¿Lo escuchaste", "alguna vez?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
