"""65 Jubal, el primer músico de la Biblia — Historias de la Biblia, fórmula nueva + voz enérgica."""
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

CFG = dict(num=65, nombre="El primer músico de la Biblia", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="¿Sabés quién es el primer músico que aparece en la Biblia? ¡Se llamaba Jubal! El Génesis lo presenta "
                 "como el padre de todos los que tocan el arpa y la flauta. Mucho antes que David, ya había músicos. "
                 "¿Lo conocías?",
           sub=SUB)


def signo(tp, w, h, t, ki):
    k = pop(t, 0.3, 0.4)
    tp.text(w / 2, h / 2 - 20, "?", "arialblack", 260 * k, TERRA)
    tp.text(w / 2, h - 46, "EL PRIMER MÚSICO", "arialblack", 36, TINTA)


def instrumentos(tp, w, h, t, ki):
    tp.text(w * 0.3, 50, "ARPA", "arialblack", 40, TERRA)
    tp.text(w * 0.74, 50, "FLAUTA", "arialblack", 40, TERRA)
    cx, by = w * 0.3, h - 40
    tp.rect(cx - 80, by - 80, cx + 80, by, fill=MADERA, outline=TINTA, w=5, r=24)
    tp.line([(cx - 62, by - 70), (cx - 92, by - 230)], 14, MADERA)
    tp.line([(cx + 62, by - 70), (cx + 84, by - 238)], 14, MADERA)
    tp.line([(cx - 105, by - 226), (cx + 100, by - 240)], 12, TINTA)
    for j in range(5):
        x0 = cx - 36 + j * 18
        tp.line([(x0, by - 40), (x0 + 5 + 3 * math.sin(t * 30 + j), by - 228 - 3 * j)], 3, (240, 225, 190))
    fx = w * 0.74
    tp.line([(fx - 20, 110), (fx + 20, h - 50)], 26, (200, 170, 110))
    for j in range(4):
        tp.circle(fx - 12 + j * 8, 170 + j * 45, 6, fill=TINTA)


SPEC = dict(
    num=65, acabado=True, musica="pop", tema=TEMA,
    gancho=[("EL PRIMER MÚSICO", DORADO), ("DE LA BIBLIA", WHITE)],
    gancho_hasta="Jubal",
    error="Jubal",
    sello=("¡JUBAL!", TERRA),
    sello_sfx="chime",
    fondos=[(None, 122), ("Genesis", 94), ("David", 95)],
    vivo=True, transicion="circulo", ambiente="notas",
    poses=[(None, "piensa"), ("Jubal", "festeja"), ("Genesis", "explica"), ("arpa", "señala_arriba"),
           ("David", "explica"), ("conocias", "señala")],
    caras=[("Jubal", None, "feliz")],
    cards=[
        heroe(signo, "Jubal", x=705, w=480, h=420),
        tarjeta("Jubal", "arpa", "GÉNESIS 4:21", "JUBAL", TERRA, s1=44, s2=54, w=560, h=190),
        dict(a="arpa", b="conocias", x=570, y=600, w=620, h=360, ang=-1.5, shadow=TERRA, draw=instrumentos),
        pregunta_card("conocias", "¿Conocías a", "Jubal?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
