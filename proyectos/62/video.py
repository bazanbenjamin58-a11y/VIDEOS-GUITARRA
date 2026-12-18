"""62 Jericó: muros derribados con música — Historias de la Biblia, fórmula nueva + voz enérgica."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import WHITE
from formato36 import tarjeta, pregunta_card, heroe
TT = {}
TINTA = (70, 40, 20)
DORADO = (214, 160, 60)
TERRA = (180, 80, 40)
MADERA = (150, 95, 50)
TEMA = dict(barra=(95, 52, 25), num=DORADO, num_txt=(50, 25, 10), gancho_borde=(70, 38, 18), card=(242, 228, 196),
            borde=(120, 75, 35), tinta=TINTA, estilo="pergamino", acento=TERRA)
SUB = dict(comun.SUB, hi=(255, 196, 90), stroke_col=(60, 30, 12), shadow=(60, 30, 12))

CFG = dict(num=62, nombre="Jericó, muros derribados con música", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Unas murallas gigantes se cayeron… ¡con música! La Biblia cuenta que en Jericó, siete sacerdotes "
                 "tocaron trompetas de cuerno de carnero, el pueblo gritó y las murallas cayeron. Está en Josué, "
                 "capítulo seis. ¿Conocías esta historia?",
           sub=SUB)


def muralla(tp, w, h, t, ki):
    k = smooth(ramp(t, 0.45, 1.0))
    for fila in range(6):
        y = 90 + fila * 52
        off = 0 if fila % 2 else 45
        for c in range(-1, 6):
            x = off + c * 90
            caida = k * (fila + 1) * 18 * (1 + 0.4 * math.sin(c * 3 + fila))
            ang = k * 12 * math.sin(c + fila * 2)
            tp.rect(x + 4, y + 4 + caida, x + 86, y + 48 + caida, fill=(190, 150, 100), outline=TINTA, w=4, r=4)


def shofar(tp, w, h, t, ki):
    tp.text(w / 2, 46, "SHOFAR", "arialblack", 46, TERRA)
    pts = [(80 + 380 * u, h / 2 + 70 - 120 * math.sin(u * 2.6) + 40 * u) for u in [i / 20 for i in range(21)]]
    for i in range(20):
        tp.line([pts[i], pts[i + 1]], 18 + i * 3.4, (225, 200, 150) if i % 4 else (200, 170, 120))
    for j in range(3):
        a = (t * 1.5 + j * 0.33) % 1
        tp.text(pts[-1][0] + 20 + 60 * a, pts[-1][1] - 40 - 60 * a, "♪", "arialblack", 56, TERRA)
    tp.text(w / 2, h - 34, "cuerno de carnero", "arialblack", 30, TINTA)


SPEC = dict(
    num=62, acabado=True, musica="pop", tema=TEMA,
    gancho=[("MURALLAS", WHITE), ("DERRIBADAS", DORADO), ("¡CON MÚSICA!", WHITE)],
    gancho_hasta="Biblia",
    error=("cayeron", 1),
    sello=("¡CAYERON!", TERRA),
    sello_sfx="boom",
    fondos=[(None, 27), ("sacerdotes", 26), ("Josue", 15)],
    poses=[(None, "susto"), ("Biblia", "explica"), ("trompetas", "señala_arriba"), ("grito", "brazos_arriba"),
           ("Josue", "explica"), ("Conocias", "señala")],
    caras=[("Josue", None, "feliz")],
    cards=[
        heroe(muralla, "Biblia", x=705, w=480, h=420),
        dict(a="trompetas", b="Josue", x=570, y=600, w=620, h=360, ang=-1.5, shadow=TERRA, draw=shofar),
        tarjeta("Josue", "Conocias", "JOSUÉ 6", "LAS MURALLAS DE JERICÓ", TERRA, s1=48, s2=34, w=620, h=180),
        pregunta_card("Conocias", "¿Conocías esta", "historia?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
