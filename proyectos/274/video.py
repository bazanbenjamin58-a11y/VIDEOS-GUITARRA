"""274 A su papá lo tragó la tierra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=274, nombre='A su papá lo tragó la tierra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 58),
           texto='¡Al papá se lo tragó la tierra, y los hijos terminaron cantando! Coré se había rebelado contra Moisés. Pero la Biblia aclara que sus hijos no murieron. Sus descendientes fueron músicos del templo, y once salmos llevan su nombre. Uno dice: como el ciervo busca el agua. ¿Lo cantaste?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LOS HIJOS DE CORÉ", TINTA)
    k = smooth(min(1, (t * 0.3) % 1.7))
    tp.rect(26, 250, 454, 362, fill=(150, 98, 58), r=6)
    tp.rect(26, 250, 454, 266, fill=(120, 150, 70))
    tp.poly([(196, 250), (222, 280), (208, 306), (236, 334), (230, 362), (262, 362), (254, 332), (270, 304), (250, 282), (276, 250)], fill=(50, 26, 20))
    tp.poly([(214, 262), (234, 284), (224, 306), (246, 334), (244, 362), (250, 362), (250, 332), (258, 304), (244, 282), (258, 262)], fill=(236, 120, 40))
    pts = [(240 + 13 * math.sin(q * 0.8 + t * 1.2) * q / 12, 292 - 148 * k * q / 12) for q in range(13)]
    tp.line(pts, 11, (70, 110, 50))
    for q, d in ((4, -1), (6, 1), (8, -1), (10, 1), (12, 0)):
        if k * 12 > q - 1:
            x, y = pts[q]
            z = min(1, k * 12 - q + 1)
            a, b = x + d * 62 * z, y - 16 * z
            if d:
                tp.line([(x, y), (a, b + 10)], 7, (70, 110, 50))
            P.nota(tp, a - 6, b + 4, 0.95 * z, (AC, (230, 150, 40), (60, 130, 170), (150, 80, 160), AC)[(q - 4) // 2])
    for x in (70, 118, 372, 418):
        for d in (-8, 0, 8):
            tp.line([(x + d, 252), (x + d * 1.8 + 3 * math.sin(t * 2 + x), 232)], 4, (120, 150, 70))


SPEC = P.spec(
    274, "lacre", "vals", ['AL PAPÁ LO TRAGÓ', 'LA TIERRA Y ELLOS', 'CANTARON'], 'Core', 'trago', '¡LA TIERRA!',
    fondos=[(None, 94), ('musicos', 153), ('ciervo', 133)],
    poses=[(None, 'señala'), ('trago', 'susto'), ('Core', 'explica'), ('aclara', 'explica'), ('musicos', 'festeja'), ('ciervo', 'explica'), ('Lo cantaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Core', 'descendientes', 'NÚMEROS 26:11:', 'SUS HIJOS VIVIERON'), ('descendientes', 'ciervo', '11 SALMOS LLEVAN', 'SU NOMBRE'), ('ciervo', 'Lo cantaste', 'SALMO 42: COMO', 'EL CIERVO')],
    preg=('Lo cantaste', '¿Lo', 'cantaste?'),
    lado='izq', transicion='fundido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
