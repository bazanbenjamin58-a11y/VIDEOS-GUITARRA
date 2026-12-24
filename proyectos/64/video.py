"""64 'Salmo' significa tocar cuerdas — Historias de la Biblia, fórmula nueva + voz enérgica."""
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

CFG = dict(num=64, nombre="Salmo significa tocar cuerdas", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Cada vez que decís salmo, ¡estás hablando de tocar cuerdas! Salmo viene del griego psalmos: un canto "
                 "con instrumento de cuerda, de un verbo que significa pulsar las cuerdas. Y en la Biblia hay ciento "
                 "cincuenta. ¿Sabías de dónde venía la palabra?",
           sub=SUB)


def cuerdas(tp, w, h, t, ki):
    tp.text(w / 2, 52, "SALMO", "arialblack", 56, TERRA)
    for i in range(6):
        x = 90 + i * (w - 180) / 5
        ti = 0.4 + i * 0.25
        vib = 9 * math.sin(t * 50 + i) * math.exp(-max(0, (t - ti) % 1.5) * 3) if t > ti else 0
        pts = [(x + vib * math.sin(math.pi * u), 110 + (h - 190) * u) for u in [j / 10 for j in range(11)]]
        for j in range(10):
            tp.line([pts[j], pts[j + 1]], 5 + i * 1.2, MADERA if i > 2 else TINTA)
    tp.rect(60, 96, w - 60, 112, fill=TINTA, r=6)
    tp.rect(60, h - 92, w - 60, h - 76, fill=TINTA, r=6)
    tp.text(w / 2, h - 40, "= PULSAR CUERDAS", "arialblack", 34, TERRA)


SPEC = dict(
    num=64, acabado=True, musica="pop", tema=TEMA,
    gancho=[("SALMO SIGNIFICA", WHITE), ("TOCAR CUERDAS", DORADO)],
    gancho_hasta="griego",
    error="cincuenta",
    sello=("¡150!", DORADO),
    sello_sfx="chime",
    fondos=[(None, 94), ("griego", 129), ("Biblia", 81)],
    vivo=True, transicion="persiana", ambiente="luces",
    poses=[(None, "señala_arriba"), ("griego", "explica"), ("verbo", "piensa"), ("Biblia", "explica"),
           ("cincuenta", "festeja"), ("Sabias", "señala")],
    toca=[("verbo", "Biblia", "criolla")],
    caras=[("cincuenta", None, "feliz")],
    cards=[
        heroe(cuerdas, "griego", x=705, w=480, h=420),
        tarjeta("griego", "Biblia", "PSALMOS (GRIEGO)", "CANTO CON CUERDAS", TERRA, s1=40, s2=38, w=620, h=180),
        tarjeta("Biblia", "Sabias", "LIBRO DE LOS SALMOS", "150 SALMOS", TERRA, s1=38, s2=48, w=600, h=180),
        pregunta_card("Sabias", "¿Sabías de dónde", "venía la palabra?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
