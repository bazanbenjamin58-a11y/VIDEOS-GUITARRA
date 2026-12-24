"""63 Pablo y Silas cantan en la cárcel — Historias de la Biblia, fórmula nueva + voz enérgica."""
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

CFG = dict(num=63, nombre="Cantaron en la cárcel", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2,
           texto="Presos y encadenados, se pusieron a cantar… ¡y se abrieron las puertas de la cárcel! Pablo y Silas "
                 "cantaban himnos a medianoche. Hubo un terremoto y se soltaron las cadenas de todos. Hechos, capítulo "
                 "dieciséis. ¿Vos cantás cuando estás mal?",
           sub=SUB)


def rejas(tp, w, h, t, ki):
    k = smooth(ramp(t, 1.2, 1.0))
    tp.rect(30, 30, w - 30, h - 30, fill=(60, 45, 35), r=10)
    for j in range(3):
        a = (t * 0.8 + j * 0.33) % 1
        tp.text(w / 2 + 120 * math.sin(j * 2 + t), h - 60 - 260 * a, "♪", "arialblack", 54, DORADO)
    for i in range(7):
        x = 60 + i * (w - 120) / 6
        dx = -k * (w / 2) if x < w / 2 else k * (w / 2)
        tp.line([(x + dx * 0.9, 30), (x + dx * 0.9, h - 30)], 14, (150, 150, 160))
    tp.line([(30, 70), (w - 30, 70)], 14, (120, 120, 130)) if k < 0.5 else None
    if k > 0.6:
        tp.text(w / 2, h / 2, "¡LIBRES!", "arialblack", 60, (255, 220, 120))


SPEC = dict(
    num=63, acabado=True, musica="pop", tema=TEMA,
    gancho=[("CANTARON PRESOS", DORADO), ("Y SE ABRIERON", WHITE), ("LAS PUERTAS", WHITE)],
    gancho_hasta="Pablo",
    error="terremoto",
    sello=("¡TERREMOTO!", TERRA),
    sello_sfx="boom",
    fondos=[(None, 151), ("terremoto", 152), ("Hechos", 129)],
    vivo=True, transicion="fundido", ambiente="luces",
    poses=[(None, "señala_arriba"), ("Pablo", "explica"), ("himnos", "brazos_arriba"), ("terremoto", "susto"),
           ("soltaron", "festeja"), ("Hechos", "explica"), ("cantas", "señala")],
    caras=[("soltaron", None, "feliz")],
    cards=[
        heroe(rejas, "Pablo", x=705, w=480, h=420),
        tarjeta("Pablo", "terremoto", "PABLO Y SILAS", "HIMNOS A MEDIANOCHE", TERRA, s1=46, s2=34, w=620, h=180),
        tarjeta("terremoto", "Hechos", "¡TERREMOTO!", "CADENAS SUELTAS", TERRA, s1=46, s2=40, w=580, h=180),
        tarjeta("Hechos", "cantas", "HECHOS 16:25-26", "LA BIBLIA", TERRA, s1=44, s2=36, w=560, h=170),
        pregunta_card("cantas", "¿Vos cantás cuando", "estás mal?"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
